"""Fetch a real-colour satellite texture + an elevation/bathymetry height map for a lon/lat box (ship channel 3D maps, 2026-12-03;
owner: "maps are weak, make them cinematic, colours toward the real world").

Colour: NASA GIBS WMTS, layer BlueMarble_ShadedRelief_Bathymetry (Blue Marble Next Generation with topography + bathymetry, NASA,
public domain), EPSG:4326, level 7 = 2.25 deg tiles of 512 px (~490 m/px).
Height: AWS Terrain Tiles (terrarium PNG, open data: Mapzen / SRTM / GMTED / ETOPO1 bathymetry), Web-Mercator tiles resampled to the
same equirectangular box. Output: <out>/sat.jpg, <out>/height.png (16-bit grey, metres +11000 so the deepest trench is > 0),
<out>/height_f32.bin (float32 metres, half the height grid, for map3d.js), <out>/meta.json (bounds, size, height range, grid).
Generated media: git-ignored; re-run this script to rebuild them. Tiles are cached in <out>/cache.

usage: python3 sat3d_fetch.py OUTDIR lon0 lat0 lon1 lat1 [--hz 8]
"""
import io, json, math, os, sys, urllib.request
from PIL import Image
import numpy as np

GIBS = "https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/BlueMarble_ShadedRelief_Bathymetry/default/500m/{z}/{y}/{x}.jpeg"
TERR = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"

def get(url, cache):
    p = os.path.join(cache, url.split('://', 1)[1].replace('/', '_'))
    if not os.path.exists(p):
        with urllib.request.urlopen(url, timeout=60) as r: data = r.read()
        open(p, 'wb').write(data)
    return open(p, 'rb').read()

def main():
    out = sys.argv[1]; lon0, lat0, lon1, lat1 = map(float, sys.argv[2:6])
    hz = int(sys.argv[sys.argv.index('--hz') + 1]) if '--hz' in sys.argv else 8
    cache = os.path.join(out, 'cache'); os.makedirs(cache, exist_ok=True)
    # ---- colour (EPSG:4326, level 7)
    z, ext = 7, 2.25
    x0, x1 = int((lon0 + 180) // ext), int((lon1 + 180) // ext); y0, y1 = int((90 - lat1) // ext), int((90 - lat0) // ext)
    mos = Image.new('RGB', ((x1 - x0 + 1) * 512, (y1 - y0 + 1) * 512))
    for ty in range(y0, y1 + 1):
        for tx in range(x0, x1 + 1):
            mos.paste(Image.open(io.BytesIO(get(GIBS.format(z=z, y=ty, x=tx), cache))).convert('RGB'), ((tx - x0) * 512, (ty - y0) * 512))
    ppd = 512 / ext; L = -180 + x0 * ext; T = 90 - y0 * ext
    box = (round((lon0 - L) * ppd), round((T - lat1) * ppd), round((lon1 - L) * ppd), round((T - lat0) * ppd))
    sat = mos.crop(box); sat.save(os.path.join(out, 'sat.jpg'), quality=92)
    W, H = sat.size
    # ---- height (terrarium, web mercator) resampled onto the same equirectangular grid (at half resolution)
    hw, hh = W // 2, H // 2
    lons = lon0 + (np.arange(hw) + .5) / hw * (lon1 - lon0); lats = lat1 - (np.arange(hh) + .5) / hh * (lat1 - lat0)
    n = 2 ** hz
    fx = (lons + 180) / 360 * n
    fy = (1 - np.log(np.tan(np.radians(lats)) + 1 / np.cos(np.radians(lats))) / math.pi) / 2 * n
    tiles = {}
    def tile(tx, ty):
        if (tx, ty) not in tiles:
            a = np.asarray(Image.open(io.BytesIO(get(TERR.format(z=hz, x=tx, y=ty), cache))).convert('RGB')).astype(np.float64)
            tiles[(tx, ty)] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
        return tiles[(tx, ty)]
    hgt = np.zeros((hh, hw))
    for j in range(hh):
        ty = int(fy[j]); py = min(255, int((fy[j] - ty) * 256))
        for i in range(hw):
            tx = int(fx[i]); px = min(255, int((fx[i] - tx) * 256))
            hgt[j, i] = tile(tx, ty)[py, px]
    enc = np.clip(hgt + 11000, 0, 65535).astype(np.uint16)
    Image.fromarray(enc).save(os.path.join(out, 'height.png'))
    g = np.asarray(Image.fromarray(hgt.astype(np.float32), mode='F').resize((hw // 2, hh // 2), Image.BILINEAR)).astype('<f4')
    g.tofile(os.path.join(out, 'height_f32.bin'))                        # the mesh grid the browser reads (map3d.js)
    json.dump(dict(bounds=[lon0, lat0, lon1, lat1], sat=[W, H], height=[hw, hh], hmin=float(hgt.min()), hmax=float(hgt.max()), offset=11000, grid=[hw // 2, hh // 2],
                   credits=['Blue Marble Next Generation w/ topography & bathymetry: NASA Earth Observatory (public domain), via NASA GIBS',
                            'Elevation & bathymetry: AWS Terrain Tiles (Mapzen; SRTM, GMTED, ETOPO1), open data']),
              open(os.path.join(out, 'meta.json'), 'w'), indent=1)
    print('sat', W, H, 'height', hw, hh, 'range', round(hgt.min()), round(hgt.max()))

if __name__ == '__main__':
    main()
