#!/usr/bin/env python3
"""Copy a bounded selection of Word body paragraphs without opening Word."""
import argparse
import copy
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import tempfile
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P = 'http://schemas.openxmlformats.org/package/2006/relationships'
C = 'http://schemas.openxmlformats.org/package/2006/content-types'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
WP = 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
PIC = 'http://schemas.openxmlformats.org/drawingml/2006/picture'
MC = 'http://schemas.openxmlformats.org/markup-compatibility/2006'
DOC = 'word/document.xml'
RELS = 'word/_rels/document.xml.rels'
CT = '[Content_Types].xml'
NUM = 'word/numbering.xml'
STYLES = 'word/styles.xml'
IMAGE_TYPES = {'png':'image/png', 'jpg':'image/jpeg', 'jpeg':'image/jpeg', 'gif':'image/gif'}
LIMIT = 64 * 1024 * 1024


def q(ns, tag):
    return '{' + ns + '}' + tag


def fail(condition, message):
    if condition:
        raise ValueError(message)


def load(path):
    with ZipFile(path) as z:
        listing = z.infolist()
        fail(len(listing) > 4096 or sum(i.file_size for i in listing) > LIMIT,
             'package exceeds local size limits')
        seen, files = set(), {}
        for i in listing:
            n = i.filename
            fail(not n or n.startswith('/') or '\\' in n or '%' in n or ':' in n or
                 any(s in ('', '.', '..') for s in n.rstrip('/').split('/')) or
                 n.casefold() in seen, 'ambiguous ZIP member')
            fail((i.external_attr >> 28) == 0xA or i.flag_bits & 1,
                 'symlinks and encrypted parts are unsupported')
            seen.add(n.casefold())
            if not i.is_dir():
                files[n] = z.read(i)
        fail(any(n.lower().endswith(('.bin', '.vba')) and 'vba' in n.lower() or
                 n.casefold().startswith('_xmlsignatures/') for n in files),
             'macro-enabled and signed packages are unsupported')
    return files


def raw(data):
    text = data.decode('utf-8-sig')
    fail(re.search(r'<!\s*(DOCTYPE|ENTITY)', text, re.I), 'DTD and entity declarations are unsupported')
    return text


def xml(files, name, default=None):
    return ET.fromstring(raw(files[name])) if name in files else default


def dump(root, prior=None):
    # Markup compatibility uses lexical namespace prefixes in attribute values.
    # Carry existing root bindings even if ElementTree would otherwise drop them.
    bindings = {}
    if prior is not None:
        for event, data in ET.iterparse(io.StringIO(raw(prior)), events=('start-ns','start')):
            if event == 'start':
                break
            prefix, uri = data
            if prefix and not re.fullmatch(r'ns\d+|xml', prefix):
                bindings[prefix] = uri
    active = {}
    for prefix, uri in bindings.items():
        ET.register_namespace(prefix,uri)
        active[uri] = prefix
    for prefix, uri in {'w':W,'r':R,'a':A,'wp':WP,'pic':PIC,'mc':MC}.items():
        if uri not in active and prefix not in bindings:
            ET.register_namespace(prefix, uri)
    fail(any(q(MC,'AlternateContent') == node.tag for node in root.iter()),
         'AlternateContent is outside this bounded helper')
    if root.tag in (q(C,'Types'),q(P,'Relationships')):
        ET.register_namespace('',root.tag[1:].split('}',1)[0])
    payload = ET.tostring(root, encoding='utf-8', xml_declaration=True)
    off = payload.index(b'>',payload.index(b'\n')+1)
    opening = payload[:off]
    for prefix, uri in bindings.items():
        if ('xmlns:'+prefix+'=').encode() not in opening:
            fail(not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.-]*',prefix) or
                 any(c in uri for c in '&<>"'), 'unsupported namespace declaration')
            opening += f' xmlns:{prefix}="{uri}"'.encode()
    return opening + payload[off:]


def index_by(nodes, attr):
    result = {}
    for node in nodes:
        value = node.get(attr)
        fail(value is None or value in result, 'duplicate or missing package identifier')
        result[value] = node
    return result


def marker(body, label):
    def text(p):
        return ''.join(t.text or '' for t in p.iter(q(W,'t')))
    matches = [i for i,p in enumerate(body) if p.tag == q(W,'p') and text(p) == label]
    fail(len(matches) != 1, f'expected one exact body marker: {label!r}')
    return matches[0]


def relate(new, kind, target, mode=None):
    used = set(index_by(new, 'Id'))
    idx = 1
    while f'rId{idx}' in used: idx += 1
    rid = f'rId{idx}'
    attrs = dict(Id=rid, Type=R+'/'+kind, Target=target)
    if mode: attrs['TargetMode'] = mode
    ET.SubElement(new,q(P,'Relationship'),attrs)
    return rid


def local_target(target):
    fail(not target or target.startswith('/') or not re.fullmatch(r'[A-Za-z0-9_./-]+',target)
         or any(s in ('','.','..') for s in target.split('/')), 'unsafe local relationship target')
    return 'word/'+target


def validate_default(ct, extension, mtype):
    found = [el.get('ContentType') for el in ct.findall(q(C,'Default'))
             if el.get('Extension','').casefold()==extension]
    fail(found and found != [mtype], f'ambiguous content type for {extension}')
    if not found:
        ET.SubElement(ct,q(C,'Default'), Extension=extension,ContentType=mtype)


def remap_numbers(paras, src, dst, sr, dr, ct, result):
    refs = [x for p in paras for x in p.iter(q(W,'numId')) if x.get(q(W,'val'))!='0']
    if not refs: return None
    def num_path(rels):
        rel=[r for r in rels if r.get('Type')==R+'/numbering']
        fail(len(rel)>1 or any(r.get('TargetMode') or local_target(r.get('Target'))!=NUM for r in rel),
             'numbering part must be canonical and local')
        return bool(rel)
    fail(not num_path(sr) or NUM not in src, 'missing source numbering part')
    had_dst=num_path(dr)
    fail(had_dst != (NUM in dst), 'inconsistent destination numbering')
    s=xml(src,NUM)
    d=xml(dst,NUM,ET.Element(q(W,'numbering')))
    if not had_dst:
        fail(any(e.get('PartName')=='/'+NUM for e in ct), 'orphan numbering declaration')
        relate(dr,'numbering','numbering.xml')
        ET.SubElement(ct,q(C,'Override'),PartName='/'+NUM,
                      ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml')
    absid, numid, val = (q(W,t) for t in ('abstractNumId','numId','val'))
    sabs=index_by(s.findall(q(W,'abstractNum')), absid)
    snums=index_by(s.findall(q(W,'num')),numid)
    da=index_by(d.findall(q(W,'abstractNum')),absid)
    dn=index_by(d.findall(q(W,'num')),numid)
    def next_id(items):
        fail(any(not re.fullmatch(r'\d+', k) for k in items), 'invalid numbering identifier')
        return str(max(map(int,items),default=0)+1)
    am, nm = {}, {}
    unsupported={q(W,n) for n in ('numStyleLink','styleLink','lvlPicBulletId','pStyle')}
    for ref in refs:
        old=ref.get(val)
        fail(not old or not re.fullmatch(r'\d+',old), 'invalid paragraph numbering')
        fail(old not in snums,'dangling source numbering reference')
        if old not in nm:
            n=copy.deepcopy(snums[old])
            a_ref=n.find(absid)
            fail(a_ref is None or a_ref.get(val) not in sabs,'dangling source abstract numbering')
            prior=a_ref.get(val)
            a=sabs[prior]
            fail(any(e.tag in unsupported for p in (a,n) for e in p.iter()), 'style-linked or picture numbering unsupported')
            if prior not in am:
                a=copy.deepcopy(a)
                aid=next_id(da)
                a.set(absid,aid); da[aid]=a; am[prior]=aid
                position=next((i for i,e in enumerate(d) if e.tag in {q(W,'num'),q(W,'numIdMac')}),len(d))
                d.insert(position,a)
            k=next_id(dn); n.set(numid,k); a_ref.set(val,am[prior]); nm[old]=k; dn[k]=n
            position=next((i for i,e in enumerate(d) if e.tag==q(W,'numIdMac')),len(d))
            d.insert(position,n)
        ref.set(val,nm[old])
    result['numbering']=nm
    return d


def style_check(paras, src, dst):
    touched=set()
    for p in paras:
        for t in ('pStyle','rStyle'):
            for el in p.iter(q(W,t)):
                key=el.get(q(W,'val'))
                fail(not key,'empty style id')
                touched.add(key)
    if not touched:
        return
    fail(STYLES not in src or STYLES not in dst or src[STYLES]!=dst[STYLES],
         'styled paragraphs require identical source and destination style tables')
    existing=index_by(xml(src,STYLES).findall(q(W,'style')),q(W,'styleId'))
    fail(not touched.issubset(existing),'unknown paragraph or run style')


def transplant(src,dst,start,end,before):
    for z in (src,dst):
        fail(not {DOC,CT,'_rels/.rels'}.issubset(z), 'not a canonical Word package')
        core=[r for r in xml(z,'_rels/.rels') if r.get('Type')==R+'/officeDocument']
        fail(len(core)!=1 or core[0].get('Target') not in (DOC,'/'+DOC) or core[0].get('TargetMode'),
             'main document relationship is not canonical')
    s=xml(src,DOC); d=xml(dst,DOC)
    sb=s.find(q(W,'body')); db=d.find(q(W,'body'))
    fail(sb is None or db is None,'missing document body')
    i,j,k=marker(sb,start),marker(sb,end),marker(db,before)
    fail(j<=i+1,'selection is empty or markers are reversed')
    paras=[copy.deepcopy(p) for p in list(sb)[i+1:j]]
    fail(any(p.tag!=q(W,'p') for p in paras),'only top-level paragraphs are supported')
    permitted_ns={W,R,A,WP,PIC,'http://www.w3.org/XML/1998/namespace'}
    blocked={'sectPr','fldChar','instrText','fldSimple','sdt','bookmarkStart','bookmarkEnd',
             'commentRangeStart','commentRangeEnd','commentReference','footnoteReference',
             'endnoteReference','object','pict','ins','del','moveFrom','moveTo','customXml','altChunk'}
    for p in paras:
        for e in p.iter():
            ns, tag = e.tag[1:].split('}',1) if e.tag.startswith('{') else ('',e.tag)
            fail(ns not in permitted_ns or (ns==W and tag in blocked),
                 f'unsupported source dependency: {tag}')
            if e.tag==q(W,'hyperlink'):
                fail(q(W,'anchor') in e.attrib or q(R,'id') not in e.attrib,
                     'local bookmark links are unsupported')
            if e.tag==q(W,'drawing'):
                fail(any(c.tag!=q(WP,'inline') for c in e), 'only inline drawings supported')
            if e.tag==q(A,'graphicData'):
                fail(e.get('uri')!=PIC, 'only embedded pictures are supported')
    style_check(paras,src,dst)
    sr=xml(src,RELS,ET.Element(q(P,'Relationships')))
    dr=xml(dst,RELS,ET.Element(q(P,'Relationships')))
    src_rel=index_by(sr,'Id')
    ct=xml(dst,CT)
    out=dict(dst)
    result={'paragraphs':len(paras),'relationships':{},'images':[]}
    relmap={}
    reserved={n.casefold() for n in out}
    image_idx=0
    draw_ids=[int(e.get('id','0')) for e in d.iter(q(WP,'docPr'))]
    draw_id=max(draw_ids,default=0)
    for p in paras:
        for e in p.iter():
            if e.tag==q(WP,'docPr'):
                draw_id+=1; e.set('id',str(draw_id))
            for name,value in list(e.attrib.items()):
                if not name.startswith('{'+R+'}'):
                    # Local paragraph ids may collide across files; they are optional.
                    if name.startswith('{http://schemas.microsoft.com/office/word/2010/wordml}') and name.rsplit('}',1)[-1] in {'paraId','textId'}:
                        del e.attrib[name]
                    continue
                kind = 'image' if (e.tag,name)==(q(A,'blip'),q(R,'embed')) else 'hyperlink' if (e.tag,name)==(q(W,'hyperlink'),q(R,'id')) else ''
                fail(not kind or value not in src_rel,'unknown or unsupported copied relationship')
                r=src_rel[value]; target=r.get('Target','')
                fail(r.get('Type')!=R+'/'+kind,'source relationship has wrong type')
                if value not in relmap:
                    if kind=='image':
                        fail(r.get('TargetMode') not in (None,'Internal'),'external images unsupported')
                        item=local_target(target)
                        suffix=PurePosixPath(item).suffix.lstrip('.').lower()
                        fail(item not in src or suffix not in IMAGE_TYPES,'missing or unsupported embedded image')
                        validate_default(ct,suffix,IMAGE_TYPES[suffix])
                        while True:
                            image_idx+=1
                            fresh=f'media/transplant-{image_idx}.{suffix}'
                            if ('word/'+fresh).casefold() not in reserved: break
                        reserved.add(('word/'+fresh).casefold())
                        out['word/'+fresh]=src[item]
                        result['images'].append('word/'+fresh)
                        relmap[value]=relate(dr,kind,fresh)
                    else:
                        parsed=urlsplit(target)
                        fail(r.get('TargetMode')!='External' or parsed.scheme.lower() not in ('http','https') or not parsed.hostname or parsed.username or parsed.password or any(ord(c)<33 for c in target),
                             'only inert HTTP(S) links are supported')
                        relmap[value]=relate(dr,kind,target,'External')
                e.set(name,relmap[value])
    result['relationships']=relmap
    nums=remap_numbers(paras,src,dst,sr,dr,ct,result)
    for offset,p in enumerate(paras): db.insert(k+offset,p)
    out[DOC]=dump(d,dst[DOC])
    if relmap or (nums is not None and NUM not in dst):
        out[RELS]=dump(dr,dst.get(RELS))
    if nums is not None: out[NUM]=dump(nums,dst.get(NUM))
    if result['images'] or (nums is not None and NUM not in dst): out[CT]=dump(ct,dst[CT])
    return out,result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('source','destination','output'):
        p.add_argument(arg,type=Path)
    for arg in ('start','end','before'):
        p.add_argument('--'+arg,required=True)
    p.add_argument('--receipt',type=Path)
    a=p.parse_args()
    tmp=None
    receipt_tmp=None
    try:
        fail(a.output.is_symlink() or (a.receipt and a.receipt.is_symlink()),
             'symbolic-link outputs are not supported')
        output=a.output.resolve()
        receipt=a.receipt.resolve() if a.receipt else None
        paths={a.source.resolve(),a.destination.resolve(),output}
        fail(len(paths)!=3 or (receipt and receipt in paths),'input and output paths must all differ')
        fail(output.exists() or (receipt and receipt.exists()),'refusing to overwrite an existing output')
        fail(not output.parent.is_dir() or (receipt and not receipt.parent.is_dir()),'output directory does not exist')
        payload, evidence=transplant(load(a.source),load(a.destination),a.start,a.end,a.before)
        with tempfile.NamedTemporaryFile(dir=output.parent,delete=False) as f:
            tmp=Path(f.name)
            with ZipFile(f,'w') as z:
                for name,data in payload.items(): z.writestr(name,data,compress_type=8)
        if receipt:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8',
                                             dir=receipt.parent, delete=False) as f:
                receipt_tmp=Path(f.name)
                print(json.dumps(evidence,ensure_ascii=False,indent=2),file=f)
        os.link(tmp,output)
        if receipt:
            try: os.link(receipt_tmp,receipt)
            except OSError:
                output.unlink()
                raise
        else:
            print(json.dumps(evidence,ensure_ascii=False))
    except (OSError,ValueError,KeyError,TypeError,ET.ParseError,BadZipFile,RuntimeError) as ex:
        p.exit(1,f'Not copied: {ex}\n')
    finally:
        if tmp: tmp.unlink(missing_ok=True)
        if receipt_tmp: receipt_tmp.unlink(missing_ok=True)


if __name__=='__main__':
    main()
