# The Green Door Bakery · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - O logo (fachada com a porta verde) é redesenhado em vetor em `assets-src/logo.py`. As letras do letreiro viram curvas a partir da Jost (OFL) em `assets-src/fontes-logo/`. `fachada(vivo=True)` gera a versão animada do topo (a porta abre quando a padaria está aberta).
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (imagem do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. O Google mostra +353 89 474 9792, que vira `353894749792`; confirmar com a padaria antes de ligar.
- Horário (`HORAS` no script): bio do Instagram e Google, seg a sáb 7h às 17h, dom 9h às 15h, fuso `Europe/Dublin`.
- Itens do "Keep one for me" (`ITENS` no script): sourdough, rolls, cinnamon swirl, croissant, fruit tart e chocolate eclair, todos vistos nas fotos do Instagram ou citados na imprensa (Hot Press 2018, The Irish Road Trip). Trocar pela lista real da padaria.
- Fotos: `img/bread.jpg`, `swirl.jpg`, `tarts.jpg` e `coffee.jpg` são recortes do post de 13/07/2026 (colagem) e `shelf.jpg` do post de 08/12/2025, todos do @thegreendoorbakery. Só para a prévia.
- Fontes do site: Young Serif + Instrument Sans (Google Fonts).
