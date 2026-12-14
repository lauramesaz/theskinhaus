# -*- coding: utf-8 -*-
# The Skin Haus · Código de página en el WhatsApp (14-dic-2026).
# Cada mensaje a nuestro WhatsApp termina en "(ref. SH-XXX)" para saber qué página trajo cada cita pagada.
# Se pone AL FINAL del build, sobre el HTML ya escrito. huella() de build.py no cuenta el código, así que no cambia
# ninguna fecha del sitemap. El resto del mensaje no cambia: el código va al final. En cada página va además un script
# corto que pone el código en los enlaces que se arman en vivo (aliados, resultado de la calculadora) justo en el clic,
# y window.SH_REF para el formulario de valoración (assets/app.js).
# Forma: SH-<tema> en páginas; SH-<tema>-BLOG en el blog (tema = la página madre del artículo). Máximo 12 caracteres.
# Para una página nueva: añadirla a TEMAS (si no está, lleva SH-WEB).
import os, re

NUMERO = "573174412203"
TEMAS = {
    "index": "WEB", "nosotros": "NOS", "valoracion": "VAL", "precios": "PRE", "preguntas-frecuentes": "FAQ",
    "dra-valeria-enciso": "DRA", "medicina-estetica": "EST", "medicina-vascular": "VASC", "ig": "IG",
    "recomendada": "ALIADO", "resena": "RES", "tu-fecha": "FECHA", "cuando-repetir": "REPETIR", "404": "WEB",
    "toxina-botulinica": "TOX", "acido-hialuronico": "AH", "relleno-de-labios": "LAB", "armonizacion-facial": "ARM",
    "bioestimuladores": "BIO", "skinboosters": "SKB", "tratamiento-de-ojeras": "OJER", "lineas-de-expresion": "LIN",
    "manchas-y-melasma": "MEL", "peelings-medicos": "PEEL", "limpieza-facial-medica": "FAC", "microagujas": "MICR",
    "cicatrices-de-acne": "ACNE", "cuperosis-y-rojeces": "CUP", "hiperhidrosis": "HIPE",
    "aranitas-vasculares": "ARA", "varices": "VAR", "eco-doppler-venoso": "ECO",
}
_ENLACE = re.compile(r'(https://wa\.me/' + NUMERO + r'\?text=)([^"\'\s<>&]+)')
_YA = re.compile(r'(%20|\+)?(\(|%28)ref\.(%20|\+)[A-Z0-9-]+(\)|%29)')
QUITAR = re.compile(r'%20\(ref\.%20[A-Z0-9-]+\)')   # lo usa huella() de build.py


def _script(c):
    return ('<script>window.SH_REF="%s";(function(){var R=" (ref. %s)";function f(a){var h=a.getAttribute("href")||"";'
            'if(!/^https:\\/\\/wa\\.me\\/\\d/.test(h)||/(\\(|%%28)ref\\./.test(h))return;var e=encodeURIComponent(R);'
            'a.setAttribute("href",/[?&]text=/.test(h)?h.replace(/([?&]text=[^&]*)/,"$1"+e):h+(h.indexOf("?")>-1?"&":"?")+"text="+e.slice(3));}'
            'function k(ev){var a=ev.target&&ev.target.closest?ev.target.closest("a[href]"):null;if(a)f(a);}'
            'document.addEventListener("click",k,true);document.addEventListener("auxclick",k,true);})();</script>' % (c, c))


def codigo(rel, madres):
    slug = rel[:-5]
    if slug.startswith("blog/"):
        s = slug[5:]
        if s == "index":
            return "SH-BLOG"
        t = TEMAS.get(madres.get(s, ""), "")
        return ("SH-" + t + "-BLOG") if t and len(t) <= 4 else "SH-BLOG"
    return "SH-" + TEMAS.get(slug, "WEB")


def poner(aqui, madres, excluir=("equipo.html", "cotizador.html")):
    usados = {}
    for raiz, dirs, archivos in os.walk(aqui):
        dirs[:] = [d for d in dirs if not d.startswith((".", "_")) and d not in ("assets", "fotos")]
        for n in archivos:
            if not n.endswith(".html"):
                continue
            ruta = os.path.join(raiz, n)
            rel = os.path.relpath(ruta, aqui).replace(os.sep, "/")
            if rel in excluir:
                continue
            txt = open(ruta, encoding="utf-8").read()
            if "wa.me/" + NUMERO not in txt and "data-wa=" not in txt:
                continue
            if 'http-equiv="refresh"' in txt[:3000]:
                continue
            c = codigo(rel, madres)
            suf = "%20(ref.%20" + c + ")"
            nuevo = _ENLACE.sub(lambda m: m.group(0) if _YA.search(m.group(2)) else m.group(1) + m.group(2) + suf, txt)
            if "</body>" in nuevo and 'window.SH_REF="' not in nuevo:
                nuevo = nuevo.replace("</body>", _script(c) + "\n</body>", 1)
            if nuevo != txt:
                open(ruta, "w", encoding="utf-8").write(nuevo)
            usados.setdefault(c, []).append(rel)
    return usados
