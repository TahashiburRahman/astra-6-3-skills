import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import transplant as t

W,R,P,C=t.W,t.R,t.P,t.C


def make_doc(*body, numbering=None, relationship=None):
    files={
        t.DOC:(f'<w:document xmlns:w="{W}" xmlns:r="{R}"><w:body>'
               + ''.join(body)+'</w:body></w:document>').encode(),
        '_rels/.rels':f'<Relationships xmlns="{P}"><Relationship Id="rId1" Type="{R}/officeDocument" Target="{t.DOC}"/></Relationships>'.encode(),
        t.CT:f'<Types xmlns="{C}"><Default Extension="xml" ContentType="application/xml"/></Types>'.encode(),
        'opaque/data.dat':b'Stay exactly as-is.',
    }
    if numbering:
        files[t.NUM]=f'<w:numbering xmlns:w="{W}">{numbering}</w:numbering>'.encode()
        relationship=(relationship or '')+f'<Relationship Id="rId12" Type="{R}/numbering" Target="numbering.xml"/>'
    if relationship:
        files[t.RELS]=f'<Relationships xmlns="{P}">{relationship}</Relationships>'.encode()
    return files


def p(text, prop=''):
    return f'<w:p>{prop}<w:r><w:t>{text}</w:t></w:r></w:p>'


def nums(kind):
    return f'<w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:numFmt w:val="{kind}"/></w:lvl></w:abstractNum><w:num w:numId="4"><w:abstractNumId w:val="0"/></w:num>'


PN='<w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="4"/></w:numPr></w:pPr>'


class Checks(unittest.TestCase):
    def test_numbering_copy_and_destination_parts(self):
        src=make_doc(p('START'),p('A',PN),p('B',PN),p('END'),numbering=nums('upperLetter'))
        dst=make_doc(p('Original',PN),p('ANCHOR'),numbering=nums('decimal'))
        out, receipt=t.transplant(src,dst,'START','END','ANCHOR')
        root=ET.fromstring(out[t.DOC])
        self.assertEqual([e.text for e in root.iter(t.q(W,'t'))],['Original','A','B','ANCHOR'])
        ids=[e.get(t.q(W,'val')) for e in root.iter(t.q(W,'numId'))]
        self.assertEqual(ids,['4','5','5'])
        self.assertEqual(out['opaque/data.dat'],dst['opaque/data.dat'])
        self.assertEqual(receipt['numbering'],{'4':'5'})

    def test_fresh_numbering_relationship(self):
        src=make_doc(p('START'),p('A',PN),p('END'),numbering=nums('upperLetter'))
        out,_=t.transplant(src,make_doc(p('ANCHOR')),'START','END','ANCHOR')
        self.assertIn(t.NUM,out)
        self.assertEqual(ET.fromstring(out[t.RELS])[0].get('Target'),'numbering.xml')
        self.assertTrue(any(e.get('PartName')=='/'+t.NUM for e in ET.fromstring(out[t.CT])))

    def test_bounded_link_copy_without_external_access(self):
        link='<w:p><w:hyperlink r:id="rId1"><w:r><w:t>Docs</w:t></w:r></w:hyperlink></w:p>'
        rel=f'<Relationship Id="rId1" Type="{R}/hyperlink" Target="https://documentation.invalid/foo" TargetMode="External"/>'
        out,_=t.transplant(make_doc(p('START'),link,p('END'),relationship=rel),
                           make_doc(p('ANCHOR')),'START','END','ANCHOR')
        self.assertEqual(ET.fromstring(out[t.RELS])[0].get('Target'),'https://documentation.invalid/foo')

    def test_ambiguous_marker_and_fields_rejected(self):
        dst=make_doc(p('ANCHOR'))
        for source,msg in [(make_doc(p('START'),p('START'),p('A'),p('END')),'exact body marker'),
                           (make_doc(p('START'),'<w:p><w:fldSimple/></w:p>',p('END')),'unsupported')]:
            with self.subTest(msg=msg), self.assertRaisesRegex(ValueError,msg):
                t.transplant(source,dst,'START','END','ANCHOR')

    def test_no_output_on_cli_failure(self):
        with tempfile.TemporaryDirectory() as td:
            wd=Path(td)
            for name,data in [('in',make_doc(p('START'),p('START'),p('A'),p('END'))),
                              ('dst',make_doc(p('ANCHOR')))]:
                with ZipFile(wd/f'{name}.docx','w') as z:
                    for n,b in data.items(): z.writestr(n,b)
            command=[sys.executable,t.__file__,'in.docx','dst.docx','out.docx',
                     '--start','START','--end','END','--before','ANCHOR','--receipt','receipt.json']
            got=subprocess.run(command,cwd=wd,capture_output=True)
            self.assertNotEqual(got.returncode,0)
            self.assertFalse((wd/'out.docx').exists())
            self.assertFalse((wd/'receipt.json').exists())

    def test_package_alias_denied(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'bad.docx'
            with ZipFile(p,'w') as z:
                z.writestr('word/x','one'); z.writestr('word/X','two')
            with self.assertRaisesRegex(ValueError,'ambiguous'):
                t.load(p)


if __name__=='__main__': unittest.main()
