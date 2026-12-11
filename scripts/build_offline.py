"""Erzeugt desktop/resources/index.html: index.html mit eingebetteten Schriften (offline lauffähig)."""
import base64, pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS_URL = "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA})).read()

css = get(CSS_URL).decode()
faces = []
for subset, block in re.findall(r"/\* (\S+) \*/\s*(@font-face\s*\{[^}]*\})", css):
    if subset != "latin":
        continue
    url = re.search(r"url\((https://[^)]+)\)", block).group(1)
    faces.append(block.replace(url, "data:font/woff2;base64," + base64.b64encode(get(url)).decode()))
if not faces:
    raise SystemExit("Keine Schriften gefunden")

html = (ROOT / "index.html").read_text(encoding="utf-8")
html, n = re.subn(r'<link rel="preconnect"[^>]*>\s*<link href="https://fonts\.googleapis\.com[^>]*>',
                  lambda m: "<style>" + "\n".join(faces) + "</style>", html)
if n != 1:
    raise SystemExit("Font-Link in index.html nicht gefunden")
out = ROOT / "desktop" / "resources" / "index.html"
out.write_text(html, encoding="utf-8")
print(f"{out} geschrieben ({out.stat().st_size} Bytes, {len(faces)} Schriften)")
