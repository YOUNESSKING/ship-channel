# 3D map data
Rebuild: python3 tools/maps/sat3d_fetch.py assets/maps3d/philippine_sea 118.5 7.0 131.0 15.5 --hz 7
Credits: NASA Blue Marble Next Generation w/ topography and bathymetry (public domain, via NASA GIBS); AWS Terrain Tiles (Mapzen; SRTM, GMTED, ETOPO1), open data.
USS Enterprise (us_east_gulf, Newport News -> Mobile tow): python3 tools/maps/sat3d_fetch.py assets/maps3d/us_east_gulf -98.5 23.0 -70.0 40.5 --hz 7
USS Enterprise (pacific_nw, Puget Sound / Hanford): python3 tools/maps/sat3d_fetch.py assets/maps3d/pacific_nw -125.5 44.5 -117.5 49.0 --hz 7
