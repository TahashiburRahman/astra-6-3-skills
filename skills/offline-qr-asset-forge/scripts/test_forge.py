import json
from pathlib import Path
import struct
import tempfile
import unittest
from xml.etree import ElementTree as ET
import zlib

import forge


class ForgeTest(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.root = Path(self.t.name)
        self.manifest = self.root / 'manifest.json'

    def write(self, *items):
        self.manifest.write_text(json.dumps({'items': items}), encoding='utf-8')

    def test_reproducible_svg_png_print_geometry(self):
        self.write({'id':'sign', 'ecc':'Q', 'text':' বাংলা 🪁\r\n ', 'scale':3},
                   {'id':'raw', 'ecc':'L', 'hex':'00faef', 'quiet':5})
        a, b = self.root / 'a', self.root / 'b'
        forge.publish(self.manifest, a)
        forge.publish(self.manifest, b)
        self.assertEqual({p.name:p.read_bytes() for p in a.iterdir()},
                         {p.name:p.read_bytes() for p in b.iterdir()})
        meta = json.loads((a/'receipt.json').read_text())['items'][0]
        self.assertEqual(meta['ecc'], 'Q')
        self.assertEqual(meta['bytes'], len(' বাংলা 🪁\r\n '.encode('utf-8')))
        n = (meta['modules'] + 8) * 3
        svg = ET.fromstring((a/'sign.svg').read_bytes())
        self.assertEqual(svg.attrib['width'], str(n))
        self.assertEqual(len(svg), 2)
        data = (a/'sign.png').read_bytes()
        self.assertEqual(struct.unpack('>II', data[16:24]), (n,n))
        size = int.from_bytes(data[33:37], 'big')
        raster = zlib.decompress(data[41:41+size])
        self.assertEqual(len(raster), n*(n+1))
        for y in list(range(12)) + list(range(n-12,n)):
            self.assertEqual(raster[y*(n+1)+1:(y+1)*(n+1)], b'\xff'*n)
        for y in range(12, n-12):
            lo = y*(n+1)+1
            self.assertEqual(raster[lo:lo+12], b'\xff'*12)
            self.assertEqual(raster[lo+n-12:lo+n], b'\xff'*12)

    def test_any_bad_item_aborts_whole_batch(self):
        first = {'id':'first', 'ecc':'Q', 'text':'one'}
        for bad in (
            {'id':'oversized', 'ecc':'H', 'text':'x'*2200},
            {'id':'../escape', 'ecc':'Q', 'text':'one'},
            {'id':'both', 'ecc':'Q', 'hex':'00', 'text':'one'},
            {'id':'odd', 'ecc':'Q', 'hex':'0'},
            {'id':'blank', 'ecc':'Q', 'text':''},
            {'id':'quiet', 'ecc':'Q', 'text':'one','quiet':2},
            first,
        ):
            self.write(first, bad)
            out = self.root/'out'
            with self.assertRaises(ValueError):
                forge.publish(self.manifest, out)
            self.assertFalse(out.exists())
            self.assertEqual(list(self.root.glob('.qr-stage-*')), [])

    def test_existing_output_preserved(self):
        self.write({'id':'sign','ecc':'Q','text':'hello'})
        with self.assertRaises(ValueError):
            forge.publish(self.manifest, self.root)
        self.assertTrue(self.manifest.is_file())


if __name__ == '__main__':
    unittest.main()
