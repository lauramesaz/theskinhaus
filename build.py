# -*- coding: utf-8 -*-
# The Skin Haus · genera todas las páginas a partir de datos.py.   Uso:  python3 build.py
# v3 "fluida": arcos, círculos, gotas, islas marfil, cinta de frases y camino con curva.
import os, time, json, re, datetime, subprocess
from urllib.parse import quote
from datos import *
from ampliacion import NOSOTROS_TEXTO, VALORACION_TEXTO   # 27-oct-2026: páginas más completas
import blog
import codigos_wa
import calculadora   # /cuando-repetir (9-nov-2026): calculadora permanente, armada desde tu-fecha.html
from respuestas_ia import EN_CORTO, EN_CORTO_FECHA, EN_CORTO_FECHA_DE, PREGUNTA_DE, FAQ_NUEVAS, FAQ_H2   # 29-nov-2026: bloques "En corto" para la IA

AQUI = os.path.dirname(os.path.abspath(__file__))
# 7-dic-2026: la versión de app.js (?v=) es la huella de su contenido, no la hora del build. Antes cambiaba en cada
# build y TODAS las páginas quedaban como "cambiadas hoy" (sitemap y avisos a Bing con 70 páginas falsas cada día).
import zlib
V = zlib.crc32(open(os.path.join(AQUI, "assets", "app.js"), "rb").read())
FL = "&#8594;"  # flecha
CIRC = '<span class="circ">%s</span>' % FL


def wa(msg="Hola, quiero agendar una valoración en The Skin Haus."):
    return "https://wa.me/%s?text=%s" % (WHATSAPP, quote(msg))


# 9-nov-2026 (ventas, tanda 1): cada página manda a WhatsApp un mensaje con su nombre, y los enlaces a /valoracion
# llevan ?interes=<slug del tratamiento>&desde=<página> (app.js preselecciona el tratamiento y lo dice en el mensaje).
def msg_pag(nombre):
    return "Hola, vengo de la página de %s y quiero agendar mi valoración." % nombre


def boton_wa(msg, origen, texto="Agenda por WhatsApp"):
    return '<a class="btn lleno" href="%s" target="_blank" rel="noopener" data-origen="%s">%s</a>' % (wa(msg), origen, texto)


def por_formulario(origen):
    return '<a class="subrayado formu" href="valoracion" data-origen="%s">o agenda por formulario</a>' % origen


def foto(n):
    if n.startswith("assets/"):               # ruta completa sin extensión (p. ej. assets/equipo/valeria-enciso)
        return n + ".webp"
    return "assets/fotos/%s.webp" % n          # WebP: ~65 % más liviano (19-oct-2026)


def foto_jpg(n):
    if n.startswith("assets/"):
        return n + ".jpg"
    return "assets/fotos/%s.jpg" % n           # para redes sociales y datos estructurados


# 9-nov-2026 (ronda 3, velocidad en celular): las fotos grandes (1050–1400 px de ancho) tienen una copia de 720 px
# (assets/fotos/<nombre>-720.webp, hecha con _fotos_720.py). La foto principal de cada página la ofrece con srcset:
# un celular de pantalla normal baja la de 720 (la mitad de peso) y uno de pantalla muy densa o un computador, la
# grande de siempre. Se ve igual. Si una foto no tiene copia (p. ej. una nueva), sale como antes, sin srcset.
# De paso cada <img> lleva su ancho y alto reales (el recorte lo sigue haciendo el CSS con object-fit).
SIZES_ARCO = "(max-width:860px) 83vw, 540px"       # arco de la primera pantalla (ancho pintado, contando el recorte)
SIZES_CIRC = "(max-width:860px) 73vw, 460px"       # círculo de la primera pantalla
SIZES_ART = "(max-width:860px) 92vw, 1040px"       # foto del artículo del blog
_MEDIDAS = {}


def medidas(src):
    """(ancho, alto) de un .webp, leído de la cabecera del archivo (sin librerías)."""
    if src not in _MEDIDAS:
        with open(os.path.join(AQUI, src), "rb") as f:
            b = f.read(32)
        if b[12:16] == b"VP8 ":
            m = (int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF)
        elif b[12:16] == b"VP8L":
            v = int.from_bytes(b[21:25], "little")
            m = ((v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1)
        elif b[12:16] == b"VP8X":
            m = (int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1)
        else:
            raise SystemExit("build.py: no pude leer las medidas de " + src)
        _MEDIDAS[src] = m
    return _MEDIDAS[src]


def srcset(src, sizes):
    """(srcset, sizes) si la foto tiene copia de 720 px; si no, None."""
    chica = src[:-5] + "-720.webp"
    if sizes and src.endswith(".webp") and medidas(src)[0] > 720 and os.path.exists(os.path.join(AQUI, chica)):
        return "%s 720w, %s %dw" % (chica, src, medidas(src)[0]), sizes
    return None


def img(n, alt="", sizes=None, extra=""):
    src = foto(n)
    ss = srcset(src, sizes)
    return '<img src="%s"%s alt="%s" width="%d" height="%d"%s>' % (
        src, ' srcset="%s" sizes="%s"' % ss if ss else "", alt, medidas(src)[0], medidas(src)[1], extra)


def precarga_img(n, sizes):
    """Precarga de la foto principal, con las mismas opciones que su <img> (si no coinciden, se baja dos veces)."""
    ss = srcset(foto(n), sizes)
    if ss:   # sin href: un navegador que no entienda imagesrcset no precarga nada, en vez de bajar la grande de más
        return '<link rel="preload" as="image" imagesrcset="%s" imagesizes="%s" fetchpriority="high">\n' % ss
    return '<link rel="preload" as="image" href="%s" fetchpriority="high">\n' % foto(n)


def foto_trat(t):
    """27-oct-2026: foto propia por tratamiento (Higgsfield, assets/fotos/<slug>.webp) si existe; si no, la genérica."""
    return t["slug"] if os.path.exists(os.path.join(AQUI, "assets", "fotos", t["slug"] + ".webp")) else t["foto"]


def logo(clase="compacto", descriptor=False):
    d = '<span class="barra"></span><span class="desc"><span>MEDICAL</span><span>AESTHETICS</span></span>' if descriptor else ""
    return '<span class="logo %s" aria-label="The Skin Haus"><span class="nombre"><span class="the">THE</span><span class="sh">SKIN</span><span class="sh">HAUS</span></span>%s</span>' % (clase, d)


# "Cómo llegar" (pie, /valoracion, "Dónde estamos" y /ig): una sola dirección, la búsqueda en Google Maps de la
# DIRECCION de datos.py. Las COORDENADAS de datos.py quedan para los datos estructurados (geo, hasMap).
MAPS_URL = "https://www.google.com/maps/search/?api=1&amp;query=" + quote(DIRECCION.replace(" · ", ", "))


# ---------------------------------------------------------------- piezas
def cabecera(activo):
    items = [("medicina-estetica", "Estética"), ("medicina-vascular", "Vascular"), ("blog/", "Blog"), ("nosotros", "Nosotros")]
    links = "".join('<a href="%s"%s>%s</a>' % (h, ' class="activo"' if h == activo else "", t) for h, t in items)
    return '''<header class="cab"><div class="cab-in">
<a href="./" aria-label="Inicio">%s</a>
<nav class="menu" aria-label="Principal">%s<a class="btn lleno" href="valoracion">Agenda tu valoración</a></nav>
<button class="hamb" aria-label="Menú" aria-expanded="false"><span></span><span></span></button>
</div></header>''' % (logo(), links)


def pie(msg=None):
    # 7-nov-2026: el pie enlaza TODOS los tratamientos (antes solo 6 de estética; armonización, peelings, manchas,
    # microagujas, limpieza, cicatrices e hiperhidrosis casi no recibían enlaces internos). Mismas 4 columnas:
    # en dos de ellas va un segundo grupo debajo (La clínica, Visítanos).
    li = lambda lista: "".join('<li><a href="%s">%s</a></li>' % (t["slug"], t["nombre"]) for t in lista)
    return '''<footer class="pie-web"><div class="caja">
<div class="pie-grid">
  <div>%s<p class="frase-marca" style="margin-top:36px;max-width:15em">Cuidamos la piel con ciencia, sensibilidad y una mirada profundamente personal.</p></div>
  <div><h4>Medicina estética</h4><ul>%s<li><a href="medicina-estetica">Ver todos</a></li></ul></div>
  <div><h4>También tratamos</h4><ul>%s</ul>
    <h4 class="pie-sig">La clínica</h4><ul><li><a href="nosotros">Nosotros</a></li><li><a href="%s">%s</a></li><li><a href="preguntas-frecuentes">Preguntas frecuentes</a></li><li><a href="blog/">Blog</a></li></ul></div>
  <div><h4>Medicina vascular</h4><ul>%s</ul>
    <h4 class="pie-sig">Visítanos</h4><ul><li>%s</li><li><a href="%s" target="_blank" rel="noopener">WhatsApp %s</a></li><li><a href="%s" target="_blank" rel="noopener" data-ev="clic_como_llegar" data-destino="google-maps">Cómo llegar</a></li></ul></div>
</div>
<div class="pie-final"><span>The Skin Haus · %s · Colombia</span><span>Los resultados varían en cada persona. Toda indicación requiere valoración médica.</span><span>Web y SEO: <a href="https://posicion-seo.com/">Visibla</a></span></div>
</div></footer>''' % (logo("completo", True), li(ESTETICA), li(BUSQUEDAS), MEDICA_ESTETICA["slug"], MEDICA_ESTETICA["nombre"], li(VASCULAR),
                     DIRECCION, wa(msg) if msg else wa(), TELEFONO_VISIBLE, MAPS_URL, CIUDAD)


WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'

SELLO = '''<svg class="sello" viewBox="0 0 124 124" aria-hidden="true"><defs><path id="rueda" d="M62,62 m-46,0 a46,46 0 1,1 92,0 a46,46 0 1,1 -92,0"/></defs>
<text><textPath href="#rueda" textLength="286" lengthAdjust="spacing">Estética · Vascular · Pereira · The Skin Haus ·</textPath></text><circle cx="62" cy="62" r="3" fill="#C6A88F"/></svg>'''


# Medición (aprobada por Laura 20-oct-2026): Google Analytics 4 (cuenta aparte "The Skin Haus") + Clarity (proyecto
# "The Skin Haus", sector Salud). El clic a WhatsApp se cuenta en app.js (evento clic_whatsapp).
GA4 = "G-79WV8JCLPD"
CLARITY = "z0v793pqdy"
HEAD_MEDICION = (
    '<script async src="https://www.googletagmanager.com/gtag/js?id=' + GA4 + '"></script>\n'
    "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
    "gtag('js',new Date());gtag('config','" + GA4 + "');</script>\n"
    '<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};'
    't=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];'
    'y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","' + CLARITY + '");</script>\n'
)


# 7-nov-2026 (CLS): lo que saltaba en /medicina-estetica (0,157) y /toxina-botulinica (0,105) era el titular. La hoja
# de Google Fonts llega tarde a propósito (media=print + onload, para no frenar el primer pintado), así que el
# titular se pintaba con una fuente del sistema más ancha, en 3 líneas, y al llegar Cormorant/Libre Caslon quedaba
# en 2: todo lo de abajo subía 44 px. El arreglo son los RESPALDOS de abajo, no la forma de cargar las fuentes.
# Se probó declarar las fuentes en la página y precargarlas: el CLS también quedaba en 0, pero el primer pintado
# pasaba de 1,0 a 2,1 s en muchas corridas y el LCP subía hasta 0,9 s en Lighthouse móvil. Con la hoja de siempre +
# respaldos: CLS 0 y casi los mismos tiempos de antes.
FUENTES_GOOGLE = ("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400;1,500"
                  "&family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital@0;1&display=swap")
# Respaldos con medidas ajustadas: si un texto se pinta antes de que llegue la fuente de marca, se pinta con una
# fuente del sistema escalada para ocupar el mismo ancho y alto (size-adjust + ascent/descent). Así corta las líneas
# casi siempre en el mismo sitio y nada se mueve cuando llega la buena. Proporciones medidas en Chrome el 7-nov-2026
# con TODOS los textos de las 53 páginas (ancho con la fuente de marca ÷ ancho con la del sistema; entre el 10 % y el
# 90 % de los textos la proporción varía ±1,5 %). Noto Serif (Android) no está en este Mac: usa la proporción de
# Georgia, que tiene un ancho parecido.
# (familia CSS, estilo, peso, [nombres locales], size-adjust, ascenso, descenso de la fuente de marca)
_TIMES_IT = ["Times New Roman Italic", "TimesNewRomanPS-ItalicMT", "Liberation Serif Italic", "LiberationSerif-Italic", "Tinos Italic", "Tinos-Italic"]
_TIMES = ["Times New Roman", "TimesNewRomanPSMT", "Liberation Serif", "LiberationSerif", "Tinos", "Tinos-Regular"]
_GEORGIA_IT, _GEORGIA = ["Georgia Italic", "Georgia-Italic"], ["Georgia", "Georgia-Regular"]
_NOTO_IT, _NOTO = ["Noto Serif Italic", "NotoSerif-Italic"], ["Noto Serif", "NotoSerif-Regular", "NotoSerif"]
_BIG = ["Big Caslon Medium", "BigCaslon-Medium", "Big Caslon"]
RESPALDOS = [
    # Cormorant Garamond cursiva (acentos en cursiva) → --cursiva
    ("SH Cormorant Times", "italic", "400 500", _TIMES_IT, 0.869, 0.92, 0.29),
    ("SH Cormorant Georgia", "italic", "400 500", _GEORGIA_IT, 0.771, 0.92, 0.29),
    ("SH Cormorant Noto", "italic", "400 500", _NOTO_IT, 0.771, 0.92, 0.29),
    # Libre Caslon Display (titulares) → --serif
    ("SH Caslon Big", "normal", "400", _BIG, 0.911, 0.97, 0.27),
    ("SH Caslon Times", "normal", "400", _TIMES, 0.914, 0.97, 0.27),
    ("SH Caslon Georgia", "normal", "400", _GEORGIA, 0.834, 0.97, 0.27),
    ("SH Caslon Noto", "normal", "400", _NOTO, 0.834, 0.97, 0.27),
    # Libre Caslon Text (textos largos, preguntas, datos) → --serif-texto
    ("SH Texto Big", "normal", "400", _BIG, 1.180, 0.97, 0.26),
    ("SH Texto Times", "normal", "400", _TIMES, 1.175, 0.97, 0.26),
    ("SH Texto Times", "italic", "400", _TIMES_IT, 1.175, 0.97, 0.26),
    ("SH Texto Georgia", "normal", "400", _GEORGIA, 1.072, 0.97, 0.26),
    ("SH Texto Georgia", "italic", "400", _GEORGIA_IT, 1.049, 0.97, 0.26),
    ("SH Texto Noto", "normal", "400", _NOTO, 1.072, 0.97, 0.26),
    ("SH Texto Noto", "italic", "400", _NOTO_IT, 1.049, 0.97, 0.26),
]
FUENTES_CSS = "".join(
    "@font-face{font-family:'%s';font-style:%s;font-weight:%s;src:%s;size-adjust:%.1f%%;ascent-override:%.1f%%;"
    "descent-override:%.1f%%;line-gap-override:0%%}" % (fam, est, peso, ",".join('local("%s")' % n for n in nombres),
                                                        ajuste * 100, asc / ajuste * 100, desc / ajuste * 100)
    for fam, est, peso, nombres, ajuste, asc, desc in RESPALDOS)

_CSS = None


def estilo_en_linea():
    """27-oct-2026 (velocidad): el CSS va dentro de cada página en vez de un archivo aparte que bloquea el
    primer pintado. PageSpeed móvil mostraba ~2 s de 'retraso en la renderización' de la foto principal."""
    global _CSS
    if _CSS is None:
        css = open(os.path.join(AQUI, "assets", "estilo.css"), encoding="utf-8").read()
        css = re.sub(r"url\((textura-[a-z]+\.jpg)\)", r"url(assets/\1)", css)     # rutas relativas a assets/
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)                            # sin comentarios
        _CSS = re.sub(r"\n\s*", "\n", css).strip()
    return _CSS


def pagina(archivo, titulo, descripcion, cuerpo, activo="", jsonld=None, imagen="retrato", tipo="website", precarga=True, robots=None, precarga_sizes=SIZES_ARCO, extra_head="", wa_msg=None, pie_msg=None, desde=None, interes=None, etiqueta_wa=True):
    """desde: de qué página viene quien hace clic en "Agenda tu valoración" (por defecto, esta misma; False = no marcar).
    interes: slug del tratamiento que debe quedar elegido en el formulario. etiqueta_wa: píldora con texto en celular."""
    url = DOMINIO + "/" + ("" if archivo == "index" else archivo[:-5] if archivo.endswith("/index") else archivo)
    ld = '<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False) if jsonld else ""
    ld = HEAD_MEDICION + ld
    html = '''<!doctype html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<base href="/">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">%s
<meta property="og:type" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">
<meta property="og:url" content="%s"><meta property="og:image" content="%s/%s"><meta property="og:locale" content="es_CO">
<meta name="theme-color" content="#FAF8F3">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
%s<link href="%s" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="%s" rel="stylesheet"></noscript>
<style>%s%s</style>
%s
</head>
<body>
%s
<main>
%s
</main>
%s
<a class="wa%s" href="%s" target="_blank" rel="noopener" aria-label="%s">%s%s</a>
<script src="assets/app.js?v=%d" defer></script>
</body>
</html>''' % (titulo, descripcion, url, ('\n<meta name="robots" content="%s">' % robots if robots else "") + extra_head, tipo, titulo, descripcion, url, DOMINIO, foto_jpg(imagen),
              precarga_img(imagen, precarga_sizes) if precarga else "", FUENTES_GOOGLE, FUENTES_GOOGLE,
              FUENTES_CSS, estilo_en_linea(), ld,
              cabecera(activo), cuerpo, pie(pie_msg or wa_msg), " pildora" if etiqueta_wa else "", wa(wa_msg) if wa_msg else wa(),
              "Agenda por WhatsApp" if etiqueta_wa else "Escríbenos por WhatsApp", WA_SVG,
              "<span>Agenda por WhatsApp</span>" if etiqueta_wa else "", V)
    if desde is not False:
        ruta = "inicio" if archivo == "index" else archivo[:-5] if archivo.endswith("/index") else archivo
        consulta = ("interes=%s&amp;" % interes if interes else "") + "desde=" + (desde or ruta)
        html = html.replace('href="valoracion"', 'href="valoracion?%s"' % consulta)
    os.makedirs(os.path.dirname(os.path.join(AQUI, archivo)), exist_ok=True)
    with open(os.path.join(AQUI, archivo + ".html"), "w", encoding="utf-8") as f:
        f.write(html)


def palabras(html):
    """Envuelve cada palabra del titular para animarla; mantiene la cursiva <em> por palabra."""
    out, i = [], 0
    for trozo in re.split(r"(<em>.*?</em>)", html):
        if not trozo:
            continue
        cursiva = trozo.startswith("<em>")
        texto = trozo[4:-5] if cursiva else trozo
        for w in texto.split():
            i += 1
            w = "<em>%s</em>" % w if cursiva else w
            out.append('<span class="w"><span style="--i:%d">%s</span></span>' % (i, w))
    return " ".join(out)


# íconos de línea por tratamiento (trazo fino, se ven en la tarjeta)
ICONOS = {
    "toxina-botulinica": '<path d="M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16z"/><path d="M8.5 10.5c1-.8 2-.8 3 0M12.5 10.5c1-.8 2-.8 3 0M9 15c1.8 1.3 4.2 1.3 6 0"/><path d="M9 3.5h6"/>',
    "acido-hialuronico": '<path d="M12 3s6 6.8 6 11a6 6 0 0 1-12 0c0-4.2 6-11 6-11z"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5"/>',
    "bioestimuladores": '<path d="M12 12m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0"/><path d="M12 12m-5 0a5 5 0 1 0 10 0a5 5 0 1 0-10 0"/><path d="M12 12m-8.5 0a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0" stroke-dasharray="2 3"/>',
    "skinboosters": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4"/><path d="M12 8.5l1.2 2.3 2.3 1.2-2.3 1.2L12 15.5l-1.2-2.3L8.5 12l2.3-1.2z"/>',
    "peelings-medicos": '<path d="M4 8l8-4 8 4-8 4-8-4z"/><path d="M4 12l8 4 8-4"/><path d="M4 16l8 4 8-4"/>',
    "microagujas": '<path d="M6 6h.01M10 6h.01M14 6h.01M18 6h.01M6 10h.01M10 10h.01M14 10h.01M18 10h.01M6 14h.01M10 14h.01M14 14h.01M18 14h.01M6 18h.01M10 18h.01M14 18h.01M18 18h.01" stroke-width="2.4"/>',
    "manchas-y-melasma": '<path d="M12 12m-4 0a4 4 0 1 0 8 0a4 4 0 1 0-8 0"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>',
    "limpieza-facial-medica": '<path d="M8 15m-4 0a4 4 0 1 0 8 0a4 4 0 1 0-8 0"/><path d="M16.5 8.5m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0"/><path d="M17 17m-1.8 0a1.8 1.8 0 1 0 3.6 0a1.8 1.8 0 1 0-3.6 0"/>',
    "aranitas-vasculares": '<path d="M12 21V12M12 12l-5-5M12 12l5-5M7 7l-3 1M7 7l-1-3M17 7l3 1M17 7l1-3M12 16l-3 2M12 16l3 2"/>',
    "varices": '<path d="M10 3c0 4-3 5-3 9s3 5 3 9"/><path d="M15 3c0 3 2 4 2 7s-3 3-3 6 1 3 1 5"/>',
    "eco-doppler-venoso": '<path d="M3 12h3l2-5 3 10 3-8 2 3h5"/>',
    "cuperosis-y-rojeces": '<path d="M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16z"/><path d="M8 13.5h.01M9.5 15h.01M14.5 15h.01M16 13.5h.01" stroke-width="2.4"/><path d="M10 10h.01M14 10h.01" stroke-width="2"/>',
    "relleno-de-labios": '<path d="M3 12c2.5-3 5-4.5 6.5-4.5 1 0 1.8.6 2.5 1.3.7-.7 1.5-1.3 2.5-1.3C16 7.5 18.5 9 21 12c-2.5 3-5.5 4.5-9 4.5S5.5 15 3 12z"/><path d="M3 12h18"/>',
    "tratamiento-de-ojeras": '<path d="M2.5 11S6 5.5 12 5.5s9.5 5.5 9.5 5.5-3.5 5.5-9.5 5.5S2.5 11 2.5 11z"/><path d="M12 11m-2.4 0a2.4 2.4 0 1 0 4.8 0a2.4 2.4 0 1 0-4.8 0"/><path d="M7 19.5c1.5.8 3.2 1.2 5 1.2s3.5-.4 5-1.2"/>',
    "armonizacion-facial": '<path d="M12 3c-4 0-6.5 3.2-6.5 7.5 0 5 3.2 10.5 6.5 10.5s6.5-5.5 6.5-10.5C18.5 6.2 16 3 12 3z"/><path d="M12 3v18" stroke-dasharray="1.5 2.5"/><path d="M8.5 10.5h2M13.5 10.5h2"/>',
    "hiperhidrosis": '<path d="M9 4s4 4.6 4 7.4a4 4 0 0 1-8 0C5 8.6 9 4 9 4z"/><path d="M17 10s2.6 3 2.6 4.8a2.6 2.6 0 0 1-5.2 0c0-1.8 2.6-4.8 2.6-4.8z"/>',
    "cicatrices-de-acne": '<path d="M3 15c2 0 2-3 4.5-3S9.5 15 12 15s2-3 4.5-3 2.5 3 4.5 3"/><path d="M3 19c2 0 2-2 4.5-2S9.5 19 12 19s2-2 4.5-2 2.5 2 4.5 2"/><path d="M8 7h.01M12 5h.01M16 7h.01" stroke-width="2.4"/>',
}


def icono(slug):
    return '<span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span>' % ICONOS.get(slug, ICONOS["skinboosters"])


def tarjeta_trat(t):
    que, d1, d2 = CLAVE[t["slug"]]
    return ('<a class="ttrat rev" href="%s">%s<span class="que">%s</span><h3>%s</h3><p>%s</p>'
            '<span class="datos-mini"><span>%s</span><span>%s</span></span><span class="ver">Ver tratamiento %s</span></a>') % (
        t["slug"], icono(t["slug"]), que, t["nombre"], t["linea"], d1, d2, FL)


def hero(ceja, titulo, sub, foto_arco, foto_circ, acciones="", corto=False, alt="", h1_ceja=False):
    """h1_ceja=True: el <h1> es la ceja (con la búsqueda, p. ej. 'Medicina estética en Pereira') y el
    titular de marca se ve igual pero como párrafo. Así el diseño no cambia y Google lee la búsqueda."""
    if h1_ceja:
        cab = '<h1 class="ceja rev">%s</h1><p class="titular-vivo h1v">%s</p>' % (ceja, palabras(titulo))
    else:
        cab = '<p class="ceja rev">%s</p><h1 class="titular-vivo">%s</h1>' % (ceja, palabras(titulo))
    return '''<section class="hero%s">
  <div class="aura a1"></div>
  <div class="texto">%s<p class="sub rev">%s</p>%s</div>
  <div class="compo">%s<div class="arco">%s</div><div class="circulo rev" data-vel="-0.08">%s</div></div>
</section>''' % (" corto" if corto else "", cab, sub, acciones, SELLO, img(foto_arco, alt, SIZES_ARCO, ' fetchpriority="high"'), img(foto_circ, "", SIZES_CIRC))


def cinta(frases):
    s = "".join("<span>%s</span>" % f for f in frases)
    return '<div class="cinta" aria-hidden="true"><div class="pista">%s%s</div></div>' % (s, s)


def faq(pares):
    return '<div class="faq">%s</div>' % "".join(
        '<details class="rev"><summary>%s<span class="circ">+</span></summary><p>%s</p></details>' % p for p in pares)


def cierre(titulo="Hablemos de tu piel.", ceja="Valoración médica", msg=None, wa_primero=False):
    """wa_primero=True (blog): el botón grande abre WhatsApp y el formulario queda de enlace discreto."""
    if wa_primero:
        botones = boton_wa(msg or "Hola, quiero agendar una valoración en The Skin Haus.", "cierre") + por_formulario("cierre")
    else:
        botones = '<a class="btn lleno" href="valoracion">Agenda tu valoración</a><a class="enlace" href="%s" target="_blank" rel="noopener">Escríbenos por WhatsApp %s</a>' % (
            wa(msg) if msg else wa(), CIRC)
    return '''<section class="bloque"><div class="isla lino cierre" style="position:relative">
<div class="aura a1" style="opacity:.8"></div><div class="aura a2"></div>
<div class="flota f1" data-vel="-0.05"><div class="circulo"><img src="assets/fotos/cabina-espejo.webp" alt="" loading="lazy"></div></div>
<div class="flota f2" data-vel="0.05"><div class="arco"><img src="assets/fotos/manos.webp" alt="" loading="lazy"></div></div>
<div class="sobre"><p class="ceja rev">%s</p><h2 class="rev">%s</h2>
<p class="sub rev" style="margin:26px auto 0">Primero te escuchamos. Luego recomendamos.</p>
<div class="acciones rev">%s</div></div>
</div></section>''' % (ceja, titulo, botones)


def manifiesto(texto, ceja="Lo que nos mueve"):
    ws = " ".join('<span>%s</span>' % w for w in texto.split())
    return '''<section class="bloque" style="padding-top:0"><div class="isla lino manifiesto" style="padding:clamp(90px,12vw,170px) 0"><div class="caja">
<p class="ceja centro">%s</p><p class="manif">%s</p>
</div></div></section>''' % (ceja, ws)


def camino(en_isla=True):
    pasos = "".join('<div class="paso rev"><p class="num">%d</p><p class="ceja">%s</p><p>%s</p></div>' % (i, t, d)
                    for i, (t, d) in enumerate(CAMINO, 1))
    inner = '''<div class="caja"><div class="centro"><p class="ceja rev">Así es tu camino</p><h2 class="rev" style="margin-top:22px">Belleza que <em>se acompaña.</em></h2>
<p class="sub rev" style="margin-top:24px">La confianza nace de entender cada decisión. Por eso nada empieza con una aguja: empieza con una conversación.</p></div>
<div class="camino"><svg class="curva" aria-hidden="true"><path d=""/></svg><div class="pasos">%s</div></div></div>''' % pasos
    if en_isla:
        return '<section class="bloque" style="padding-top:0"><div class="isla" style="padding:clamp(80px,10vw,140px) 0">%s</div></section>' % inner
    return '<section class="bloque">%s</section>' % inner


CLINICA_LD = {
    "@context": "https://schema.org", "@type": "MedicalClinic", "@id": DOMINIO + "/#clinica", "name": MARCA,
    "alternateName": ["The Skin Haus Pereira", "Skin Haus Pereira"],
    # 29-nov-2026 (noche IA): la IA confundía la marca con "The Skin House" (cosmética coreana) y negocios de EE. UU.
    "disambiguatingDescription": "Clínica médica de medicina estética en la Torre Médica Oval de Pereira (Risaralda, Colombia), con una sola sede. Se escribe «Haus»: no es la marca coreana de cosméticos The Skin House ni otros negocios de nombre parecido.",
    "slogan": "Belleza que se acompaña, no que se impone.",
    "logo": DOMINIO + "/assets/favicon.svg",
    "description": "Clínica de medicina estética en Pereira: toxina botulínica (bótox), ácido hialurónico, bioestimuladores, skinboosters, peelings, microagujas y manejo de manchas. También medicina vascular.",
    "url": DOMINIO, "telephone": TELEFONO_VISIBLE, "image": DOMINIO + "/" + foto_jpg("recepcion"),
    "address": {"@type": "PostalAddress", "streetAddress": "Av. Juan B. Gutiérrez #18-60, Torre Médica Oval, consultorio 904", "addressLocality": "Pereira", "addressRegion": "Risaralda", "addressCountry": "CO"},   # 7-dic-2026: antes "Edificio Oval Médica"; igual que la web visible
    # 7-dic-2026: WhatsApp como punto de contacto para agendar (el mismo número de la web)
    "contactPoint": {"@type": "ContactPoint", "contactType": "reservations", "telephone": TELEFONO_VISIBLE,
                     "url": "https://wa.me/" + WHATSAPP, "areaServed": "CO", "availableLanguage": "es"},
    "geo": {"@type": "GeoCoordinates", "latitude": COORDENADAS[0], "longitude": COORDENADAS[1]},
    "hasMap": "https://www.google.com/maps?q=%s,%s" % COORDENADAS,
    "containedInPlace": {"@type": "Place", "name": "Torre Médica Oval (Oval Médica)", "address": {"@type": "PostalAddress", "streetAddress": "Av. Juan B. Gutiérrez #18-60, Pinares", "addressLocality": "Pereira", "addressRegion": "Risaralda", "addressCountry": "CO"}},
    # 7-dic-2026: la médica va resumida en cada página (antes solo el @id): así Google ve en todo el sitio quién atiende,
    # con su Instagram, y separa esta clínica de negocios de nombre parecido en Pereira. Datos completos en medica_ld().
    "employee": [{"@type": "Physician", "@id": DOMINIO + "/" + MEDICA_ESTETICA["slug"] + "#medica", "name": MEDICA_ESTETICA["nombre"],
                  "jobTitle": MEDICA_ESTETICA["titulo"], "url": DOMINIO + "/" + MEDICA_ESTETICA["slug"],
                  "sameAs": ["https://www.instagram.com/dra.valeriaenciso/"]}],
    "areaServed": [{"@type": "City", "name": c} for c in AREA],
    # 7-nov-2026: fuera "Dermatology" (aquí no hay dermatólogos). schema.org no tiene un valor para medicina estética;
    # el de la medicina vascular ("Cardiovascular") va en el bloque del Dr. Puerta. Las dos áreas van en texto.
    "knowsAbout": ["Medicina estética", "Medicina vascular"],
    "availableService": [{"@type": "MedicalProcedure", "name": t["nombre"], "url": DOMINIO + "/" + t["slug"]} for t in ESTETICA + BUSQUEDAS],
}


def medica_ld():
    return {"@context": "https://schema.org", "@type": "Physician", "@id": DOMINIO + "/" + MEDICA_ESTETICA["slug"] + "#medica",
            "name": MEDICA_ESTETICA["nombre"], "alternateName": "Valeria Enciso",
            "description": "Médica estética de The Skin Haus, en la Torre Médica Oval de Pereira.", "jobTitle": MEDICA_ESTETICA["titulo"],
            "address": CLINICA_LD["address"], "telephone": TELEFONO_VISIBLE, "areaServed": CLINICA_LD["areaServed"],
            "sameAs": ["https://www.instagram.com/dra.valeriaenciso/"],   # 29-nov-2026: su Instagram real. 12-dic-2026: sin enlace a otra marca (empresas distintas)
            "image": DOMINIO + "/" + MEDICA_ESTETICA["foto"] + ".jpg", "url": DOMINIO + "/" + MEDICA_ESTETICA["slug"],
            "knowsAbout": ["Medicina estética"] + [t["nombre"] for t in ESTETICA + BUSQUEDAS],   # sin medicalSpecialty: no es dermatóloga y schema.org no tiene "medicina estética"
            "worksFor": {"@id": DOMINIO + "/#clinica"}}


def vascular_ld(sin_otra_marca=False):
    """sin_otra_marca (15-dic-2026): sin perfiles externos (el de la otra clínica y el de Doctoralia mezclan empresas).
    Lo usan /medicina-vascular y /eco-doppler-venoso; /nosotros (congelada hasta el 20-dic) sigue como estaba."""
    if sin_otra_marca:
        return {"@context": "https://schema.org", "@type": "Physician", "name": MEDICO_VASCULAR["nombre"],
                "description": MEDICO_VASCULAR["titulo"], "medicalSpecialty": "Cardiovascular",
                "url": DOMINIO + "/medicina-vascular",
                "worksFor": {"@id": DOMINIO + "/#clinica"}}
    return {"@context": "https://schema.org", "@type": "Physician", "name": MEDICO_VASCULAR["nombre"],
            "description": MEDICO_VASCULAR["titulo"], "medicalSpecialty": "Cardiovascular",
            "url": MEDICO_VASCULAR["perfil"], "sameAs": [MEDICO_VASCULAR["perfil"], MEDICO_VASCULAR["doctoralia"]],
            "worksFor": {"@id": DOMINIO + "/#clinica"}}


def tu_medica():
    """Bloque 'Tu médica' (Dra. Valeria Enciso) para medicina estética."""
    return '''<section class="bloque"><div class="caja organico">
  <div class="gota rev"><img src="%s.webp" alt="%s, médica estética de The Skin Haus en Pereira" loading="lazy"></div>
  <div class="tarjeta rev"><p class="ceja">Tu médica</p><h2 style="margin-top:22px;font-size:clamp(34px,4vw,56px)">Dra. Valeria <em>Enciso.</em></h2>
  <p class="cargo">%s · The Skin Haus</p>
  <p class="sub" style="margin-top:22px">Te escucha, te valora y te acompaña en tus tratamientos de medicina estética, con el criterio de la casa: menos, mejor puesto, y resultados que respetan quién eres.</p>
  <div class="acciones" style="margin-top:30px"><a class="btn lleno" href="valoracion">Agenda tu valoración</a><a class="enlace" href="%s">Conoce a la Dra. Enciso %s</a></div></div>
</div></section>''' % (MEDICA_ESTETICA["foto"], MEDICA_ESTETICA["nombre"], MEDICA_ESTETICA["titulo"], MEDICA_ESTETICA["slug"], CIRC)


# 9-nov-2026 (ventas, ronda 2): tarjeta corta de quién atiende + garantías, para el inicio y las páginas de tratamiento.
# Las cuatro garantías son las de /tu-fecha (médica, producto con registro INVIMA, lugar de salud, control). Nada nuevo:
# el nombre y el cargo salen de datos.py y las frases, de lo que ya dicen /dra-valeria-enciso y /medicina-estetica.
# En las páginas de vascular quien atiende es el Dr. Puerta (así lo dice /medicina-vascular): ahí no va la Dra. Enciso
# ni la garantía del producto, y la de "control" cambia por el eco-doppler, que es lo que esa página ya afirma.
RETHUS_URL = "https://web.sispro.gov.co/THS/Cliente/ConsultasPublicas/ConsultaPublicaDeTHxIdentificacion.aspx"
INVIMA_URL = "https://www.invima.gov.co/consulta-registros-sanitarios"
CHULO = '<span class="m"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4L19 7"/></svg></span>'


def garantias(lista):
    return '<ul class="garantias">%s</ul>' % "".join(
        '<li>%s<div><strong>%s</strong><span>%s</span></div></li>' % (CHULO, a, b) for a, b in lista)


def tarjeta_medica(vascular=False, mixta=False):
    """mixta=True (cuperosis y rojeces): la ficha dice que ahí se unen las dos especialidades y no nombra a un solo
    médico, así que se presenta al equipo, sin atribuirle el procedimiento a ninguno ni prometer eco-doppler."""
    lugar = ("En un lugar de salud", "Torre Médica Oval, consultorio 904, Pereira.")
    rethus = 'Puedes verificar su registro en el <a class="subrayado" href="%s" target="_blank" rel="noopener">RETHUS</a>, la consulta pública del Ministerio de Salud.' % RETHUS_URL
    if mixta:
        return '''<section class="bloque" style="padding-top:0"><div class="isla medica-b sin-foto">
  <div><p class="ceja">Quién te atiende</p><h2>Nuestras dos <em>especialidades.</em></h2>
  <p class="sub">%s, %s, y %s, %s.</p>
  <p style="margin-top:22px"><a class="enlace" href="nosotros#equipo">Conoce al equipo médico %s</a></p></div>
  %s
</div></section>''' % (MEDICA_ESTETICA["nombre"], MEDICA_ESTETICA["titulo"].lower(), MEDICO_VASCULAR["nombre"],
                       MEDICO_VASCULAR["titulo"].lower().replace(" · ", ", "), CIRC, garantias([
            ("Te valora un médico", 'Puedes verificar el registro de cualquier médico en el <a class="subrayado" href="%s" target="_blank" rel="noopener">RETHUS</a>, la consulta pública del Ministerio de Salud.' % RETHUS_URL),
            lugar]))
    if vascular:
        m = MEDICO_VASCULAR
        return '''<section class="bloque" style="padding-top:0"><div class="isla medica-b sin-foto">
  <div><p class="ceja">Quién te atiende</p><h2>%s</h2>
  <p class="cargo">%s</p>
  <p class="sub">Atiende medicina vascular en The Skin Haus, en Pereira.</p>
  <p style="margin-top:22px"><a class="enlace" href="nosotros#equipo">Conoce al equipo médico %s</a></p></div>
  %s
</div></section>''' % (m["nombre"], m["titulo"], CIRC, garantias([
            ("Te valora un médico", rethus),
            ("Primero, el diagnóstico", "Empezamos con un eco-doppler, para tratar la causa y no solo lo que se ve."),
            lugar]))
    m = MEDICA_ESTETICA
    return '''<section class="bloque" style="padding-top:0"><div class="isla medica-b">
  <div class="arco"><img src="%s.webp" alt="%s, médica estética de The Skin Haus en Pereira" width="800" height="1000" loading="lazy"></div>
  <div><p class="ceja">Quién te atiende</p><h2>Dra. Valeria <em>Enciso.</em></h2>
  <p class="cargo">%s · The Skin Haus</p>
  <p class="sub">Te valora en persona y te acompaña en tus tratamientos de medicina estética. Primero te escucha; luego recomienda.</p>
  %s
  <p style="margin-top:30px"><a class="enlace" href="%s">Conoce a la Dra. Enciso %s</a></p></div>
</div></section>''' % (m["foto"], m["nombre"], m["titulo"], garantias([
        ("Te valora una médica", rethus),
        ("Producto con registro INVIMA", 'En la valoración te decimos cuál usamos y por qué, y lo puedes consultar en el <a class="subrayado" href="%s" target="_blank" rel="noopener">INVIMA</a>.' % INVIMA_URL),
        lugar,
        ("Con control", "Planes por etapas, dosis precisas y controles.")]), m["slug"], CIRC)


# 9-nov-2026 (ventas, ronda 2): "Dónde estamos" para el inicio y /valoracion. Sin mapa incrustado (pesa) y sin horario
# (pendiente en datos.py). "Cómo llegar" abre Google Maps buscando la dirección de datos.py.


def donde_estamos(msg, origen="donde"):
    edificio, calle, ciudad = DIRECCION.split(" · ")
    nombre, consultorio = edificio.split(", ")
    return '''<section class="bloque banda donde" style="padding-top:0" id="donde-estamos"><div class="isla"><div class="centro">
  <p class="ceja">Dónde estamos</p>
  <h2>%s, <em>%s.</em></h2>
  <p class="sub">%s · %s</p>
  <div class="acciones"><a class="btn lleno" href="%s" target="_blank" rel="noopener" data-ev="clic_como_llegar" data-destino="google-maps">Cómo llegar</a>
  <a class="enlace" href="%s" target="_blank" rel="noopener" data-origen="%s">WhatsApp %s %s</a></div>
</div></div></section>''' % (nombre, consultorio, calle, ciudad, MAPS_URL, wa(msg), origen, TELEFONO_VISIBLE, CIRC)


def en_corto(clave, primero=True):
    """29-nov-2026: bloque visible "En corto" (respuesta directa para la IA) + fecha de actualización. Vacío si la página no tiene."""
    if clave not in EN_CORTO:
        return ""
    fecha = EN_CORTO_FECHA_DE.get(clave, EN_CORTO_FECHA)   # 25-dic-2026 (T45): fecha propia si el bloque se revisó después
    a, m, d = fecha.split("-")
    meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    return '''<section class="bloque" style="padding-top:clamp(40px,5vw,70px)%s"><div class="caja" style="max-width:900px">
  <p class="ceja rev centro">En corto</p>
  <p class="sub rev centro" style="margin:22px auto 0">%s</p>
  <p class="aviso rev centro">Actualizado el <time datetime="%s">%d de %s de %s</time></p>
</div></section>''' % ("" if primero else ";padding-bottom:0", EN_CORTO[clave], fecha, int(d), meses[int(m) - 1], a)


def web_ld(clave, nombre, tipo="WebPage", sobre=None):
    """WebPage con dateModified para las páginas con bloque "En corto" (29-nov-2026)."""
    url = DOMINIO + "/" + ("" if clave == "index" else clave)
    return {"@context": "https://schema.org", "@type": tipo, "@id": url + "#pagina", "url": url, "name": nombre, "inLanguage": "es-CO",
            "dateModified": EN_CORTO_FECHA_DE.get(clave, EN_CORTO_FECHA), "isPartOf": {"@id": DOMINIO + "/#web"}, "about": sobre or {"@id": DOMINIO + "/#clinica"},
            "abstract": re.sub("<[^>]+>", "", EN_CORTO[clave])}


def migas_ld(pasos):
    """pasos = [(nombre, ruta), ...] desde el inicio."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": DOMINIO + "/" + r} for i, (n, r) in enumerate(pasos, 1)]}


def faq_ld(pares):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in pares]}


def secciones(lista, ceja="En detalle", medio=""):
    """Bloque de lectura larga (h2 + párrafos) para las páginas de tratamiento.
    medio: html que va a mitad de la lectura (la banda de cita); sin lectura, va solo."""
    if not lista:
        return medio
    def tramo(parte, con_ceja):
        cuerpo = "".join('<h2 class="rev">%s</h2><div class="rev">%s</div>' % (h, html) for h, html in parte)
        return '''<section class="bloque" style="padding-top:0"><div class="caja"><div class="lectura%s">
  %s%s
</div></div></section>''' % ("" if con_ceja else " sigue", '<p class="ceja rev">%s</p>' % ceja if con_ceja else "", cuerpo)
    if not medio:
        return tramo(lista, True)
    if len(lista) < 2:
        return tramo(lista, True) + "\n" + medio
    mitad = (len(lista) + 1) // 2
    return tramo(lista[:mitad], True) + "\n" + medio + "\n" + tramo(lista[mitad:], False)


def enlace_calculadora(texto="¿Ya te lo aplicaste? Calcula cuándo te toca repetir", estilo="margin-top:26px"):
    """9-nov-2026 (ventas, ronda 2): enlace a /cuando-repetir, con evento propio para saber desde dónde se abre."""
    return '<p class="rev centro" style="%s"><a class="enlace" href="%s" data-ev="clic_calculadora" data-destino="%s">%s %s</a></p>' % (
        estilo, calculadora.SLUG, calculadora.SLUG, texto, CIRC)


CON_CALCULADORA = ("toxina-botulinica", "acido-hialuronico", "relleno-de-labios")


def banda_cita(msg, precio=False):
    """9-nov-2026: botón intermedio de las páginas de tratamiento (antes no había ninguno entre la primera pantalla y el cierre).
    precio (7-dic-2026): suma la línea del valor de la valoración en las páginas de CON_PRECIO."""
    return '''<section class="bloque banda" style="padding-top:0"><div class="isla lino"><div class="centro">
  <p class="ceja rev">Valoración médica</p>
  <p class="frase-marca rev">¿Quieres saber qué aplica a tu caso?</p>
  <p class="sub rev">Primero te escuchamos. Luego recomendamos.</p>
  <div class="acciones rev">%s%s</div>%s
</div></div></section>''' % (boton_wa(msg, "banda"), por_formulario("banda"), aviso_precio() if precio else "")


def aviso_precio(estilo=""):
    """7-dic-2026: una línea pequeña con el valor de la valoración (mismo estilo de nota que ya usa la web)."""
    return '\n  <p class="aviso rev"%s>%s</p>' % (' style="%s"' % estilo if estilo else "", VALORACION_PRECIO)


def servicio_valoracion_ld():
    """7-dic-2026: la valoración como servicio con su valor, solo en las páginas donde ese valor se ve."""
    return {"@context": "https://schema.org", "@type": "Service", "@id": DOMINIO + "/valoracion#servicio",
            "name": "Valoración de medicina estética con la Dra. Valeria Enciso", "serviceType": "Valoración médica estética",
            "provider": {"@id": DOMINIO + "/#clinica"}, "areaServed": {"@type": "City", "name": "Pereira"},
            "url": DOMINIO + "/valoracion",
            "offers": {"@type": "Offer", "price": "150000", "priceCurrency": "COP",
                       "description": "Se abona a tu tratamiento.", "url": DOMINIO + "/valoracion"}}

FRASES = ["Belleza que se acompaña", "Tu piel también tiene planes", "Primero te escuchamos", "Resultados sutiles y armónicos", "El cuidado continúa después de tu cita"]


# ---------------------------------------------------------------- inicio
# 4-nov-2026 (plan del Comercializador, "Hoy 2"): la primera pantalla dice qué, dónde y quién. Sin clase "rev" en
# lo nuevo, para que la portada se vea completa al instante.
MSG_INICIO = "Hola, vengo de la página de inicio y quiero agendar mi valoración en The Skin Haus."
ACCESOS_INICIO = [("toxina-botulinica", "Bótox"), ("relleno-de-labios", "Labios"), ("tratamiento-de-ojeras", "Ojeras"), ("skinboosters", "Piel con luz")]
FRANJA_HASTA = datetime.date(2026, 12, 24)      # la franja de diciembre se esconde sola desde el 25-dic (también con JS)
CALENDARIO_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="4.5"/>'
                  '<path d="M8 3.2v3.6M16 3.2v3.6M3.5 10.2h17"/><circle cx="12" cy="15.2" r="1.3"/></svg>')


def franja_diciembre():
    if datetime.date.today() > FRANJA_HASTA:
        return ""
    return ('<a class="franja" href="tu-fecha" data-ev="clic_franja" data-destino="tu-fecha"><span class="franja-ico">%s</span>'
            '<span class="franja-txt"><span>¿Tienes una fecha en diciembre?</span><strong>Encuentra el momento ideal para tu tratamiento</strong></span>%s</a>'
            '<script>(function(){var f=document.currentScript.previousElementSibling;'
            'if(Date.now()>=Date.parse("%sT00:00:00-05:00"))f.parentNode.removeChild(f);})();</script>') % (
        CALENDARIO_SVG, CIRC, (FRANJA_HASTA + datetime.timedelta(days=1)).isoformat())


def inicio():
    acciones = ('<div class="acciones rev"><a class="btn lleno" href="valoracion">Agenda tu valoración</a>'
                '<p class="confianza"><span>%s, médica estética </span><span><i>·</i> Torre Médica Oval, consultorio 904 </span><span><i>·</i> Única sede</span></p>'
                '<a class="enlace" href="#especialidades">Conoce los tratamientos %s</a></div>') % (MEDICA_ESTETICA["nombre"], CIRC)
    acciones += '<nav class="accesos" aria-label="Tratamientos más buscados">%s</nav>' % "".join(
        '<a href="%s" data-ev="clic_acceso" data-destino="%s">%s<span>%s</span></a>' % (slug, slug, icono(slug), nombre)
        for slug, nombre in ACCESOS_INICIO)
    acciones += franja_diciembre()

    cuerpo = hero("Medicina estética y vascular en %s" % CIUDAD, "Tu piel también <em>tiene planes.</em>",
                  "Bótox, labios, ojeras y piel, con valoración médica de la %s. Te decimos qué sí, qué no y cuánto, antes de empezar." % MEDICA_ESTETICA["nombre"],
                  "retrato", "manos", acciones, alt="Mujer con piel natural y luz suave", h1_ceja=True) + en_corto("index", primero=False) + '''

<section class="bloque" id="especialidades"><div class="caja">
  <div class="centro"><p class="ceja rev">Dos especialidades, una mirada</p><h2 class="rev" style="margin-top:22px">Piel y circulación, <em>cuidadas juntas.</em></h2>
  <p class="sub rev" style="margin-top:24px">Lo que se ve en la piel muchas veces empieza más adentro. Por eso reunimos medicina estética y medicina vascular en un mismo lugar, con el mismo criterio.</p></div>
  <div class="dupla">
    <a class="rev" href="medicina-estetica"><div class="arco"><img src="%s" alt="Médica evaluando la piel del rostro de una paciente" loading="lazy"></div>
      <div class="pie-arco"><div><h3>Medicina estética</h3><p>Toxina, ácido hialurónico, bioestimuladores, calidad de piel y manchas.</p></div>%s</div></a>
    <a class="rev" href="medicina-vascular" data-vel="-0.06"><div class="arco"><img src="%s" alt="Eco-doppler venoso en consulta" loading="lazy"></div>
      <div class="pie-arco"><div><h3>Medicina vascular</h3><p>Arañitas, várices, eco-doppler y rojeces del rostro.</p></div>%s</div></a>
  </div>
</div></section>

<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Tratamientos</p><h2 class="rev" style="margin-top:22px">Lo que podemos <em>cuidar juntos.</em></h2></div>
  <div class="pestanas rev" role="tablist">
    <button role="tab" aria-selected="true" data-pan="p-est">Medicina estética</button><button role="tab" aria-selected="false" data-pan="p-vas">Medicina vascular</button>
  </div>
  <div class="panel" id="p-est">%s%s</div>
  <div class="panel" id="p-vas" hidden>%s</div>
  <p class="nota-lista centro">Todo empieza con una valoración médica.</p>
  %s
</div></section>

<section class="bloque"><div class="caja organico">
  <div class="gota rev"><img src="%s" alt="Conversación entre médica y paciente" loading="lazy"></div>
  <div class="tarjeta rev">
    <p class="ceja">Nuestra forma de trabajar</p>
    <h2 style="margin-top:22px;font-size:clamp(34px,4vw,56px)">Medicina estética con <em>criterio propio.</em></h2>
    <div class="pares">
      <div><p class="ceja">Para</p><p>Personas que buscan verse y sentirse mejor sin perder naturalidad.</p></div>
      <div><p class="ceja">Ofrecemos</p><p>Una experiencia médica personalizada, serena y transparente.</p></div>
      <div><p class="ceja">Porque</p><p>La confianza nace de entender cada decisión y sentirse acompañada.</p></div>
    </div>
  </div>
</div></section>

%s

%s

%s

%s

%s

%s''' % (foto("facial"), CIRC, foto("vascular"), CIRC, tarjetas(ESTETICA), busquedas_enlaces(), tarjetas(VASCULAR),
         enlace_calculadora("¿Ya te aplicaste bótox o relleno? Calcula cuándo te toca repetir", "margin-top:22px"), foto("consulta"),
         tarjeta_medica(), camino(en_isla=False), blog.del_blog(), manifiesto("Cuidamos la piel con ciencia, sensibilidad y una mirada profundamente personal. Belleza que se acompaña, no que se impone."),
         donde_estamos(MSG_INICIO), cierre(msg=MSG_INICIO))
    # 29-nov-2026: título con la búsqueda adelante (pendiente del plan orgánico del 13-nov, libre desde el 24-nov)
    pagina("index", "Medicina estética en Pereira · The Skin Haus, Oval Médica",
           "Clínica de medicina estética en Pereira: bótox, ácido hialurónico, bioestimuladores, manchas y calidad de piel, con criterio médico. También medicina vascular.",
           cuerpo, jsonld=[CLINICA_LD, {"@context": "https://schema.org", "@type": "WebSite", "@id": DOMINIO + "/#web", "name": MARCA, "url": DOMINIO + "/",
                                         "inLanguage": "es-CO", "publisher": {"@id": DOMINIO + "/#clinica"}},
                           web_ld("index", "Medicina estética en Pereira · The Skin Haus")],
           wa_msg=MSG_INICIO, pie_msg=MSG_INICIO)


def busquedas_enlaces():
    # 27-oct-2026: "Lo más buscado en Pereira" con las palabras que escribe la gente (bótox, ácido hialurónico)
    locales = [("toxina-botulinica", "Bótox en Pereira"), ("acido-hialuronico", "Ácido hialurónico")]
    return '<p class="busquedas rev"><span>Lo más buscado en Pereira:</span> %s</p>' % " · ".join(
        '<a href="%s">%s</a>' % par for par in locales + [(b["slug"], b["nombre"]) for b in BUSQUEDAS])


# ---------------------------------------------------------------- páginas de especialidad
def tarjetas(lista, etiqueta=""):
    return '<div class="rejilla-trat">%s</div>' % "".join(tarjeta_trat(t) for t in lista)


def especialidad(archivo, ceja, titulo, sub, img, img2, lista, etiqueta, intro_h, intro_p, titulo_seo, desc_seo, extra="", ld_extra=()):
    msg = msg_pag("medicina estética" if etiqueta == "Estética" else "medicina vascular")
    cuerpo = hero(ceja, titulo, sub, img, img2, '<div class="acciones rev"><a class="btn lleno" href="valoracion">Agenda tu valoración</a></div>', corto=True, h1_ceja=True) + en_corto(archivo, primero=False) + '''
<section class="bloque" style="padding-top:clamp(40px,5vw,70px)"><div class="isla" style="padding:clamp(80px,10vw,140px) 0"><div class="caja">
  <div class="centro"><p class="ceja rev">Tratamientos</p><h2 class="rev" style="margin-top:22px">%s</h2><p class="sub rev" style="margin-top:24px">%s</p></div>
  %s
</div></div></section>
%s
%s
%s''' % (intro_h, intro_p, tarjetas(lista, etiqueta), extra, camino(), cierre(msg=msg))
    pagina(archivo, titulo_seo, desc_seo, cuerpo, activo=archivo, wa_msg=msg, jsonld=[CLINICA_LD, migas_ld([("Inicio", ""), (etiqueta == "Estética" and "Medicina estética" or "Medicina vascular", archivo)])] + list(ld_extra)
           + ([web_ld(archivo, ceja, "MedicalWebPage")] if archivo in EN_CORTO else []), imagen=img)


def paginas_especialidad():
    especialidad("medicina-estetica", "Medicina estética en Pereira", "Resultados que <em>respetan tu identidad.</em>",
                 "Tratamientos médicos para la calidad, la firmeza y la armonía de tu piel. Sutiles, dosificados y pensados para ti.",
                 "facial", "manos", ESTETICA, "Estética",
                 "Lo que podemos <em>cuidar juntos.</em>", "Cada tratamiento empieza con una valoración: miramos tu piel en reposo y en movimiento, tus hábitos y lo que quieres lograr.",
                 "Tratamientos de medicina estética en Pereira · The Skin Haus",
                 "Medicina estética en Pereira: bótox, ácido hialurónico, relleno de labios, bioestimuladores, skinboosters, peelings, microagujas y manchas, con criterio médico.",
                 ld_extra=[faq_ld(PREGUNTAS_ESTETICA), medica_ld()],
                 extra='''<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">También tratamos</p><h2 class="rev" style="margin-top:22px">Lo que más se busca <em>en Pereira.</em></h2></div>
  %s
</div></section>
%s
<section class="bloque"><div class="caja organico inv"><div class="gota rev"><img src="%s" alt="Cabina de tratamiento" loading="lazy"></div>
<div class="tarjeta rev"><p class="ceja">Nuestro criterio</p><h2 style="margin-top:22px;font-size:clamp(34px,4vw,56px)">Menos, <em>mejor puesto.</em></h2>
<p class="sub" style="margin-top:24px">No trabajamos con paquetes genéricos ni con la promesa de un antes y un después. Trabajamos con planes por etapas, dosis precisas y controles, para que el cambio se sienta tuyo.</p></div></div></section>
<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Preguntas frecuentes</p><h2 class="rev" style="margin-top:22px">Antes de <em>tu primera cita.</em></h2></div>
  %s
  <p class="centro rev" style="margin-top:28px"><a class="enlace" href="preguntas-frecuentes">Más preguntas frecuentes %s</a></p>
</div></section>
%s''' % (tarjetas(BUSQUEDAS), tu_medica(), foto("cabina"), faq(PREGUNTAS_ESTETICA), CIRC, blog.del_blog("Del blog", "Para leer <em>antes de decidir.</em>")))
    senales = ["Pesadez o cansancio al final del día", "Hinchazón en tobillos", "Calambres nocturnos o ardor",
               "Venas abultadas o arañitas que aumentan", "Cambios de color en la piel", "Antecedentes familiares de várices"]
    especialidad("medicina-vascular", "Medicina vascular · Pereira", "Piernas ligeras, <em>decisiones claras.</em>",
                 "Diagnóstico y tratamiento de arañitas, várices y rojeces con técnicas mínimamente invasivas y ambulatorias.",
                 "vascular", "piel", VASCULAR, "Vascular",
                 "Lo que la piel muestra, <em>la circulación lo explica.</em>", "Muchas arañitas y várices son la señal visible de una insuficiencia venosa. Por eso empezamos con un <a class=\"subrayado\" href=\"eco-doppler-venoso\">eco-doppler venoso</a>: para tratar la causa y no solo lo que se ve. Si ya sabes que son arañitas o várices pequeñas, mira cómo es la <a class=\"subrayado\" href=\"varices\">escleroterapia en Pereira</a>.",
                 "Medicina vascular en Pereira · Arañitas y várices · The Skin Haus",
                 "Tratamiento de arañitas vasculares, várices, eco-doppler venoso y cuperosis en Pereira. Técnicas mínimamente invasivas y valoración médica.",
                 extra='''<section class="bloque"><div class="caja centro"><p class="ceja rev">Señales para consultar</p><h2 class="rev" style="margin-top:22px">Tus piernas <em>te avisan.</em></h2>
<div class="chips grandes rev" style="justify-content:center;margin-top:50px">%s</div></div></section>
<section class="bloque" style="padding-top:0"><div class="isla" style="padding:clamp(70px,9vw,120px) 0"><div class="caja centro">
  <p class="ceja rev">Tu especialista</p><h2 class="rev" style="margin-top:22px">%s</h2>
  <p class="sub rev" style="margin-top:20px">%s. Atiende medicina vascular en The Skin Haus, en Pereira.</p>
  <p class="rev" style="margin-top:30px"><a class="enlace" href="eco-doppler-venoso">Cómo es el eco-doppler venoso %s</a></p>
  <p class="rev" style="margin-top:14px"><a class="enlace" href="nosotros#equipo">Conoce al equipo médico %s</a></p>
</div></div></section>''' % ("".join('<span class="chip">%s</span>' % s for s in senales), MEDICO_VASCULAR["nombre"], MEDICO_VASCULAR["titulo"], CIRC, CIRC),
                 ld_extra=[vascular_ld(sin_otra_marca=True)])


# ---------------------------------------------------------------- tratamiento
NOMBRE_DE = {t["slug"]: t["nombre"] for t in TODOS + BUSQUEDAS}


def tratamiento(t, hermanos, esp_slug, esp_nombre, etiqueta, padre=None):
    """Página de un tratamiento. padre = slug del tratamiento del que depende (páginas de BUSQUEDAS)."""
    seo = SEO.get(t["slug"], t)          # BUSQUEDAS traen su SEO en el mismo dict
    if padre:
        p = next(x for x in ESTETICA if x["slug"] == padre)
        rel = [p] + [h for h in BUSQUEDAS if h["slug"] != t["slug"] and h.get("padre") == padre][:1]
        rel += [h for h in ESTETICA if h["slug"] not in (padre, t["slug"])][:3 - len(rel)]
        ceja = '<a href="%s">%s</a>' % (padre, p["nombre"])      # 7-nov-2026: "Pereira" ya va en el H1
        migas = [("Inicio", ""), (esp_nombre, esp_slug), (p["nombre"], padre), (t["nombre"], t["slug"])]
    else:
        # 27-oct-2026: primero las páginas que dependen de esta (bótox → hiperhidrosis; ácido hialurónico → labios, ojeras…)
        hijos = [b for b in BUSQUEDAS if b.get("padre") == t["slug"]]
        rel = (hijos + [h for h in hermanos if h["slug"] != t["slug"]])[:3]
        ceja = '<a href="%s">%s</a>' % (esp_slug, esp_nombre)
        migas = [("Inicio", ""), (esp_nombre, esp_slug), (t["nombre"], t["slug"])]
    dur, ses, rec = t["como"]
    principal = foto_trat(t)
    if principal != t["foto"]:
        circ_foto = t["foto"]           # con foto propia, el círculo muestra la foto genérica de antes
    else:
        circ_foto = {"facial": "piel", "retrato": "manos", "piel": "facial-detalle", "vascular": "vascular-detalle", "manos": "piel"}.get(t["foto"], "manos")
    # 9-nov-2026: el botón principal abre WhatsApp con el nombre del tratamiento; el formulario queda de enlace discreto
    msg_cita = msg_pag(t["nombre"].lower())
    acciones = '<div class="acciones rev">%s%s</div>' % (boton_wa(msg_cita, "hero", t.get("boton_hero", "Agenda por WhatsApp")), por_formulario("hero"))
    if t.get("aviso_hero"):            # 15-dic-2026 (T37): línea corta bajo el botón (eco-doppler: ayuno, duración y valor)
        acciones += '\n  <p class="aviso rev">%s</p>' % t["aviso_hero"]
    # 7-dic-2026: las páginas congeladas no cambian. 25-dic-2026 (T45): la congelación terminó el 20-dic; una página con bloque
    # que se rehízo después (fecha propia) ya puede mostrar el valor de la valoración.
    con_precio = t["slug"] in CON_PRECIO and (t["slug"] not in EN_CORTO or t.get("fecha", "") >= "2026-12-20")
    if con_precio:
        if t["slug"] in PRECIOS_TRAT:      # 7-dic-2026: precio del tratamiento (los mismos de noon) + enlace a /precios
            acciones += '\n  <p class="aviso rev">%s. <a class="subrayado" href="precios">Ver todos los precios</a></p>' % " · ".join(
                "%s: %s" % (n, p) for n, p in PRECIOS_TRAT[t["slug"]])
        acciones += aviso_precio()
    preguntas = list(t["faq"]) + list(seo.get("faq", []) if seo is not t else []) + FAQ_NUEVAS.get(t["slug"], [])
    alt = "%s en Pereira: %s" % (t["nombre"], t["linea"][0].lower() + t["linea"][1:].rstrip("."))
    cuerpo = hero(ceja, seo.get("h1", t["nombre"]), t.get("sub_hero", t["linea"]), principal, circ_foto, acciones, corto=True, alt=alt) + en_corto(t["slug"], primero=False) + '''
<section class="bloque" style="padding-top:clamp(40px,5vw,70px)"><div class="caja" style="max-width:1040px">
  <p class="ceja rev centro">Qué es</p>
  <p class="rev centro" style="font-family:var(--serif-texto);font-size:clamp(22px,2.4vw,32px);line-height:1.45;margin-top:26px">%s</p>
  <div class="burbujas rev"><div class="burbuja"><p class="ceja">Duración</p><p>%s</p></div><div class="burbuja"><p class="ceja">Sesiones</p><p>%s</p></div><div class="burbuja"><p class="ceja">Recuperación</p><p>%s</p></div></div>
  <p class="aviso rev centro">Los tiempos son orientativos. En tu valoración te decimos qué aplica a tu caso.</p>%s
</div></section>
<section class="bloque" style="padding-top:0"><div class="caja centro">
  <p class="ceja rev">Para quién</p><h2 class="rev" style="margin-top:22px">¿Es <em>para ti?</em></h2>
  <div class="chips grandes rev" style="justify-content:center;margin-top:44px">%s</div>
  <p class="frase-marca rev" style="margin-top:44px">Evaluamos antes de recomendar.</p>%s
</div></section>
%s
%s
<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Preguntas frecuentes</p><h2 class="rev" style="margin-top:22px">%s</h2></div>
  %s
  <p class="centro rev" style="margin-top:28px"><a class="enlace" href="preguntas-frecuentes">Más preguntas frecuentes %s</a></p>
</div></section>
%s
<section class="bloque" style="padding-top:0"><div class="isla" style="padding:clamp(70px,9vw,120px) 0"><div class="caja">
  <div class="centro"><p class="ceja rev">También te puede interesar</p></div>%s
</div></div></section>
%s''' % (t["intro"], dur, ses, rec, "\n  " + enlace_calculadora() if t["slug"] in CON_CALCULADORA else "",
         "".join('<span class="chip">%s</span>' % x for x in t["para"]),
         ('\n  <p class="rev" style="margin-top:18px">Te valora la <a class="subrayado" href="%s">%s</a>, médica estética de The Skin Haus.</p>' % (
             MEDICA_ESTETICA["slug"], MEDICA_ESTETICA["nombre"]) if esp_slug == "medicina-estetica" else ""),
         secciones(seo.get("secciones", []), medio=banda_cita(msg_cita, con_precio)) + (
             '\n<section class="bloque" style="padding-top:0"><div class="caja"><div class="lectura sigue"><p class="aviso rev">%s</p></div></div></section>' % t["autor"]
             if t.get("autor") else ""), tarjeta_medica(vascular=esp_slug == "medicina-vascular", mixta=t["slug"] == "cuperosis-y-rojeces"),
         FAQ_H2.get(t["slug"], "Lo que suelen <em>preguntarnos.</em>"), faq(preguntas), CIRC, blog.lecturas(t["slug"]), tarjetas(rel, etiqueta),
         cierre("Conversemos sobre lo que <em>quieres cuidar.</em>", msg=msg_cita, wa_primero=True))   # 9-nov-2026: igual que arriba, WhatsApp primero
    url = DOMINIO + "/" + t["slug"]
    ld = [CLINICA_LD,
          {"@context": "https://schema.org", "@type": "MedicalProcedure", "name": t["nombre"], "url": url,
           "description": t["intro"], "howPerformed": t["intro"], "provider": {"@id": DOMINIO + "/#clinica"},
           "image": DOMINIO + "/" + foto_jpg(principal)},
          faq_ld(preguntas), migas_ld(migas)]
    if con_precio:
        ld.append(servicio_valoracion_ld())
    if t.get("autor"):                 # 15-dic-2026 (T37): página médica firmada por el equipo (vascular o, desde el 23-dic, limpieza facial)
        ld.append({"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + "#pagina", "url": url,
                   "name": re.sub("<[^>]+>", "", seo.get("h1", t["nombre"])), "inLanguage": "es-CO", "dateModified": t.get("fecha", "2026-12-15"),
                   "audience": {"@type": "Patient"}, "isPartOf": {"@id": DOMINIO + "/#web"},
                   "author": {"@id": DOMINIO + "/#clinica"},
                   # 22-dic-2026 (T38): /varices declara su tema propio (escleroterapia); el eco-doppler sigue como examen
                   "about": t.get("about_ld") or {"@type": "MedicalTest", "name": t["nombre"], "usedToDiagnose": [{"@type": "MedicalCondition", "name": n} for n in ("Várices", "Insuficiencia venosa")]},
                   # 23-dic-2026 (T39): las páginas de estética con firma mencionan a su médica, no al médico vascular
                   "mentions": ({k: v for k, v in vascular_ld(sin_otra_marca=True).items() if k != "@context"} if esp_slug == "medicina-vascular"
                                else {"@id": DOMINIO + "/" + MEDICA_ESTETICA["slug"] + "#medica"})})
        if t["slug"] in EN_CORTO:      # 25-dic-2026 (T45): un solo MedicalWebPage por página (mismo @id); lleva el resumen del bloque
            ld[-1]["abstract"] = re.sub("<[^>]+>", "", EN_CORTO[t["slug"]])
    if t["slug"] in EN_CORTO and not t.get("autor"):
        ld.append(web_ld(t["slug"], re.sub("<[^>]+>", "", seo.get("h1", t["nombre"])), "MedicalWebPage", {"@type": "MedicalProcedure", "name": t["nombre"], "url": url}))
    titulo = seo.get("titulo", "%s en Pereira · The Skin Haus" % t["nombre"])
    desc = seo.get("desc", "%s %s" % (t["linea"], t["intro"][:110].rsplit(" ", 1)[0] + "…"))
    pagina(t["slug"], titulo, desc, cuerpo, activo=esp_slug, jsonld=ld, imagen=principal, wa_msg=msg_cita, interes=t["slug"])


# ---------------------------------------------------------------- nosotros
def nosotros():
    ideas = [("Propósito", "Ayudar a cada persona a sentirse bien en su propia piel, con decisiones informadas."),
             ("Promesa", "Acompañamiento médico claro y resultados que respetan la identidad."),
             ("Diferencial", "Sofisticación sin distancia: precisión clínica con una experiencia cálida."),
             ("Idea rectora", "Belleza que se acompaña, no que se impone.")]
    ideas_html = "".join('<div class="paso rev"><p class="num">%d</p><p class="ceja">%s</p><p>%s</p></div>' % (i, a, b) for i, (a, b) in enumerate(ideas, 1))
    valoras = ["Naturalidad", "Criterio profesional", "Privacidad", "Calidez visible", "Información clara", "Escucha real", "Seguridad", "Seguimiento"]
    evitamos = ["Excesos", "Promesas mágicas", "Presión comercial", "Resultados genéricos"]
    cuerpo = hero("Qué es The Skin Haus", "Piel real. <em>Cuidado real.</em>",
                  "Una clínica de medicina estética y vascular en Pereira que combina criterio médico, acompañamiento cercano y resultados armónicos.",
                  "recepcion", "manos", corto=True, alt="Recepción de The Skin Haus") + en_corto("nosotros", primero=False) + '''
<section class="bloque" style="padding-top:clamp(40px,5vw,70px)"><div class="isla" style="padding:clamp(80px,10vw,140px) 0"><div class="caja">
  <div class="centro"><p class="ceja rev">La marca en cuatro ideas</p><h2 class="rev" style="margin-top:22px">Lo que <em>nos mueve.</em></h2>
  <p class="frase-marca rev" style="margin-top:24px">Cuidamos la piel con ciencia, sensibilidad y una mirada profundamente personal.</p></div>
  <div class="camino"><svg class="curva" aria-hidden="true"><path d=""/></svg><div class="pasos">%s</div></div>
</div></div></section>
<section class="bloque"><div class="caja centro">
  <p class="ceja rev">A quién le hablamos</p><h2 class="rev" style="margin-top:22px">No a una edad: <em>a una actitud.</em></h2>
  <p class="frase-marca rev" style="margin-top:24px">Hablar con la persona, nunca con su inseguridad.</p>
  <div class="chips grandes rev" style="justify-content:center;margin-top:50px">%s</div>
  <p class="ceja rev" style="margin-top:60px">Lo que evitamos</p>
  <div class="chips rev" style="justify-content:center;margin-top:20px">%s</div>
</div></section>
<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Quién te atiende</p><h2 class="rev" style="margin-top:22px">Médicos que <em>te explican.</em></h2></div>
  <div class="equipo" id="equipo">
    <article class="medico rev" id="valeria-enciso"><div class="arco"><img src="%s.webp" alt="%s, médica estética de The Skin Haus" loading="lazy"></div>
      <p class="ceja">Medicina estética</p><h3>%s</h3><p>%s. Valora y acompaña tus tratamientos de medicina estética: bótox, ácido hialurónico, bioestimuladores y calidad de piel.</p>
      <a class="enlace" href="dra-valeria-enciso">Conoce a la Dra. Enciso %s</a></article>
    <article class="medico rev"><div class="arco ini"><span>JP</span></div>
      <p class="ceja">Medicina vascular</p><h3>%s</h3><p>%s. Atiende arañitas, várices e insuficiencia venosa en Pereira y también en <a class="subrayado" href="%s" target="_blank" rel="noopener">Seravena, Medellín</a>.</p>
      <a class="enlace" href="medicina-vascular">Ver tratamientos %s</a></article>
  </div>
</div></section>
<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">El espacio</p><h2 class="rev" style="margin-top:22px">Un lugar para <em>bajar el ritmo.</em></h2></div>
  <div class="galeria"><div class="arco rev"><img src="%s" alt="Recepción" loading="lazy"></div>
  <div class="der"><div class="circulo rev"><img src="%s" alt="Detalle de cuidado de la piel" loading="lazy"></div><div class="gota rev"><img src="%s" alt="Cabina de tratamiento" loading="lazy"></div></div></div>
</div></section>
%s
%s''' % (ideas_html, "".join('<span class="chip">%s</span>' % v for v in valoras),
         "".join('<span class="chip" style="text-decoration:line-through">%s</span>' % v for v in evitamos),
         MEDICA_ESTETICA["foto"], MEDICA_ESTETICA["nombre"], MEDICA_ESTETICA["nombre"], MEDICA_ESTETICA["titulo"], CIRC,
         MEDICO_VASCULAR["nombre"], MEDICO_VASCULAR["titulo"], MEDICO_VASCULAR["perfil"], CIRC,
         foto("recepcion"), foto("manos"), foto("cabina"), secciones(NOSOTROS_TEXTO, "Más sobre nosotros"), cierre(msg=msg_pag("Nosotros")))
    pagina("nosotros", "Nosotros · The Skin Haus Pereira", "The Skin Haus: medicina estética y vascular en Pereira con criterio médico, acompañamiento cercano y resultados armónicos.",
           cuerpo, activo="nosotros", jsonld=[CLINICA_LD, medica_ld(), vascular_ld(), web_ld("nosotros", "Qué es The Skin Haus", "AboutPage")], imagen="recepcion", wa_msg=msg_pag("Nosotros"))


# ---------------------------------------------------------------- valoración
def valoracion():
    opciones = "".join('<option data-slug="%s">%s</option>' % (t["slug"], t["nombre"]) for t in ESTETICA + BUSQUEDAS + VASCULAR)
    # 9-nov-2026: nombres de las páginas desde las que se llega (?desde=...), para decirlo en el mensaje de WhatsApp.
    # Solo se aceptan las de esta lista: lo que venga en la dirección nunca se copia tal cual al mensaje.
    origenes = {"inicio": "Inicio", "medicina-estetica": "Medicina estética", "medicina-vascular": "Medicina vascular", "nosotros": "Nosotros",
                "preguntas-frecuentes": "Preguntas frecuentes", "blog/": "Blog", MEDICA_ESTETICA["slug"]: MEDICA_ESTETICA["nombre"],
                calculadora.SLUG: "Calculadora ¿cuándo me toca repetir?"}
    origenes.update((t["slug"], t["nombre"]) for t in ESTETICA + BUSQUEDAS + VASCULAR)
    origenes.update(("blog/" + a["slug"], "Blog · " + a["title"]) for a in blog.cargar())
    msg = "Hola, vengo de la página de valoración de la web y quiero agendar mi cita."
    cuerpo = '''
<section class="bloque" style="padding-top:clamp(150px,16vw,210px);overflow:hidden"><div class="aura a1"></div><div class="caja contacto sobre">
  <div>
    <p class="ceja rev">Agenda tu valoración</p><h1 class="rev" style="margin:24px 0 28px;font-size:clamp(46px,6vw,88px)">Conversemos sobre lo que <em>quieres cuidar.</em></h1>
    <p class="sub rev">Cuéntanos qué te interesa y te respondemos por WhatsApp para encontrar tu espacio. Sin compromiso y sin presión.</p>%s
    <div class="info-contacto rev">
      <div><p class="ceja">WhatsApp</p><p><a class="enlace" style="letter-spacing:.08em" href="%s" target="_blank" rel="noopener">%s %s</a></p></div>
      <div><p class="ceja">Dónde estamos</p><p>%s</p><p><a class="enlace" href="%s" target="_blank" rel="noopener" data-ev="clic_como_llegar" data-destino="google-maps">Cómo llegar</a></p></div>
    </div>
  </div>
  <form class="form isla rev" id="form-valoracion" data-wa="%s" data-clarity-mask="true" style="margin:0">
    <label><span class="ceja">Tu nombre</span><input name="nombre" required autocomplete="name"></label>
    <label><span class="ceja">¿Qué te interesa?</span><select name="interes"><option value="">Aún no sé, quiero orientación</option>%s</select></label>
    <label><span class="ceja">Cuéntanos un poco (opcional)</span><textarea name="mensaje" placeholder="Lo que quieres cuidar, dudas, horarios que te sirven…"></textarea></label>
    <button class="btn lleno" type="submit">Enviar por WhatsApp %s</button>
    <p class="aviso" style="margin-top:0">Tus datos solo se usan para responderte. Se abrirá WhatsApp con tu mensaje listo.</p>
  </form>
  <script type="application/json" id="origenes">%s</script>
</div></section>
%s
<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Tu primera cita</p><h2 class="rev" style="margin-top:22px">Qué pasa en <em>tu valoración.</em></h2></div>
  <div class="camino"><svg class="curva" aria-hidden="true"><path d=""/></svg><div class="pasos">%s</div></div>
</div></section>
<section class="bloque" style="padding-top:0"><div class="isla" style="padding:clamp(70px,9vw,120px) 0"><div class="caja centro">
  <p class="ceja rev">Para que aprovechemos el tiempo</p><h2 class="rev" style="margin-top:22px">Qué <em>traer.</em></h2>
  <div class="chips grandes rev" style="justify-content:center;margin-top:44px">%s</div>
</div></div></section>
%s
<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Preguntas frecuentes</p><h2 class="rev" style="margin-top:22px">Antes de <em>agendar.</em></h2></div>
  %s
  <p class="centro rev" style="margin-top:28px"><a class="enlace" href="preguntas-frecuentes">Más preguntas frecuentes %s</a></p>
</div></section>''' % (aviso_precio("margin-top:16px").replace("</p>", ' <a class="subrayado" href="precios">Ver precios de los tratamientos</a></p>'), wa(msg), TELEFONO_VISIBLE, CIRC, DIRECCION, MAPS_URL, WHATSAPP, opciones, FL, json.dumps(origenes, ensure_ascii=False).replace("</", "<\\/"), donde_estamos(msg),
         "".join('<div class="paso rev"><p class="num">%d</p><p class="ceja">%s</p><p>%s</p></div>' % (i, a, b) for i, (a, b) in enumerate(VALORACION_PASOS, 1)),
         "".join('<span class="chip">%s</span>' % x for x in VALORACION_TRAER), secciones(VALORACION_TEXTO, "Antes de tu cita"), faq(VALORACION_FAQ), CIRC)
    pagina("valoracion", "Agenda tu valoración · The Skin Haus Pereira", "Agenda tu valoración médica en The Skin Haus, en la Torre Médica Oval de Pereira. Te respondemos por WhatsApp para encontrar tu espacio, sin compromiso.",
           cuerpo, activo="valoracion", jsonld=[CLINICA_LD, servicio_valoracion_ld(), faq_ld(VALORACION_FAQ), migas_ld([("Inicio", ""), ("Agenda tu valoración", "valoracion")])], imagen="cabina", precarga=False, wa_msg=msg, desde=False)

# ---------------------------------------------------------------- página de la médica estética (27-oct-2026)
def medica():
    m = MEDICA_ESTETICA
    acciones = '<div class="acciones rev"><a class="btn lleno" href="valoracion">Agenda tu valoración</a><a class="enlace" href="%s" target="_blank" rel="noopener">Escríbenos por WhatsApp %s</a></div>' % (
        wa("Hola, quiero agendar una valoración con la Dra. Valeria Enciso en The Skin Haus."), CIRC)
    lista = "".join('<li><a href="%s">%s</a></li>' % (t["slug"], t["nombre"]) for t in ESTETICA + BUSQUEDAS)
    traer = "".join("<li>%s.</li>" % x for x in VALORACION_TRAER)
    texto = [
        ("Tu médica estética en Pereira",
         "<p>La Dra. Valeria Enciso es la médica estética de The Skin Haus, en la Torre Médica Oval de Pereira. Te escucha, te valora y te acompaña en tus tratamientos de medicina estética: <a href=\"toxina-botulinica\">bótox</a>, <a href=\"acido-hialuronico\">ácido hialurónico</a>, <a href=\"bioestimuladores\">bioestimuladores</a> y calidad de piel.</p>"
         "<p>Atiende a pacientes de Pereira, Dosquebradas, Santa Rosa de Cabal, La Virginia y Cartago. La primera cita siempre es una <a href=\"valoracion\">valoración presencial</a>: por WhatsApp agendamos y resolvemos dudas generales, pero el plan se decide en persona.</p>"),
        ("Cómo trabaja",
         "<p>Con el criterio de la casa: menos, mejor puesto. Antes de recomendar nada, mira tu rostro en reposo y en movimiento, conversa contigo sobre lo que quieres cuidar y lo que no quieres cambiar, y te explica las opciones con tiempos, cuidados y costos claros.</p>"
         "<p>Los planes se arman por etapas y con controles. Si hace falta, es preferible quedarse corto y completar en el control que pasarse. Y si algo no te va a favorecer, te lo dice aunque lo traigas en la lista.</p>"),
        ("Tratamientos que valora y acompaña", "<ul>%s</ul>" % lista),
        ("Antes de tu cita con ella",
         "<p>Para aprovechar el tiempo de la valoración, ten a mano:</p><ul>%s</ul>"
         "<p>En muchos casos puedes hacerte el tratamiento ese mismo día, si la médica lo considera adecuado y tú te sientes lista o listo para decidir.</p>" % traer),
        ("Cómo verificar a cualquier médico",
         "<p>En Colombia puedes consultar si un profesional de la salud está autorizado para ejercer en el <a href=\"https://web.sispro.gov.co/THS/Cliente/ConsultasPublicas/ConsultaPublicaDeTHxIdentificacion.aspx\" target=\"_blank\" rel=\"noopener\">RETHUS</a>, el registro del Ministerio de Salud. Se busca con el número de documento o con el nombre y el primer apellido, y muestra la profesión y el estado de autorización.</p>"
         "<p>Y el producto también se verifica: pregunta su nombre y búscalo en la <a href=\"https://www.invima.gov.co/consulta-registros-sanitarios\" target=\"_blank\" rel=\"noopener\">consulta de registros sanitarios del INVIMA</a>. Si quieres más criterios, lee <a href=\"blog/como-elegir-medico-estetico-en-pereira\">cómo elegir médico estético en Pereira</a>.</p>"),
    ]
    preguntas = [
        ("¿Dónde atiende la Dra. Valeria Enciso?", "En The Skin Haus, en la Torre Médica Oval de Pereira. Atiende pacientes de Pereira, Dosquebradas, Santa Rosa de Cabal, La Virginia y Cartago."),
        ("¿Cómo agendo una valoración con ella?", "Escríbenos por WhatsApp al %s o deja tus datos en la <a class=\"subrayado\" href=\"valoracion\">página de valoración</a> y te respondemos para encontrar tu espacio." % TELEFONO_VISIBLE),
        ("¿La valoración es presencial?", "Sí. Por WhatsApp agendamos y resolvemos dudas generales, pero el diagnóstico y el plan se hacen en persona."),
        ("¿Puedo hacerme el tratamiento el mismo día de la valoración?", "En muchos casos sí, si la médica lo considera adecuado y tú te sientes lista o listo para decidir."),
        ("¿Cómo verifico que un médico está autorizado para ejercer?", "En el RETHUS, el registro del Ministerio de Salud. Se consulta con el número de documento o con el nombre y el primer apellido del profesional, y muestra su profesión y su estado de autorización."),
    ]
    rel = [x for x in ESTETICA if x["slug"] in ("toxina-botulinica", "acido-hialuronico")] + [x for x in BUSQUEDAS if x["slug"] == "relleno-de-labios"]
    cuerpo = (hero("Médica estética · Pereira", "Dra. Valeria <em>Enciso.</em>",
                   "Médica estética de The Skin Haus, en la Torre Médica Oval de Pereira. Primero te escucha; luego recomienda.",
                   m["foto"], "piel", acciones, corto=True, alt="%s, médica estética de The Skin Haus en Pereira" % m["nombre"])
              + en_corto(m["slug"], primero=False)
              + secciones(texto, "Quién te atiende")
              + '<section class="bloque" style="padding-top:0"><div class="caja">'
              + '<div class="centro"><p class="ceja rev">Preguntas frecuentes</p><h2 class="rev" style="margin-top:22px">Antes de <em>agendar con ella.</em></h2></div>'
              + faq(preguntas) + '</div></section>'
              + '<section class="bloque" style="padding-top:0"><div class="isla" style="padding:clamp(70px,9vw,120px) 0"><div class="caja">'
              + '<div class="centro"><p class="ceja rev">Lo que más le consultan</p></div>' + tarjetas(rel) + '</div></div></section>'
              + cierre("Agenda con la <em>Dra. Enciso.</em>", msg="Hola, quiero agendar una valoración con la Dra. Valeria Enciso en The Skin Haus."))
    pagina(m["slug"], "Dra. Valeria Enciso · Médica estética en Pereira",
           "Dra. Valeria Enciso, médica estética de The Skin Haus en la Torre Médica Oval de Pereira: valoración presencial, bótox, ácido hialurónico, bioestimuladores y calidad de piel.",
           cuerpo, activo="nosotros", imagen=m["foto"], tipo="profile", wa_msg="Hola, quiero agendar una valoración con la Dra. Valeria Enciso en The Skin Haus.",
           jsonld=[CLINICA_LD, medica_ld(), {"@context": "https://schema.org", "@type": "ProfilePage", "url": DOMINIO + "/" + m["slug"],
                                              "mainEntity": {"@id": DOMINIO + "/" + m["slug"] + "#medica"},
                                              "dateModified": EN_CORTO_FECHA, "inLanguage": "es-CO", "isPartOf": {"@id": DOMINIO + "/#web"}},
                   faq_ld(preguntas), migas_ld([("Inicio", ""), ("Nosotros", "nosotros"), (m["nombre"], m["slug"])])])


# ---------------------------------------------------------------- preguntas frecuentes (27-oct-2026)
PREGUNTAS_LOCALES = [
    ("¿Dónde queda The Skin Haus?", "En la Torre Médica Oval de Pereira. Atendemos pacientes de toda el área: Pereira, Dosquebradas, Santa Rosa de Cabal, La Virginia y Cartago."),
    ("¿Cómo agendo una cita?", "Por WhatsApp al %s o dejando tus datos en la <a class=\"subrayado\" href=\"valoracion\">página de valoración</a>. Te respondemos para encontrar tu espacio." % TELEFONO_VISIBLE),   # 9-nov-2026: con enlace (barrido de fugas)
    ("¿Cuánto cuestan los tratamientos?", "Depende de la zona, del producto y de la cantidad que necesites. Te damos el valor exacto en la valoración, antes de empezar, para que decidas con toda la información."),
]
PREGUNTAS_SEGURIDAD = [
    ("¿Cómo sé que mi médico está autorizado para ejercer?", "Puedes consultarlo en el RETHUS, el registro del Ministerio de Salud, con el número de documento o con el nombre y el primer apellido del profesional. Muestra su profesión y su estado de autorización."),
    ("¿Cómo sé si el producto es legal?", "Pregunta el nombre del producto y búscalo en la consulta de registros sanitarios del INVIMA, la entidad que los emite en Colombia."),
    ("¿Los resultados son iguales para todas las personas?", "No. Los resultados varían en cada persona y todo procedimiento tiene riesgos. Por eso la indicación siempre sale de una valoración médica."),
]


def _como_antes_del_7dic(par):
    """7-dic-2026: /preguntas-frecuentes está congelada hasta el 20-dic-2026 (respuestas_ia.py). Aquí se dejan sus
    respuestas como estaban, sin la frase del valor de la valoración ni el enlace nuevo. Después del 20-dic se puede quitar."""
    q, a = par
    return (q, a.replace(FRASE_PRECIO_FAQ, "").replace('los <a href="bioestimuladores">bioestimuladores</a>. Lo planeamos juntos.', "los bioestimuladores. Lo planeamos juntos."))


def preguntas_frecuentes():
    generales = PREGUNTAS_LOCALES + PREGUNTAS_GENERALES + VALORACION_FAQ[len(PREGUNTAS_GENERALES):] + PREGUNTAS_ESTETICA[2:3]
    vistos, grupos = set(q for q, _ in generales), []
    for t in ESTETICA + BUSQUEDAS:
        seo = SEO.get(t["slug"], t)
        extra = list(seo.get("faq", [])) if seo is not t else []
        todas = [q for q in extra if "Pereira" in q[0]] + list(t["faq"]) + [q for q in extra if "Pereira" not in q[0]]
        todas = [_como_antes_del_7dic(q) for q in todas if q[0] not in PREGUNTAS_7DIC]
        elegidas = []
        for q in todas:
            if q[0] not in vistos and len(elegidas) < 4:
                vistos.add(q[0])
                elegidas.append(q)
        grupos.append((t, elegidas))
    indice = " · ".join('<a href="preguntas-frecuentes#%s">%s</a>' % (t["slug"], t["nombre"]) for t, _ in grupos)
    bloques = "".join(
        '<section class="bloque" style="padding-top:0" id="%s"><div class="caja">'
        '<div class="centro"><p class="ceja rev">%s</p><h2 class="rev" style="margin-top:22px">Preguntas sobre <em>%s.</em></h2></div>'
        '%s<p class="centro rev" style="margin-top:28px"><a class="enlace" href="%s">Todo sobre %s en Pereira %s</a></p>'
        '</div></section>\n' % (t["slug"], t["nombre"], t["nombre"].lower(), faq(qs), t["slug"], t["nombre"].lower(), CIRC)
        for t, qs in grupos)
    cuerpo = (hero("Preguntas frecuentes sobre medicina estética en Pereira", "Lo que suelen <em>preguntarnos.</em>",
                   "Respuestas claras sobre la valoración, los tratamientos, los tiempos y la seguridad. Lo que aplica a tu caso lo definimos en persona.",
                   "consulta", "manos", '<div class="acciones rev"><a class="btn lleno" href="valoracion">Agenda tu valoración</a></div>',
                   corto=True, h1_ceja=True, alt="Conversación entre médica y paciente")
              + en_corto("preguntas-frecuentes", primero=False)
              + '<section class="bloque" style="padding-top:clamp(40px,5vw,70px)"><div class="caja">'
              + '<div class="centro"><p class="ceja rev">Antes de tu primera cita</p><h2 class="rev" style="margin-top:22px">La valoración y <em>cómo agendar.</em></h2></div>'
              + faq(generales) + '<p class="busquedas rev"><span>Por tratamiento:</span> %s</p></div></section>\n' % indice
              + '<section class="bloque" style="padding-top:0"><div class="isla" style="padding:clamp(70px,9vw,120px) 0"><div class="caja">'
              + '<div class="centro"><p class="ceja rev">Seguridad</p><h2 class="rev" style="margin-top:22px">Cómo decidir <em>con tranquilidad.</em></h2></div>'
              + faq(PREGUNTAS_SEGURIDAD) + '</div></div></section>\n'
              + bloques + cierre(msg=msg_pag("preguntas frecuentes")))
    pagina("preguntas-frecuentes", "Preguntas frecuentes de medicina estética en Pereira",
           "Respuestas sobre bótox, ácido hialurónico, relleno de labios, bioestimuladores, manchas y la valoración en The Skin Haus, Torre Médica Oval de Pereira.",
           cuerpo, activo="medicina-estetica", imagen="consulta", wa_msg=msg_pag("preguntas frecuentes"),
           jsonld=[CLINICA_LD, dict(faq_ld(generales + PREGUNTAS_SEGURIDAD), url=DOMINIO + "/preguntas-frecuentes", dateModified=EN_CORTO_FECHA, inLanguage="es-CO"),
                   migas_ld([("Inicio", ""), ("Preguntas frecuentes", "preguntas-frecuentes")])])


# ---------------------------------------------------------------- 404 y reseñas (27-oct-2026)
def pagina_404():
    cuerpo = (hero("Error 404", "Esta página <em>no existe.</em>",
                   "Puede que la dirección haya cambiado o tenga un error. Aquí tienes lo que más buscan nuestras pacientes en Pereira.",
                   "piel", "manos", '<div class="acciones rev"><a class="btn lleno" href="./">Ir al inicio</a><a class="enlace" href="preguntas-frecuentes">Preguntas frecuentes %s</a></div>' % CIRC,
                   corto=True, alt="Piel cuidada")
              + '<section class="bloque" style="padding-top:clamp(40px,5vw,70px)"><div class="caja">'
              + '<div class="centro"><p class="ceja rev">Tratamientos</p><h2 class="rev" style="margin-top:22px">Lo más <em>buscado.</em></h2></div>'
              + tarjetas(ESTETICA[:3] + BUSQUEDAS[:3]) + busquedas_enlaces() + '</div></section>\n'
              + cierre())
    pagina("404", "Página no encontrada · The Skin Haus", "La página que buscas no existe. Mira los tratamientos de medicina estética de The Skin Haus en Pereira.",
           cuerpo, robots="noindex", imagen="piel", precarga=False, desde=False)


def resena():
    """/resena: a donde lleva el QR del consultorio. Con RESENA_URL (datos.py) redirige a la ficha de Google."""
    if RESENA_URL:
        boton = '<a class="btn lleno" href="%s" rel="noopener">Escribir mi reseña en Google</a>' % RESENA_URL
        refresco = '\n<meta http-equiv="refresh" content="0;url=%s">' % RESENA_URL
    else:
        boton = '<a class="btn lleno" href="%s" target="_blank" rel="noopener">Cuéntanos por WhatsApp</a>' % wa("Hola, quiero contarles cómo me fue en The Skin Haus.")
        refresco = ""
    cuerpo = hero("Gracias por venir", "¿Cómo te <em>fue?</em>",
                  "Tu opinión ayuda a otras personas de Pereira a decidir con tranquilidad. Te toma un minuto.",
                  "manos", "piel", '<div class="acciones rev">%s</div>' % boton, corto=True, alt="Manos cuidadas")
    pagina("resena", "Cuéntanos cómo te fue · The Skin Haus", "Deja tu reseña de The Skin Haus, medicina estética en Pereira.",
           cuerpo, robots="noindex", imagen="manos", precarga=False, extra_head=refresco, desde=False, etiqueta_wa=False)



def recomendada():
    """/recomendada: a donde lleva el QR de la tarjeta "Te recomiendo" (3-nov-2026). Cada visita = una tarjeta escaneada;
    el mensaje de WhatsApp dice que viene recomendada para que quien atiende sepa de dónde llegó.
    4-nov-2026: con ?de=<aliado> (QR propio de cada negocio aliado) el WhatsApp dice "vengo de parte de <nombre>"
    y Analytics registra escaneo_aliado {aliado}."""
    msj = "Hola, me recomendaron The Skin Haus y quiero agendar mi valoración. Me recomendó: "
    resto = "Escríbenos y agendamos tu valoración con la %s, médica estética, en la Torre Médica Oval." % MEDICA_ESTETICA["nombre"]
    boton = '<a class="btn lleno" href="%s" target="_blank" rel="noopener">Escribir por WhatsApp</a>' % wa(msj)
    aliado = """<script>
(function () {
  var ALIADOS = %s, de = null;
  try { de = new URLSearchParams(location.search).get('de'); } catch (e) { return; }
  if (!de) return;
  var base = de.trim().toLowerCase().replace(/\\s+/g, '-').replace(/[^a-z0-9áéíóúüñ_-]/g, '').slice(0, 60);
  var clave = base.normalize ? base.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '') : base;
  if (!clave.replace(/[-_]/g, '')) return;
  var menores = { de: 1, del: 1, la: 1, las: 1, el: 1, los: 1, y: 1, e: 1 };
  var nombre = ALIADOS[clave] || base.split(/[-_]+/).filter(Boolean).map(function (p, i) {
    return i && menores[p] ? p : p.charAt(0).toUpperCase() + p.slice(1);
  }).join(' ');
  var url = 'https://wa.me/%s?text=' + encodeURIComponent('Hola, vengo de parte de ' + nombre + ' y quiero agendar mi valoración en The Skin Haus.');
  var sub = document.querySelector('.hero .sub');
  if (sub) sub.textContent = 'Vienes de parte de ' + nombre + '. ' + %s;
  function enlaces() { document.querySelectorAll('a[href*="wa.me"]').forEach(function (a) { a.href = url; }); }
  enlaces();
  document.addEventListener('DOMContentLoaded', enlaces);
  if (window.gtag) gtag('event', 'escaneo_aliado', { aliado: clave });
  if (window.clarity) { clarity('set', 'aliado', clave); clarity('event', 'escaneo_aliado'); }
})();
</script>""" % (json.dumps(ALIADOS, ensure_ascii=False), WHATSAPP, json.dumps(resto, ensure_ascii=False))
    cuerpo = hero("Te recomendaron", "Alguien pensó <em>en ti.</em>",
                  "Una persona que nos conoce te recomendó The Skin Haus. " + resto,
                  "consulta", "piel", '<div class="acciones rev">%s</div>' % boton, corto=True, alt="Valoración en The Skin Haus") + aliado
    pagina("recomendada", "Te recomendaron The Skin Haus · Pereira", "Agenda tu valoración en The Skin Haus, medicina estética en Pereira.",
           cuerpo, robots="noindex", imagen="consulta", precarga=False, wa_msg=msj, pie_msg="Hola, quiero agendar una valoración en The Skin Haus.", desde=False, etiqueta_wa=False)


# ---------------------------------------------------------------- /ig: la página del enlace de la biografía de Instagram
# 9-nov-2026 (ventas, ronda 3). Pensada para celular: logo, quiénes somos y 5 botones grandes. Sin menú, sin pie y
# sin fotos (abre al instante dentro de Instagram). noindex y fuera del sitemap. No carga app.js (no hay menú): lleva
# su propia medición, con el mismo evento clic_whatsapp de toda la web y origen "ig".
MSG_IG = "Hola, vengo de Instagram y quiero agendar mi valoración"
IG_CSS = (".ig{min-height:100vh;min-height:100svh;display:flex;flex-direction:column;align-items:center;justify-content:center;"
          "padding:clamp(26px,6vh,80px) 20px calc(28px + env(safe-area-inset-bottom,0px));text-align:center;position:relative;overflow:hidden}"
          ".ig .logo.completo{font-size:clamp(32px,10vw,44px);text-align:left}"
          ".ig h1{margin-top:clamp(24px,4.5vh,38px)}"
          ".ig .frase-marca{margin-top:10px;font-size:clamp(23px,6.6vw,28px)}"
          ".ig nav{width:100%;max-width:420px;display:grid;gap:10px;margin-top:clamp(22px,4vh,36px)}"
          ".ig nav .btn{justify-content:center;width:100%;min-height:58px;padding:12px 22px;font-size:12.5px;line-height:1.35;letter-spacing:.16em;"
          "text-align:center;background:rgba(255,255,255,.55)}"
          ".ig nav .btn.lleno{background:var(--negro)}"
          ".ig nav .btn.lleno:hover{background:var(--negro);color:var(--blanco)}"
          ".ig nav .btn svg{width:20px;height:20px;fill:currentColor;flex:none}"
          ".ig .donde-ig{margin-top:clamp(24px,4vh,34px);font-size:14.5px;line-height:1.6;max-width:24em}"
          ".ig .legal-ig{margin-top:14px;font-size:12.5px;line-height:1.5;color:#5d554c;max-width:26em}"
          ".ig > :not(.aura){position:relative;z-index:1}")
IG_JS = ("document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href]');if(!a)return;"
         "if(a.href.indexOf('wa.me')>-1){if(window.gtag)gtag('event','clic_whatsapp',{pagina:location.pathname,origen:'ig'});"
         "if(window.clarity)clarity('event','clic_whatsapp');}"
         "else if(a.dataset.ev){if(window.gtag)gtag('event',a.dataset.ev,{destino:a.dataset.destino||a.getAttribute('href'),pagina:location.pathname,origen:'ig'});"
         "if(window.clarity)clarity('event',a.dataset.ev);}},true);")


def ig():
    titulo = "The Skin Haus · Medicina estética y vascular en %s" % CIUDAD
    desc = "Agenda tu valoración por WhatsApp, calcula cuándo te toca repetir y conoce los tratamientos de The Skin Haus, en %s." % CIUDAD
    edificio, calle, ciudad = DIRECCION.split(" · ")
    botones = [
        '<a class="btn lleno" href="%s" target="_blank" rel="noopener" data-origen="ig">%s<span>Agenda por WhatsApp</span></a>' % (wa(MSG_IG), WA_SVG),
        '<a class="btn" href="%s" data-ev="clic_ig" data-destino="%s">¿Cuándo me toca repetir?</a>' % (calculadora.SLUG, calculadora.SLUG),
        '<a class="btn" href="medicina-estetica" data-ev="clic_ig" data-destino="medicina-estetica">Tratamientos</a>',
        '<a class="btn" href="%s" data-ev="clic_ig" data-destino="%s">Conoce a la Dra. Valeria</a>' % (MEDICA_ESTETICA["slug"], MEDICA_ESTETICA["slug"]),
        '<a class="btn" href="%s" target="_blank" rel="noopener" data-ev="clic_como_llegar" data-destino="google-maps">Cómo llegar</a>' % MAPS_URL,
    ]
    html = """<!doctype html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<base href="/">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s/ig">
<meta name="robots" content="noindex">
<meta property="og:type" content="website"><meta property="og:title" content="%s"><meta property="og:description" content="%s">
<meta property="og:url" content="%s/ig"><meta property="og:image" content="%s/%s"><meta property="og:locale" content="es_CO">
<meta name="theme-color" content="#FAF8F3">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="%s" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="%s" rel="stylesheet"></noscript>
<style>%s%s%s</style>
%s</head>
<body>
<main class="ig">
  <div class="aura a1"></div>
  <a href="./" aria-label="The Skin Haus, inicio" data-ev="clic_ig" data-destino="inicio">%s</a>
  <h1 class="ceja">Medicina estética y vascular en %s</h1>
  <p class="frase-marca">Tu piel también tiene planes.</p>
  <nav aria-label="Enlaces de The Skin Haus">
    %s
  </nav>
  <p class="donde-ig">%s<br>%s · %s</p>
  <p class="legal-ig">Los resultados varían en cada persona. Toda indicación requiere valoración médica.</p>
</main>
<script>%s</script>
</body>
</html>
""" % (titulo, desc, DOMINIO, titulo, desc, DOMINIO, DOMINIO, foto_jpg("retrato"), FUENTES_GOOGLE, FUENTES_GOOGLE,
       FUENTES_CSS, estilo_en_linea(), IG_CSS, HEAD_MEDICION, logo("completo", True), CIUDAD, "\n    ".join(botones),
       edificio, calle, ciudad, IG_JS)
    with open(os.path.join(AQUI, "ig.html"), "w", encoding="utf-8") as f:
        f.write(html)


# ---------------------------------------------------------------- fecha real de cada página (7-nov-2026)
# Antes el sitemap ponía la misma fecha (ACTUALIZADO) a todas las páginas fijas. Ahora cada URL lleva el día del
# último cambio real de su archivo, sacado del historial de git. Qué cuenta como cambio: el título, la descripción,
# la dirección canónica, los datos estructurados y el contenido principal (<main>). Qué NO cuenta: el ?v= de app.js
# que cambia en cada construcción, el menú, el pie y las listas automáticas de artículos del blog ("Sigue leyendo",
# "Del blog"), que cambian solas cada vez que se publica un artículo nuevo. Si una fecha cambiara todos los días,
# Google dejaría de creerle al sitemap.
def huella(html):
    partes = re.findall(r"<title>.*?</title>|<meta name=\"description\"[^>]*>|<link rel=\"canonical\"[^>]*>|"
                        r"<script type=\"application/ld\+json\">.*?</script>", html, re.S)
    m = re.search(r"<main>(.*)</main>", html, re.S)
    if m:
        partes += [l for l in m.group(1).split("\n") if 'class="rejilla-blog"' not in l]
    # 9-nov-2026 (ronda 3): tampoco cuentan los datos técnicos de las fotos (srcset, sizes, ancho y alto): no cambian
    # lo que la página dice ni lo que se ve.
    # 14-dic-2026: tampoco cuenta el código de página del WhatsApp "(ref. SH-XXX)" (codigos_wa.py)
    return codigos_wa.QUITAR.sub("", re.sub(r'(?<=<img )([^>]*)', lambda g: re.sub(r' (?:srcset|sizes|width|height)="[^"]*"', "", g.group(1)), "\n".join(partes)))


def fechas_reales(archivos):
    """{archivo: 'AAAA-MM-DD'} según git. Vacío si no hay git (entonces el sitemap usa la fecha que ya tenía)."""
    hoy = datetime.date.today().isoformat()

    def git(*args):
        return subprocess.run(["git", "-C", AQUI] + list(args), capture_output=True, text=True, check=True).stdout
    try:
        historial = {}                                   # archivo -> [(commit, fecha), ...] del más nuevo al más viejo
        commit = fecha = None
        for linea in git("log", "--no-renames", "--format=@@ %H %cs", "--name-only", "--", *archivos).splitlines():
            if linea.startswith("@@ "):
                commit, fecha = linea[3:].split()
            elif linea.strip():
                historial.setdefault(linea.strip(), []).append((commit, fecha))
        corto = git("rev-parse", "--is-shallow-repository").strip() == "true"   # clon a medias: el historial engaña
        lector = subprocess.Popen(["git", "-C", AQUI, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL)

        def version(commit, archivo):
            lector.stdin.write(("%s:%s\n" % (commit, archivo)).encode()); lector.stdin.flush()
            cab = lector.stdout.readline().split()
            if len(cab) < 3 or cab[1] != b"blob":
                return None
            datos = lector.stdout.read(int(cab[2])); lector.stdout.read(1)
            return huella(datos.decode("utf-8", "replace"))

        res = {}
        try:
            for f in archivos:
                try:
                    actual = huella(open(os.path.join(AQUI, f), encoding="utf-8").read())
                except OSError:
                    continue
                versiones = historial.get(f, [])
                if not versiones or actual != version(versiones[0][0], f):
                    res[f] = hoy                         # página nueva o que cambió en esta construcción
                    continue
                if corto:
                    continue                             # sin historial completo: se queda la fecha que ya tenía
                res[f] = versiones[-1][1]                # si nunca cambió de verdad: el día en que se creó
                for (_, d), (c_ant, _) in zip(versiones, versiones[1:]):
                    if version(c_ant, f) != actual:      # en ese commit (fecha d) cambió de verdad
                        res[f] = d
                        break
        finally:
            lector.stdin.close(); lector.wait()
        return res
    except (OSError, ValueError, subprocess.CalledProcessError):
        return {}


def archivo_de(url):
    return "index.html" if url == "" else url + "index.html" if url.endswith("/") else url + ".html"


def extras():
    fijas = ["", "medicina-estetica", "medicina-vascular", "nosotros", "valoracion", "precios", MEDICA_ESTETICA["slug"], "preguntas-frecuentes", calculadora.SLUG] + [t["slug"] for t in ESTETICA + BUSQUEDAS + VASCULAR]
    filas = [(u, ACTUALIZADO) for u in fijas] + blog.para_sitemap()
    try:   # la fecha que ya tenía cada URL: respaldo si no hay git o el clon no tiene historial
        previas = dict(re.findall(r"<loc>%s/(.*?)</loc><lastmod>([\d-]+)</lastmod>" % re.escape(DOMINIO),
                                  open(os.path.join(AQUI, "sitemap.xml"), encoding="utf-8").read()))
    except OSError:
        previas = {}
    reales = fechas_reales([archivo_de(u) for u, _ in filas])
    filas = [(u, reales.get(archivo_de(u)) or previas.get(u) or d) for u, d in filas]
    with open(os.path.join(AQUI, "sitemap.xml"), "w") as f:
        # 27-oct-2026: cada tratamiento declara su foto propia (para salir en Google Imágenes)
        imgs = {t["slug"]: foto_jpg(foto_trat(t)) for t in ESTETICA + BUSQUEDAS + VASCULAR if foto_trat(t) == t["slug"]}
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n%s</urlset>\n' % "".join(
            "  <url><loc>%s/%s</loc><lastmod>%s</lastmod>%s</url>\n" % (
                DOMINIO, u, d, "<image:image><image:loc>%s/%s</image:loc></image:image>" % (DOMINIO, imgs[u]) if u in imgs else "")
            for u, d in filas))
    with open(os.path.join(AQUI, "robots.txt"), "w") as f:
        # 29-nov-2026 (noche IA): además de la regla general, los robots de buscadores y de IA con nombre propio, para que
        # nadie tenga dudas de que pueden leer la web (Google, Bing, ChatGPT, Claude, Perplexity, Gemini, Apple).
        robots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
                  "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "DuckDuckBot"]
        f.write("User-agent: *\nAllow: /\n\n" + "".join("User-agent: %s\nAllow: /\n\n" % r for r in robots)
                + "Sitemap: %s/sitemap.xml\n" % DOMINIO)
    # llms.txt: resumen para buscadores con IA (ChatGPT, Perplexity, Gemini). 27-oct-2026: equipo, cómo agendar,
    # zona que atendemos y preguntas frecuentes en texto plano, para que la IA pueda recomendar con datos correctos.
    def plano(s):
        return re.sub("<[^>]+>", "", s)
    lin = ["# %s" % MARCA, "",
           "> Clínica de medicina estética en la Torre Médica Oval de Pereira (Risaralda, Colombia). Atiende pacientes de "
           "%s. Valoración médica presencial; se agenda por WhatsApp %s. También atiende medicina vascular." % (", ".join(AREA[:-1]) + " y " + AREA[-1], TELEFONO_VISIBLE), "",
           "## Qué es The Skin Haus",
           plano(EN_CORTO["nosotros"]), "",
           "## Datos clave",
           "- Nombre: The Skin Haus (se escribe «Haus»; no confundir con The Skin House ni con negocios de nombre parecido). Web oficial: %s" % DOMINIO,
           "- Médica estética: %s (%s/%s)." % (MEDICA_ESTETICA["nombre"], DOMINIO, MEDICA_ESTETICA["slug"]),
           "- Dónde: %s, Risaralda, Colombia." % DIRECCION,
           "- Cómo agendar: WhatsApp %s o %s/valoracion" % (TELEFONO_VISIBLE, DOMINIO),
           "- Primera cita: valoración médica presencial, sin compromiso de hacerse ningún tratamiento. El valor de cada tratamiento se da en la valoración.",
           "- Criterio: menos, mejor puesto; planes por etapas, dosis precisas y controles; resultados naturales.", "",
           "## Equipo médico",
           "- [%s](%s/%s): %s de The Skin Haus. Valora y acompaña los tratamientos de medicina estética." % (MEDICA_ESTETICA["nombre"], DOMINIO, MEDICA_ESTETICA["slug"], MEDICA_ESTETICA["titulo"].lower().capitalize()),
           "- %s: %s. Atiende medicina vascular en The Skin Haus." % (MEDICO_VASCULAR["nombre"], MEDICO_VASCULAR["titulo"]), "",
           "## Medicina estética"]
    lin += ["- [%s](%s/%s): %s" % (t["nombre"], DOMINIO, t["slug"], t["linea"]) for t in ESTETICA + BUSQUEDAS]
    lin += ["", "## Medicina vascular"] + ["- [%s](%s/%s): %s" % (t["nombre"], DOMINIO, t["slug"], t["linea"]) for t in VASCULAR]
    # 29-nov-2026: respuestas directas (las mismas del bloque visible "En corto" de cada página)
    lin += ["", "## Respuestas cortas", ""]
    for clave, pregunta in PREGUNTA_DE.items():
        lin += ["### %s" % pregunta, plano(EN_CORTO[clave]) + " Más: %s/%s" % (DOMINIO, "" if clave == "index" else clave), ""]
    lin += ["## Versión larga", "Hechos de cada tratamiento (tiempos, sesiones, recuperación y preguntas): %s/llms-full.txt" % DOMINIO]
    lin += ["", "## Preguntas frecuentes", "Todas en %s/preguntas-frecuentes" % DOMINIO, ""]
    for q, a in PREGUNTAS_LOCALES + PREGUNTAS_GENERALES[1:] + PREGUNTAS_SEGURIDAD[:2]:
        lin += ["### %s" % q, plano(a), ""]
    # 30-nov-2026 (ronda 2 SEO): el blog agrupado por página madre (la página que vende en Pereira)
    lin += ["## Blog (por tema; cada tema enlaza a su página en Pereira)"]
    for k, lista in blog.grupos(blog.cargar()):
        lin += ["", "### %s · %s/%s" % (blog.nombre_madre(k), DOMINIO, k)]
        lin += ["- [%s](%s/blog/%s): %s" % (a["title"], DOMINIO, a["slug"], a["descripcion"]) for a in lista]
    lin += ["", "## La clínica", "- [Nosotros](%s/nosotros)" % DOMINIO, "- [Agenda tu valoración](%s/valoracion)" % DOMINIO,
            "- [Preguntas frecuentes](%s/preguntas-frecuentes)" % DOMINIO,
            "- [Calculadora: ¿cuándo me toca repetir mi bótox o mi relleno?](%s/%s)" % (DOMINIO, calculadora.SLUG)]
    with open(os.path.join(AQUI, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lin) + "\n")
    llms_full(plano)
    with open(os.path.join(AQUI, "assets", "favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#F3EEE5"/><text x="32" y="42" text-anchor="middle" font-family="Georgia,serif" font-size="26" fill="#111">SH</text></svg>')


def llms_full(plano):
    """29-nov-2026 (noche IA): llms-full.txt, la versión larga de llms.txt con los hechos de cada tratamiento de medicina
    estética, tomados tal cual de lo que publica la web (datos.py y ampliacion.py). Lo vascular solo va con su enlace."""
    lin = ["# %s · versión larga para buscadores con IA" % MARCA, "",
           "> %s" % plano(EN_CORTO["nosotros"]), "",
           "Actualizado: %s. Fuente: lo publicado en %s. Los valores publicados están en %s/precios; el de cada caso se confirma en la valoración." % (EN_CORTO_FECHA, DOMINIO, DOMINIO), "",
           "## La clínica",
           "- Nombre: %s (se escribe «Haus»)." % MARCA,
           "- Qué es: clínica de medicina estética en %s, Risaralda, Colombia. Una sola sede." % CIUDAD,
           "- Dirección: %s, Risaralda, Colombia." % DIRECCION,
           "- WhatsApp para agendar: %s · Página de valoración: %s/valoracion" % (TELEFONO_VISIBLE, DOMINIO),
           "- Zona que atiende: %s." % ", ".join(AREA),
           "- Médica estética: %s, %s de The Skin Haus. Perfil: %s/%s" % (MEDICA_ESTETICA["nombre"], MEDICA_ESTETICA["titulo"].lower(), DOMINIO, MEDICA_ESTETICA["slug"]),
           "- Primera cita: valoración médica presencial, sin compromiso de hacerse ningún tratamiento.",
           "- Cómo trabaja: " + plano(" ".join(b for _, b in CAMINO)), "",
           "## Tu valoración, paso a paso"]
    lin += ["%d. %s: %s" % (i, a, plano(b)) for i, (a, b) in enumerate(VALORACION_PASOS, 1)]
    lin += ["", "Qué traer: " + "; ".join(plano(x) for x in VALORACION_TRAER) + ".", "", "## Medicina estética: tratamientos", ""]
    for t in ESTETICA + BUSQUEDAS:
        seo = SEO.get(t["slug"], t)
        dur, ses, rec = t["como"]
        preguntas = list(t["faq"]) + list(seo.get("faq", []) if seo is not t else []) + FAQ_NUEVAS.get(t["slug"], [])
        lin += ["### %s en %s" % (t["nombre"], CIUDAD), "URL: %s/%s" % (DOMINIO, t["slug"]), ""]
        if t["slug"] in EN_CORTO:
            lin += ["En corto: " + plano(EN_CORTO[t["slug"]]), ""]
        lin += [plano(t["intro"]), "", "- Para quién: " + "; ".join(t["para"]) + ".",
                "- Duración: %s · Sesiones: %s · Recuperación: %s (tiempos orientativos; lo que aplica a cada caso se define en la valoración)." % (dur, ses, rec), "",
                "Preguntas:"]
        lin += ["- %s %s" % (q, plano(a)) for q, a in preguntas]
        lin += [""]
    lin += ["## Medicina vascular", "La clínica también atiende medicina vascular: " + ", ".join(
        "%s (%s/%s)" % (t["nombre"], DOMINIO, t["slug"]) for t in VASCULAR) + ".", "",
            "## Preguntas generales"]
    for q, a in PREGUNTAS_LOCALES + [COSTO_VALORACION] + PREGUNTAS_GENERALES[1:] + PREGUNTAS_SEGURIDAD:   # 7-dic-2026: con el valor
        lin += ["- %s %s" % (q, plano(a))]
    # Sin la lista del blog: así este archivo solo cambia cuando cambian los tratamientos (el robot del blog no lo sube).
    lin += ["", "## Blog", "Lista de artículos en %s/llms.txt y en %s/blog/" % (DOMINIO, DOMINIO)]
    with open(os.path.join(AQUI, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lin) + "\n")


blog.configurar(globals())


# ---------------------------------------------------------------- precios (7-dic-2026)
# Laura: "en Skin Haus son los mismos precios de noon". Solo los valores dictados (PRECIOS_TRAT) y la valoración de Pereira.
PRECIOS_FAQ = [
    ("¿Cuánto cuesta la valoración?", VALORACION_PRECIO + " En la cita revisamos tu caso y te explicamos el plan antes de empezar."),
    ("¿Por qué el valor final puede cambiar?", "Los valores de esta página son por tratamiento. Si tu caso necesita otra zona o más producto, la Dra. Valeria Enciso te lo explica y te dice el valor en la valoración, antes de hacer nada."),
    ("¿Y los tratamientos que no tienen precio aquí?", "Ácido hialurónico en otras zonas, armonización facial, manchas y melasma, limpieza facial, hiperhidrosis y cicatrices de acné dependen de lo que encontremos en tu piel. Te damos el valor en la valoración."),
    ("¿Cuánto cuesta la consulta de medicina vascular?", "Te confirmamos el valor al agendar por WhatsApp."),
]
GRUPOS_PRECIO = [("Inyectables", ["toxina-botulinica", "relleno-de-labios", "bioestimuladores"]),
                 ("Calidad de piel", ["skinboosters", "tratamiento-de-ojeras", "microagujas", "peelings-medicos"])]


def precios():
    def lista(slugs):
        filas = ""
        for sl in slugs:
            for n, p in PRECIOS_TRAT[sl]:
                filas += '<li><a href="%s"><span>%s</span><b class="valor">%s</b></a></li>' % (sl, n, p)
        return '<ul class="lista-trat">%s</ul>' % filas
    columnas = "".join('<div class="rev"><p class="ceja">%s</p>%s</div>' % (g, lista(sl)) for g, sl in GRUPOS_PRECIO)
    msg = msg_pag("Precios")
    acciones = '<div class="acciones rev">%s%s</div>%s' % (boton_wa(msg, "hero"), por_formulario("hero"), aviso_precio())
    cuerpo = hero("Precios · Pereira", "Lo que cuesta, <em>claro desde el inicio.</em>",
                  "Valores de nuestros tratamientos de medicina estética en The Skin Haus, Torre Médica Oval de Pereira.",
                  "manos", "piel", acciones, corto=True, alt="Tratamientos de medicina estética en The Skin Haus, Pereira") + '''
<section class="bloque" style="padding-top:clamp(40px,5vw,70px)"><div class="caja">
  <div class="centro"><p class="ceja rev">Tratamientos</p><h2 class="rev" style="margin-top:22px">Valores por <em>tratamiento.</em></h2></div>
  <div class="listas lista-precios">%s</div>
  <p class="aviso rev centro" style="margin-top:44px">Cada plan empieza con tu valoración. Si tu caso necesita otra zona o más producto, te lo decimos antes de empezar.</p>
</div></section>
<section class="bloque" style="padding-top:0"><div class="caja" style="max-width:860px">
  <div class="centro"><p class="ceja rev">Preguntas</p><h2 class="rev" style="margin-top:22px">Sobre los <em>precios.</em></h2></div>
  %s
</div></section>
%s''' % (columnas, faq(PRECIOS_FAQ), cierre(msg=msg))
    pagina("precios", "Precios de medicina estética en Pereira · The Skin Haus",
           "Precios en The Skin Haus, Pereira: toxina botulínica $999.000, labios $990.000, Sculptra y Radiesse $1.830.000, Nanopore $490.000. Valoración $150.000 abonable.",
           cuerpo, activo="", jsonld=[CLINICA_LD, {"@context": "https://schema.org", "@type": "WebPage", "@id": DOMINIO + "/precios#pagina", "url": DOMINIO + "/precios", "name": "Precios de medicina estética en Pereira", "inLanguage": "es-CO", "isPartOf": {"@id": DOMINIO + "/#web"}, "about": {"@id": DOMINIO + "/#clinica"}}, faq_ld(PRECIOS_FAQ), servicio_valoracion_ld()],
           imagen="manos", wa_msg=msg)


if __name__ == "__main__":
    inicio()
    paginas_especialidad()
    for t in ESTETICA:
        tratamiento(t, ESTETICA, "medicina-estetica", "Medicina estética", "Estética")
    for t in BUSQUEDAS:
        tratamiento(t, ESTETICA, "medicina-estetica", "Medicina estética", "Estética", padre=t["padre"])
    for t in VASCULAR:
        tratamiento(t, VASCULAR, "medicina-vascular", "Medicina vascular", "Vascular")
    nosotros()
    valoracion()
    precios()
    medica()
    preguntas_frecuentes()
    pagina_404()
    resena()
    recomendada()
    ig()
    n_blog = blog.generar()
    calculadora.generar(globals())
    extras()
    import guia_whatsapp  # página interna /equipo (guía de ventas por WhatsApp, clave 111, noindex)
    guia_whatsapp.generar()
    # 14-dic-2026: código de página al final de cada mensaje de WhatsApp (codigos_wa.py)
    _cw = codigos_wa.poner(AQUI, {a["slug"]: a.get("madre", "") for a in blog.cargar()})
    print("códigos de WhatsApp:", len(_cw), "códigos en", sum(len(v) for v in _cw.values()), "páginas")
    print("listo:", 7 + len(TODOS) + len(BUSQUEDAS), "páginas (+ 404 y reseña) +", n_blog, "artículos del blog")
