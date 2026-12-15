# 3D map data
Rebuild: python3 tools/maps/sat3d_fetch.py assets/maps3d/philippine_sea 118.5 7.0 131.0 15.5 --hz 7
Credits: NASA Blue Marble Next Generation w/ topography and bathymetry (public domain, via NASA GIBS); AWS Terrain Tiles (Mapzen; SRTM, GMTED, ETOPO1), open data.
USS Enterprise (us_east_gulf, Newport News -> Mobile tow): python3 tools/maps/sat3d_fetch.py assets/maps3d/us_east_gulf -98.5 23.0 -70.0 40.5 --hz 7
USS Enterprise (pacific_nw, Puget Sound / Hanford): python3 tools/maps/sat3d_fetch.py assets/maps3d/pacific_nw -125.5 44.5 -117.5 49.0 --hz 7
Hawaii (USS Enterprise 1969 fire): python3 tools/maps/sat3d_fetch.py assets/maps3d/hawaii -161.5 18.0 -154.0 23.0 --hz 7
US south (USS Enterprise, Mobile -> Andrews TX): python3 tools/maps/sat3d_fetch.py assets/maps3d/us_south -106.0 25.0 -85.0 37.0 --hz 7
Caribbean (USS Enterprise, Cuba 1962): python3 tools/maps/sat3d_fetch.py assets/maps3d/caribbean -86.0 17.0 -70.0 27.5 --hz 7
SE Asia (USS Enterprise, Saigon 1975): python3 tools/maps/sat3d_fetch.py assets/maps3d/se_asia 102.0 6.5 112.5 14.0 --hz 7
USS Cole (gulf_of_aden, Aden 2000): python3 tools/maps/sat3d_fetch.py assets/maps3d/gulf_of_aden 40.5 10.0 50.5 17.5 --hz 7 (urllib needs SSL_CERT_FILE=/root/.ccr/ca-bundle.crt here)
USS Indianapolis (west_pacific: Tinian, Guam, the sinking site, Leyte): python3 tools/maps/sat3d_fetch.py assets/maps3d/west_pacific 119.5 6.0 148.5 21.0 --hz 7
USS Yorktown (central_pacific: Pearl Harbor, Midway, the wreck site, Papahānaumokuākea): python3 tools/maps/sat3d_fetch.py assets/maps3d/central_pacific -180.0 17.5 -154.0 33.0 --hz 7
USS Yorktown (coral_sea: Coral Sea battle area, Port Moresby, Tulagi): python3 tools/maps/sat3d_fetch.py assets/maps3d/coral_sea 143.0 -20.0 166.0 -6.0 --hz 7
