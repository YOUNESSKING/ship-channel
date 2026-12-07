"""Wrap each <scene>/scene.js into <scene>/index.html (shared head: Oswald 700/500 + document serif, navy body) and copy the
shared module + fonts. Run after editing a scene.js: python3 build_pages.py"""
import glob, os, shutil
H = os.path.dirname(os.path.abspath(__file__)); head = open(os.path.join(H, "_head.html")).read()
for js in glob.glob(os.path.join(H, "*", "scene.js")):
    d = os.path.dirname(js); name = os.path.basename(d)
    open(os.path.join(d, "index.html"), "w").write(head.replace("TITLE", name) + open(js).read() + "\n</script></body></html>\n")
    shutil.copy(os.path.join(H, "common", "acr1.js"), d)
    if not os.path.isdir(os.path.join(d, "fonts")): shutil.copytree(os.path.join(H, "common", "fonts"), os.path.join(d, "fonts"))
print("pages built")
