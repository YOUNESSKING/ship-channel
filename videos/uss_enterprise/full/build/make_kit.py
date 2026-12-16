"""Upload kit (HTML -> PDF, Nevada/Oriskany format): file + link, title, thumbnails, key frames, settings, description
(from YOUTUBE_DESCRIPTION_DRAFT.md), tags, pinned comment, facts to double-check, checklist.
usage: python3 build/make_kit.py MASTER.mp4"""
import html, os, subprocess, sys, glob, base64
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); V = os.path.dirname(FULL)
MASTER = sys.argv[1]
GOFILE = os.environ.get("GOFILE_LINK", "https://gofile.io/d/fEaAGjkr")
MD5 = os.environ.get("MASTER_MD5", "429284e746cf776ffd506cbc3deb4e95")
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", MASTER]).decode())
mm = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
D = open(os.path.join(FULL, "YOUTUBE_DESCRIPTION_DRAFT.md")).read()
parts = D.split("\n---\n")
desc = parts[1].strip()
tail = parts[2]
tags = tail.split("Tags (paste in the Tags field):", 1)[1].strip().split("\n")[0].strip()
pinned = tail.split("Pinned comment (post right after upload):", 1)[1].strip().split("\n")[0].strip()
facts = parts[3].split("Facts to double-check before publishing (approximate or single-source):", 1)[1].strip()
CSS = open(os.path.join(os.path.dirname(V), "oriskany/full/upload_kit/upload_kit.html")).read()
CSS = CSS[CSS.index("<style>"):CSS.index("</style>") + 8]
OUT = os.path.join(FULL, "upload_kit"); os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
b64 = lambda p: "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()
kf = []
for i, t in enumerate([1, 8, 15, 22, 30, 38, 45, 52]):   # key frames from the first minute
    p = os.path.join(OUT, "frames", f"kf_{i:02d}.jpg")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", MASTER, "-frames:v", "1", "-vf", "scale=400:-2", "-q:v", "4", p], check=True)
    kf.append((t, p))
T = os.path.join(V, "thumbnails", "vidiq")
th = [("V3c_1p3b_then_now_final", "<b>MAIN, upload with this one</b> (owner pick). Pair: “The Navy Spent 14 Years Figuring Out How to Scrap This Carrier”"),
      ("V1d_14_years_tow_final", "Test &amp; Compare. Pair: “8 Reactors, 14 Years, $1.3 Billion: The End of the USS Enterprise”")]
figs = "".join(f'<figure><img src="{b64(os.path.join(T, n + ".png"))}"><figcaption>{c}<br>{n}.png · phone size: '
               f'<img style="width:168px;vertical-align:middle" src="{b64(os.path.join(T, n + "_168.png"))}"></figcaption></figure>' for n, c in th)
frames = "".join(f'<figure style="width:23%;display:inline-block;margin:0 1% 8px 0"><img style="width:100%" src="data:image/jpeg;base64,'
                 f'{base64.b64encode(open(p, "rb").read()).decode()}"><figcaption>{mm(t)}</figcaption></figure>' for t, p in kf)
H = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>USS Enterprise YouTube upload kit</title>{CSS}</head><body>
<h1>USS Enterprise (CVN-65): YouTube upload kit</h1>
<div class="sub">Video file: uss_enterprise_full_v2.mp4 ({mm(round(dur))}, 1080p, −14 LUFS) · download: {html.escape(GOFILE)} · md5 {MD5} · Fleet's End</div>
<h2>1. Title</h2>
<div class="title">The Navy Spent 14 Years Figuring Out How to Scrap This Carrier</div>
<p class="note">vidIQ 94. Test &amp; Compare: “8 Reactors, 14 Years, $1.3 Billion: The End of the USS Enterprise” (90) · “Why It Cost $1.3 Billion to Throw Away the USS Enterprise” (89). 14 years = inactivation Dec 2012 to the tow, Nov 2026.</p>
<h2>2. Thumbnails</h2>
<div class="thumbs">{figs}</div>
<p class="note">Made with vidIQ from real Enterprise photos, checked by two critic agents (ship accuracy, click-through at phone size) and against the channel's thumbnail study. They are AI images: the video itself never shows them as real photos. Judge the Test &amp; Compare winner on day 7–14, not day 1.</p>
<h2 class="page-break">3. Key frames (first minute)</h2><div>{frames}</div>
<p class="note">First frame is a map (Mobile, Alabama). Watch the hook once before uploading.</p>
<h2 class="page-break">4. Upload settings</h2><table><tr><th>Setting</th><th>Value</th></tr>
<tr><td>Altered or synthetic content</td><td class="tick">YES (AI narration; maps and graphics made for this channel)</td></tr>
<tr><td>Made for kids</td><td>No</td></tr><tr><td>Category</td><td>Education</td></tr><tr><td>Language / caption language</td><td>English / English</td></tr>
<tr><td>License</td><td>Standard YouTube License</td></tr><tr><td>Chapters</td><td>Automatic from the timestamps in the description</td></tr>
<tr><td>End screen</td><td>The last 12 s are the end screen: add “subscribe” + one “best for viewer” video</td></tr>
<tr><td>Comments</td><td>On. Post and pin the comment in section 7 right after publishing; reply to veteran and family stories in the first 48 h</td></tr>
<tr><td>Spacing</td><td>At least 2 days from the previous upload (2–3 a week max)</td></tr></table>
<h2 class="page-break">5. Description (copy everything in the box)</h2><div class="box">{html.escape(desc)}</div>
<h2 class="page-break">6. Tags</h2><div class="box">{html.escape(tags)}</div>
<h2>7. First comment (post it, then pin it)</h2><div class="box">{html.escape(pinned)}</div>
<h2>8. Facts to double-check before publishing</h2><p>{html.escape(facts)}</p>
<h2>9. Before you press Publish</h2><table>
<tr><td>☐</td><td>Watched the master once (the last 12 s: the music lifts +14 dB after the last word)</td></tr>
<tr><td>☐</td><td>“Altered or synthetic content” = Yes</td></tr><tr><td>☐</td><td>Thumbnail V3c uploaded; V1d added in Test &amp; Compare with the second title</td></tr>
<tr><td>☐</td><td>Description pasted; chapters show in the preview; exactly 3 hashtags; no links</td></tr><tr><td>☐</td><td>Tags pasted; first comment posted and pinned</td></tr></table>
</body></html>"""
out = os.path.join(OUT, "upload_kit.html"); open(out, "w").write(H)
pdf = os.path.join(OUT, "USSEnterprise_YouTube_Upload_Kit.pdf")
chrome = (glob.glob("/opt/pw-browsers/**/chrome", recursive=True) + glob.glob("/root/.cache/hyperframes/chrome/**/chrome", recursive=True) + [None])[0]
subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", f"--print-to-pdf={pdf}", "--no-pdf-header-footer", "file://" + out], check=True, capture_output=True)
print("pdf", pdf, mm(dur))
