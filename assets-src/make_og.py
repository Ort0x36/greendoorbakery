"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande (fachada redesenhada em vetor), o que é, onde fica, 2 selos verdadeiros (nota do Google e
"desde 2012") e três fotos reais do Instagram da padaria. JPEG abaixo de 300 KB."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
import logo  # noqa: E402

MARCA = logo.svg(rotulo="", sw=3.4)
ESTR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg>'
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@500;600;700&family=Young+Serif&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;display:grid;grid-template-columns:500px 1fr;background:#FAF8F2;color:#2A2A29;font-family:"Instrument Sans",sans-serif}}
.esq{{background:#565656;display:grid;place-items:center}}
.esq svg{{width:470px;height:470px}}
.dir{{padding:54px 56px 0 54px;display:flex;flex-direction:column}}
.k{{font:600 17px "Instrument Sans";letter-spacing:.16em;text-transform:uppercase;color:#2F5E3A}}
h1{{font:400 52px/1.1 "Young Serif",serif;margin-top:16px}}
h1 em{{font-style:normal;color:#2F5E3A}}
.selos{{display:flex;gap:12px;margin-top:24px}}
.s{{display:flex;align-items:center;gap:10px;padding:10px 18px;border-radius:999px;background:#565656;color:#fff;font:600 20px "Instrument Sans"}}
.s svg{{width:22px;height:22px;color:#F6D58E}}
.s.v{{background:#A3CBA7;color:#2F2F2E}}
.fotos{{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:10px;height:168px}}
.fotos img{{width:100%;height:100%;object-fit:cover;border-radius:12px 12px 0 0}}
</style></head><body>
<div class="esq">{MARCA}</div>
<div class="dir">
 <span class="k">Bakery · Stoneybatter, Dublin 7</span>
 <h1>Bread, cakes and pastries behind the <em>green door</em> on Manor Street</h1>
 <div class="selos"><span class="s">{ESTR}4.6 on Google</span><span class="s v">Since 2012</span></div>
 <div class="fotos"><img src="{IMG}/bread.jpg" style="object-position:50% 45%"><img src="{IMG}/swirl.jpg"><img src="{IMG}/tarts.jpg" style="object-position:50% 35%"></div>
</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
