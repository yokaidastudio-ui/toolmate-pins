"""Fabrique les épingles Pinterest de toolmate.fr (1000x1500 JPEG).

Usage : python3 kit/build.py lot.json
lot.json = liste d'épingles :
[
  {
    "gabarit": "01-photo-plein-cadre",          # nom d'un fichier de kit/gabarits sans .html
    "photo": "/chemin/absolu/photo.jpg",        # photo locale (Unsplash téléchargée, ou photo du grimoire)
    "remplacements": [["texte exemple", "nouveau texte"], ...],  # chaque texte exemple doit exister UNE fois
    "sortie": "pins/2026-12/2026-12-07-slug.jpg" # chemin relatif à la racine du dépôt
  }
]
Les textes exemples de chaque gabarit sont visibles dans kit/gabarits/*.html
(attention aux apostrophes encodées &#39; dans les gabarits : les écrire telles quelles dans "texte exemple").
"""
import sys, json, re, os, asyncio, tempfile
from playwright.async_api import async_playwright

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
FONTS = f"""<style>
@font-face{{font-family:Marcellus;src:url("file://{KIT}/fonts/Marcellus-Regular.ttf")}}
@font-face{{font-family:Karla;src:url("file://{KIT}/fonts/Karla[wght].ttf");font-weight:100 900}}
</style>"""


def prepare(pin):
    html = open(os.path.join(KIT, "gabarits", pin["gabarit"] + ".html"), encoding="utf-8").read()
    html = re.sub(r'<script src="\./support\.js"></script>', "", html)
    html = re.sub(r'<link[^>]*fonts\.g[^>]*>', "", html)
    html = html.replace("<helmet>", FONTS)
    html = html.replace("</helmet>", "")
    html = re.sub(r'<script type="text/x-dc".*?</script>', "", html, flags=re.S)
    for old, new in pin.get("remplacements", []):
        n = html.count(old)
        if n != 1:
            raise SystemExit(f"[{pin['gabarit']}] texte exemple trouvé {n} fois (il faut 1) : {old!r}")
        html = html.replace(old, new)
    html = html.replace("{{PHOTO}}", "file://" + os.path.abspath(pin["photo"]))
    return html


async def main(lot):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1000, "height": 1500})
        for pin in lot:
            html = prepare(pin)
            with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
                f.write(html)
            await pg.goto("file://" + f.name)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(400)
            out = os.path.join(ROOT, pin["sortie"])
            os.makedirs(os.path.dirname(out), exist_ok=True)
            await pg.screenshot(path=out, type="jpeg", quality=88, clip={"x": 0, "y": 0, "width": 1000, "height": 1500})
            print("OK", pin["sortie"])
        await b.close()


if __name__ == "__main__":
    asyncio.run(main(json.load(open(sys.argv[1], encoding="utf-8"))))
