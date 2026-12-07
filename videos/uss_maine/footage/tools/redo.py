#!/usr/bin/env python3
"""redo.py STEM... : forget downloaded stills (delete the file and its meta line in every *meta*.jsonl) so they can be fetched again."""
import sys, os, glob, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
st = set(sys.argv[1:])
for mf in glob.glob('*meta*.jsonl'):
    L = [l for l in open(mf) if l.strip()]; K = [l for l in L if json.loads(l)['stem'] not in st]
    if len(K) != len(L): open(mf, 'w').writelines(K); print(mf, len(L) - len(K), 'removed')
for s in st:
    for f in glob.glob(f'src/photos/{s}.jpg'): os.remove(f)
