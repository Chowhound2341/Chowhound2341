#!/usr/bin/env python3
"""Verify all shipped SVGs, pixel grids and local README targets."""
from pathlib import Path
import re
import runpy
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ns = runpy.run_path(str(ROOT / 'scripts/generator.py'))
files = sorted((ROOT / 'assets').glob('*.svg'))
assert len(files) == 22, f'Expected 22 SVGs, got {len(files)}'
for path in files:
    root = ET.parse(path).getroot()
    assert root.tag == '{http://www.w3.org/2000/svg}svg'
    if path.name.startswith('hero-'):
        assert (root.attrib['width'], root.attrib['height']) == ('846','294')
    if path.name.startswith('card-'):
        assert (root.attrib['width'], root.attrib['height']) == ('417','194')
    for element in root.iter():
        assert element.tag.rsplit('}',1)[-1] not in ('image','script','foreignObject')
        assert float(element.attrib.get('rx', 0)) == 0
        assert float(element.attrib.get('ry', 0)) == 0
for glyph in ns['GLYPHS_9'].values():
    assert len(glyph) == 9 and len({len(row) for row in glyph}) == 1
for closed in (False, True):
    grid = ns['portrait_grid'](closed)
    assert len(grid) == 28 and all(len(row) == 28 for row in grid)
for name in ('mail','api','send','workers'):
    grid = ns['emblem'](name)
    assert len(grid) == 16 and all(len(row) == 16 for row in grid)
for target in re.findall(r'(?:src|srcset)="(assets/[^" ]+)"', (ROOT/'README.md').read_text(encoding='utf-8')):
    assert (ROOT/target).is_file(), f'Missing local asset: {target}'
print(f'PASS: {len(files)} XML SVGs, dimensions, 0px corners, pixel grids and README assets')
