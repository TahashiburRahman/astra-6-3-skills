"""Render explicitly supplied QR payloads as standalone SVG/PNG, offline."""
import argparse
import binascii
import json
from pathlib import Path
import re
import shutil
import struct
import tempfile
import zlib

from qrcodegen import QrCode, QrSegment

ECC = {'L': QrCode.Ecc.LOW, 'M': QrCode.Ecc.MEDIUM,
       'Q': QrCode.Ecc.QUARTILE, 'H': QrCode.Ecc.HIGH}
SLUG = re.compile(r'[a-z0-9][a-z0-9_-]{0,63}')
HEX = re.compile(r'(?:[0-9a-fA-F]{2})*')
RESERVED = {'receipt', 'con', 'prn', 'aux', 'nul'} | {
    f'{p}{i}' for p in ('com', 'lpt') for i in range(1, 10)}


def exact_keys(obj, allowed):
    if not isinstance(obj, dict) or obj.keys() - allowed:
        raise ValueError('unknown key or wrong object type')


def no_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError('duplicate JSON key')
        out[key] = value
    return out


def integer(obj, key, default, low, high):
    v = obj.get(key, default)
    if type(v) is not int or not low <= v <= high:
        raise ValueError(f'{key} must be an integer from {low} to {high}')
    return v


def parse_manifest(path):
    with path.open('rb') as fh:
        raw = fh.read(1_048_577)
    if len(raw) > 1_048_576:
        raise ValueError('manifest exceeds 1 MiB')
    root = json.loads(raw.decode('utf-8'), object_pairs_hook=no_duplicates)
    exact_keys(root, {'items'})
    items = root.get('items')
    if not isinstance(items, list) or not 1 <= len(items) <= 32:
        raise ValueError('items must contain 1–32 entries')
    seen = set()
    for item in items:
        exact_keys(item, {'id', 'ecc', 'text', 'hex', 'scale', 'quiet'})
        slug, ecc = item.get('id'), item.get('ecc')
        if not isinstance(slug, str) or not SLUG.fullmatch(slug) or slug in RESERVED or slug in seen:
            raise ValueError('unsafe or repeated asset id')
        seen.add(slug)
        if not isinstance(ecc, str) or ecc not in ECC:
            raise ValueError(f'{slug}: ecc must be L/M/Q/H')
        text_mode = 'text' in item
        if text_mode == ('hex' in item):
            raise ValueError(f'{slug}: supply exactly one of text or hex')
        value = item['text' if text_mode else 'hex']
        if not isinstance(value, str):
            raise ValueError(f'{slug}: payload must be a JSON string')
        if text_mode:
            data = value.encode('utf-8')
        else:
            if not HEX.fullmatch(value):
                raise ValueError(f'{slug}: hex must have 2 digits per byte, without separators')
            data = bytes.fromhex(value)
        if not data or len(data) > 2953:
            raise ValueError(f'{slug}: payload is empty or exceeds QR byte capacity')
        scale = integer(item, 'scale', 8, 1, 32)
        quiet = integer(item, 'quiet', 4, 4, 32)
        try:
            segments = [QrSegment.make_eci(26)] if text_mode else []
            qr = QrCode.encode_segments(segments + [QrSegment.make_bytes(data)],
                                        ECC[ecc], boostecl=False)
        except ValueError as exc:
            raise ValueError(f'{slug}: exceeds QR capacity at ECC {ecc}') from exc
        yield slug, ecc, qr, scale, quiet, text_mode, len(data)


def svg(qr, quiet, scale):
    modules = qr.get_size()
    canvas = modules + 2 * quiet
    segments = []
    for y in range(modules):
        x = 0
        while x < modules:
            if not qr.get_module(x, y):
                x += 1
                continue
            start = x
            while x < modules and qr.get_module(x, y):
                x += 1
            run = x - start
            segments.append(f'M{start + quiet} {y + quiet}h{run}v1h-{run}z')
    path = ''.join(segments)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas * scale}" '
            f'height="{canvas * scale}" viewBox="0 0 {canvas} {canvas}" '
            f'shape-rendering="crispEdges"><rect width="{canvas}" height="{canvas}" '
            f'fill="#fff"/><path fill="#000" d="{path}"/></svg>\n').encode('ascii')


def chunk(kind, data):
    return (struct.pack('>I', len(data)) + kind + data
            + struct.pack('>I', binascii.crc32(kind + data) & 0xffffffff))


def png(qr, quiet, scale):
    modules = qr.get_size()
    side = (modules + 2 * quiet) * scale
    compressor = zlib.compressobj(level=9)
    parts = []
    blank = bytes([0]) + bytes([255]) * side
    for y in range(-quiet, modules + quiet):
        if not 0 <= y < modules:
            row = blank
        else:
            unit = (bytes([255]) * quiet
                    + bytes(0 if qr.get_module(x, y) else 255 for x in range(modules))
                    + bytes([255]) * quiet)
            row = bytes([0]) + b''.join(bytes([v]) * scale for v in unit)
        parts.append(compressor.compress(row * scale))
    parts.append(compressor.flush())
    return (b'\x89PNG\r\n\x1a\n'
            + chunk(b'IHDR', struct.pack('>IIBBBBB', side, side, 8, 0, 0, 0, 0))
            + chunk(b'IDAT', b''.join(parts))
            + chunk(b'IEND', b''))


def publish(manifest, out):
    if out.exists() or out.is_symlink():
        raise ValueError('output directory already exists; choose a new one')
    entries = list(parse_manifest(manifest))
    # Stage beside the intended target so publication is a same-volume rename.
    stage = Path(tempfile.mkdtemp(prefix='.qr-stage-', dir=out.parent))
    try:
        receipt = []
        for slug, ecc, qr, scale, quiet, as_text, nbytes in entries:
            (stage / (slug + '.png')).write_bytes(png(qr, quiet, scale))
            (stage / (slug + '.svg')).write_bytes(svg(qr, quiet, scale))
            receipt.append({'id': slug, 'ecc': ecc, 'bytes': nbytes,
                            'payload_kind': 'utf8-eci26' if as_text else 'binary',
                            'version': qr.get_version(), 'modules': qr.get_size(),
                            'quiet_modules': quiet, 'pixels_per_module': scale})
        (stage / 'receipt.json').write_text(
            json.dumps({'items': receipt}, ensure_ascii=True, indent=2) + '\n',
            encoding='ascii', newline='\n')
        if out.exists() or out.is_symlink():
            raise ValueError('output directory appeared during generation')
        stage.rename(out)
    finally:
        if stage.exists():
            shutil.rmtree(stage)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('output', type=Path, help='new directory, parent must exist')
    args = parser.parse_args()
    try:
        publish(args.manifest, args.output)
    except (OSError, ValueError) as exc:
        parser.exit(2, f'QR asset forge: {exc}\n')


if __name__ == '__main__':
    main()
