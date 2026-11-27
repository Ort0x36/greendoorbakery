"""Logo da The Green Door Bakery redesenhado em vetor a partir do logo do Instagram
(fachada em traço branco sobre grafite: toldo com babado, "the green door" e "BAKERY" no letreiro,
porta verde à esquerda, vitrine com luminária, bolo de dois andares e pães, três banquinhos
e a porta aberta à direita).

As letras viram curvas (path) a partir da Jost (OFL) em fontes-logo/, que é a geométrica
mais parecida com a letra do letreiro. O desenho é feito à mão em coordenadas medidas
no logo original ampliado (docs/ig/logo.jpg e o post 10-hd.jpg), 600 x 600 unidades.

svg(...)      logo completo (cabeçalho, logo.svg, imagem do link)
fachada(...)  só o desenho, com ganchos de classe para a fachada animada do topo do site
favicon()     a porta verde sozinha, para ficar legível em 16 a 32 px
"""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTES = pathlib.Path(__file__).resolve().parent / "fontes-logo"
GRAFITE = "#565656"
VERDE = "#A3CBA7"   # tinta da porta no logo
GIZ = "#F4F3EE"
_cache = {}


def _fonte(nome):
    if nome not in _cache:
        _cache[nome] = TTFont(str(FONTES / nome))
    return _cache[nome]


def texto(fonte, s, x, base, tam, esp=0.0):
    f = _fonte(fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap(); k = tam / f["head"].unitsPerEm
    pen = SVGPathPen(gs); cx = x
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, base)))
        cx += gs[g].width * k + esp
    return pen.getCommands(), cx - esp


def centrado(fonte, s, cx, base, tam, esp=0.0):
    w = texto(fonte, s, 0, 0, tam, esp)[1]
    return texto(fonte, s, cx - w / 2, base, tam, esp)[0]


def _babado(x0, x1, y, n, fundo):
    larg = (x1 - x0) / n
    d = "M%g %g" % (x0, y)
    for i in range(n):
        a = x0 + i * larg
        d += " Q%g %g %g %g" % (a + larg / 2, y + fundo * 2, a + larg, y)
    return d


def fachada(traco=GIZ, verde=VERDE, fundo=GRAFITE, sw=3, letreiro=True, vivo=False):
    """Desenho da fachada (conteúdo de um <svg viewBox="0 0 600 560">).
    vivo=True acrescenta as classes usadas na animação do site (porta, interior, raios)."""
    L = f'fill="none" stroke="{traco}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
    p = []
    # cornija, letreiro inclinado e faixa
    p.append(f'<path {L} d="M120 60H478V72H120Z M120 72 62 178H536L478 72 M62 178V190H536V178"/>')
    # babado do toldo
    p.append(f'<path {L} d="M64 190V202{_babado(64, 534, 202, 10, 9).split(" ", 2)[2]} V190"/>')
    # pilares
    p.append(f'<path {L} d="M70 204 92 486 M84 214 102 486 M528 204 506 486 M514 214 496 486"/>')
    # interior atrás da porta verde (aparece quando ela abre)
    cls = ' class="gd-interior"' if vivo else ""
    p.append(f'<rect{cls} x="118" y="232" width="76" height="248" fill="{fundo}"/>')
    if vivo:
        p.append('<rect class="gd-luz" x="118" y="232" width="76" height="248" fill="url(#gdLuz)"/>')
    # porta verde
    porta = (f'<rect x="118" y="232" width="76" height="248" fill="{verde}" stroke="{traco}" stroke-width="{sw}"/>'
             f'<path fill="none" stroke="{traco}" stroke-width="{sw * .8}" stroke-linejoin="round" '
             f'd="M127 246H151V356H127Z M161 246H185V356H161Z M127 396H151V468H127Z M161 396H185V468H161Z M130 372H150V379H130Z"/>'
             f'<circle cx="179" cy="376" r="4.5" fill="none" stroke="{traco}" stroke-width="{sw * .8}"/>')
    if vivo:
        porta = f'<g class="gd-porta">{porta}</g>'
    p.append(porta)
    p.append(f'<path {L} d="M110 226H202V484"/>')
    # vitrine
    if vivo:
        p.append('<rect class="gd-vitrine" x="216" y="228" width="156" height="170" fill="#F6D58E"/>')
    p.append(f'<path {L} d="M208 220H380V408H208Z M216 228H372V398H216Z M202 398H386V410H202Z"/>')
    # luminária e raios
    p.append(f'<path {L} d="M294 220V250 M262 276C262 254 326 254 326 276Z M286 276A8 8 0 0 0 302 276"/>')
    raios = f'<path {L} d="M268 290 254 300 M278 296 270 312 M294 298V316 M310 296 318 312 M320 290 334 300"/>'
    p.append(f'<g class="gd-raios">{raios}</g>' if vivo else raios)
    # bolo de dois andares no prato com pé
    p.append(f'<path {L} d="M230 372H284 M257 372V388 M242 390H272 M236 372V348H278V372 M244 348V330H270V348 M236 359C248 364 266 364 278 359 M257 330V322"/>')
    # pães encostados
    p.append(f'<path {L} d="M326 398C330 368 346 340 360 330C368 336 368 370 356 398Z M344 398C348 372 358 348 372 336C378 344 376 374 368 398 M334 356 348 362 M330 376 344 382 M354 362 368 368"/>')
    # banquinhos e mesinha
    for x0 in (204, 334):
        p.append(f'<path {L} d="M{x0} 420H{x0 + 46}V432H{x0}Z M{x0 + 6} 432V488 M{x0 + 40} 432V488 M{x0 + 6} 466H{x0 + 40}"/>')
    p.append(f'<path {L} d="M264 428H322V438H264Z M274 438V488 M312 438V488 M274 470H312"/>')
    # porta aberta da direita
    p.append(f'<path {L} d="M388 224H482V486 M396 232H474V486 M396 232V486"/>')
    p.append(f'<path {L} d="M410 240 470 234V484L410 478Z M420 254 460 250V368L420 370Z M422 410 460 408V456L422 454Z"/>')
    p.append(f'<circle cx="417" cy="380" r="3.5" fill="none" stroke="{traco}" stroke-width="{sw * .8}"/>')
    # degrau
    p.append(f'<path {L} d="M92 486H506V498H92Z M84 506H514"/>')
    if letreiro:
        d1 = centrado("jost-400.woff2", "the green door", 299, 112, 41, 1.4)
        d2 = centrado("jost-400.woff2", "BAKERY", 299, 163, 58, 12)
        p.append(f'<path fill="{traco}" d="{d1}"/><path fill="{traco}" d="{d2}"/>')
    return "".join(p)


def svg(fundo=GRAFITE, traco=GIZ, verde=VERDE, rotulo="The Green Door Bakery", raio=0, sw=3):
    aria = f'role="img" aria-label="{rotulo}"' if rotulo else 'aria-hidden="true"'
    bg = f'<rect width="600" height="600" rx="{raio}" fill="{fundo}"/>' if fundo else ""
    return (f'<svg viewBox="0 0 600 600" {aria}>{bg}'
            f'<g transform="translate(0 30)">{fachada(traco, verde, fundo or GRAFITE, sw)}</g></svg>')


def favicon():
    return ('<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="12" fill="#565656"/>'
            '<rect x="19" y="9" width="26" height="48" rx="1.5" fill="#A3CBA7" stroke="#F4F3EE" stroke-width="2.5"/>'
            '<path fill="none" stroke="#F4F3EE" stroke-width="2" d="M23.5 14H30V31H23.5Z M34 14H40.5V31H34Z M23.5 40H30V52H23.5Z M34 40H40.5V52H34Z"/>'
            '<circle cx="38" cy="36" r="1.8" fill="#F4F3EE"/></svg>')


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent / "logo-teste.svg"
    out.write_text(svg().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    print(out)
