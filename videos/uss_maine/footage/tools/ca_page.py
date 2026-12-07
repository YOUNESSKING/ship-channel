#!/usr/bin/env python3
"""ca_page.py META.jsonl LCCN/DATE/ed-1/SEQ ... : Chronicling America (LoC) newspaper page -> src/photos/news_<lccn>_<date>_p<seq>.jpg
via the page's IIIF service (half resolution, long side capped 3840). Writes title/rights/url per page."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from loc import get, UA
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
mf = sys.argv[1]
for a in sys.argv[2:]:
    lccn, date, ed, seq = a.split('/')
    try:
        d = get(f'https://www.loc.gov/resource/{lccn}/{date}/{ed}/?sp={seq}&fo=json')
        jp = next(p for p in d['page'] if p.get('mimetype') == 'image/jp2'); svc = jp['info'].rsplit('/info.json', 1)[0]
        stem = f'news_{lccn}_{date}_p{seq}'; f = f'src/photos/{stem}.jpg'
        subprocess.run(['curl', '-sS', '-L', '--retry', '4', '-A', UA, '-o', f + '.part', svc + '/full/pct:50/0/default.jpg'], check=True)
        im = Image.open(f + '.part'); im.load(); im = im.convert('RGB'); s = 3840 / max(im.size)
        if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        im.save(f, quality=90); os.remove(f + '.part')
        it = d.get('item', {})
        m = dict(stem=stem, group='E', id=a, url=f'https://www.loc.gov/resource/{lccn}/{date}/{ed}/?sp={seq}', title=f"{it.get('title') or lccn}, {date}, page {seq}",
                 date=date, rights=it.get('rights_advisory') or it.get('rights') or 'Chronicling America: no known restrictions (1898 newspaper, PD by age)', notes=None, summary=None,
                 contributors=['Chronicling America / National Digital Newspaper Program'], src_url=svc, file=f, w=im.size[0], h=im.size[1])
        open(mf, 'a').write(json.dumps(m) + '\n'); print('ok', stem, im.size, flush=True)
    except Exception as e: print('FAIL', a, e, flush=True)
