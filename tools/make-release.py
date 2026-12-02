"""Lays out release/ for a capri-mods release from index.json and tree.json: each mod file under its own name, every
other file as <folder>-<name>, and mods-tree.json (the tree with the release's tag) and mods-index.json beside them.
Capri's Browse mods reads the latest release's two lists and fetches each file from the release they name.

python -I tools/make-release.py <tag>      (run from the folder's top after make-index.py and make-tree.py)
"""
import json
import os
import re
import shutil
import sys


def main(argv):
    if len(argv) != 2 or not re.match(r'^v\d{1,6}(\.\d{1,6}){1,3}$', argv[1]):
        print(__doc__)
        return 2
    tag = argv[1]
    index = json.load(open('index.json', encoding='utf-8'))
    tree = json.load(open('tree.json', encoding='utf-8'))
    files = {row['folder']: row['file'] for row in index['mods']}
    out = 'release'
    if os.path.isdir(out): shutil.rmtree(out)
    os.makedirs(out)
    names = set()
    for row in tree['tree']:
        parts = row['path'].split('/')
        if len(parts) != 3 or parts[0] != 'mods': continue
        folder, name = parts[1], parts[2]
        asset = name if files.get(folder) == name else folder + '-' + name
        if asset in names: raise SystemExit('two files would share the name ' + asset)
        names.add(asset)
        shutil.copyfile(os.path.join('mods', folder, name), os.path.join(out, asset))
    with open(os.path.join(out, 'mods-tree.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'tag': tag, 'tree': tree['tree']}, f, separators=(',', ':'))
    with open(os.path.join(out, 'mods-index.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'format': 1, 'mods': index['mods']}, f, separators=(',', ':'), ensure_ascii=False)
    print('release/: %d files and the two lists, tagged %s' % (len(names), tag))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
