# -*- coding: utf-8 -*-
# The Skin Haus · blog. Lee los artículos de _agencia/articulos/<slug>.html (cabecera JSON + cuerpo)
# y genera blog/<slug>.html (dirección /blog/<slug>) y blog/index.html (dirección /blog/).
# Lo usa build.py; no se corre solo.
import os, re, json, glob

AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETA = os.path.join(AQUI, "_agencia", "articulos")
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
B = {}          # funciones y datos de build.py (pagina, tarjetas, cierre, faq, ...) → configurar()
_cache = None
FUSIONADOS = []  # 30-nov-2026: artículos con "estado": "fusionado" → página de redirección a "fusionado_en"


def configurar(ctx):
    B.update(ctx)


def fecha(iso):
    a, m, d = iso.split("-")
    return "%d de %s de %s" % (int(d), MESES[int(m) - 1], a)


def cargar():
    """Artículos publicados, del más nuevo al más viejo."""
    global _cache
    if _cache is not None:
        return _cache
    arts = []
    for ruta in sorted(glob.glob(os.path.join(CARPETA, "*.html"))):
        txt = open(ruta, encoding="utf-8").read()
        m = re.match(r"\s*<!--(.*?)-->", txt, re.S)
        if not m:
            print("  ! sin cabecera:", os.path.basename(ruta)); continue
        try:
            a = json.loads(m.group(1))
        except ValueError as e:
            print("  ! cabecera inválida:", os.path.basename(ruta), e); continue
        if a.get("estado") == "fusionado" and a.get("fusionado_en"):
            a.setdefault("slug", os.path.basename(ruta)[:-5])
            FUSIONADOS.append(a)
            continue
        if a.get("estado") != "publicado":
            continue
        cuerpo = re.sub(r"<!--.*?-->", "", txt[m.end():], flags=re.S).strip()
        cuerpo = re.sub(r'href="(?!https?:|#|mailto:|tel:)/?([^"]*?)\.html', r'href="\1', cuerpo)   # enlaces internos limpios
        a["cuerpo"] = cuerpo
        a.setdefault("slug", os.path.basename(ruta)[:-5])
        a.setdefault("actualizado", a.get("publicado"))
        a.setdefault("tratamientos", [])
        a["faq"] = [tuple(x) for x in a.get("faq", [])]
        a["palabras"] = len(re.sub("<[^>]+>", " ", cuerpo).split())
        arts.append(a)
    arts.sort(key=lambda a: (a.get("publicado", ""), a["slug"]), reverse=True)
    _cache = arts
    return arts


# 30-nov-2026 (ronda 2 SEO): PÁGINA MADRE. Cada artículo pertenece a UNA página que vende en Pereira (su "madre"):
# la cabecera trae "madre": "<slug de servicio>"; si no la trae, es el primer tratamiento; si no hay, medicina-estetica.
# La madre muestra la lista completa de sus artículos (lecturas) y cada artículo enlaza de vuelta a su madre.
MADRE_GENERAL = "medicina-estetica"
NOMBRE_MADRE = {"toxina-botulinica": "Toxina botulínica en Pereira",   # 31-dic-2026 (T50): sin la marca
                "medicina-estetica": "Medicina estética en Pereira"}


def madre(a):
    return a.get("madre") or (a["tratamientos"][0] if a["tratamientos"] else MADRE_GENERAL)


def nombre_madre(slug):
    return NOMBRE_MADRE.get(slug) or "%s en Pereira" % B["NOMBRE_DE"].get(slug, "Medicina estética")


def foto_de(a):
    if a.get("foto"):
        return a["foto"]
    trat = {t["slug"]: t for t in B["ESTETICA"] + B["BUSQUEDAS"]}
    for s in a["tratamientos"]:
        if s in trat:
            return B["foto_trat"](trat[s])       # 27-oct-2026: foto propia del tratamiento si existe
    return "piel"


def tarjeta(a):
    return ('<a class="tblog rev" href="blog/%s"><div class="tblog-foto"><img src="%s" alt="" loading="lazy"></div>'
            '<div class="tblog-txt"><span class="que">%s</span><h3>%s</h3><p>%s</p><span class="ver">Leer %s</span></div></a>') % (
        a["slug"], B["foto"](foto_de(a)), a.get("ceja", "Blog"), a["title"], a.get("intro", ""), B["FL"])


def rejilla(lista):
    return '<div class="rejilla-blog">%s</div>' % "".join(tarjeta(a) for a in lista)


def del_blog(ceja="Del blog", titulo="Para leer <em>antes de tu cita.</em>"):
    arts = cargar()[:3]
    if not arts:
        return ""
    return '''<section class="bloque"><div class="caja">
  <div class="centro"><p class="ceja rev">%s</p><h2 class="rev" style="margin-top:22px">%s</h2></div>
  %s
  <p class="centro rev" style="margin-top:44px"><a class="enlace" href="blog/">Ver todo el blog %s</a></p>
</div></section>''' % (ceja, titulo, rejilla(arts), B["CIRC"])


def lecturas(slug):
    arts = [a for a in cargar() if slug in a["tratamientos"]][:3]
    hijos = [a for a in cargar() if madre(a) == slug]
    if not arts and not hijos:
        return ""
    # 30-nov-2026: la página que vende es la página madre de sus artículos: debajo de las 3 tarjetas, la lista completa
    lista = ""
    if hijos:
        lista = '\n  <p class="busquedas rev"><span>Todo lo que hemos escrito sobre %s (%d):</span> %s</p>' % (
            B["NOMBRE_DE"].get(slug, "este tratamiento").lower() if slug != "toxina-botulinica" else "la toxina botulínica", len(hijos),
            " · ".join('<a href="blog/%s">%s</a>' % (a["slug"], a["title"]) for a in hijos))
    return '''<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Del blog</p><h2 class="rev" style="margin-top:22px">Para leer <em>antes de tu cita.</em></h2></div>
  %s%s
</div></section>''' % (rejilla(arts or hijos[:3]), lista)


def para_sitemap():
    arts = cargar()
    filas = [("blog/%s" % a["slug"], a["actualizado"]) for a in arts]
    if arts:
        filas.insert(0, ("blog/", max(a["actualizado"] for a in arts)))
    return filas


def articulo(a, todos):
    url = "%s/blog/%s" % (B["DOMINIO"], a["slug"])
    minutos = max(3, round(a["palabras"] / 200))
    trat = {t["slug"]: t for t in B["TODOS"] + B["BUSQUEDAS"]}       # 30-nov-2026: también lo vascular
    rel = [trat[s] for s in a["tratamientos"] if s in trat][:3]
    m = madre(a)
    otros = [x for x in todos if x["slug"] != a["slug"]][:3]
    faq_html = ""
    if a["faq"]:
        faq_html = '''<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Preguntas frecuentes</p><h2 class="rev" style="margin-top:22px">Lo que también <em>se pregunta.</em></h2></div>
  %s
</div></section>''' % B["faq"](a["faq"])
    rel_html = ""
    if rel:
        rel_html = '''<section class="bloque" style="padding-top:0"><div class="isla" style="padding:clamp(70px,9vw,120px) 0"><div class="caja">
  <div class="centro"><p class="ceja rev">Tratamientos relacionados</p></div>%s
</div></div></section>''' % B["tarjetas"](rel)
    otros_html = ""
    if otros:
        otros_html = '''<section class="bloque" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">Sigue leyendo</p></div>%s
</div></section>''' % rejilla(otros)
    msg_blog = "Hola, leí «%s» en el blog de la web y quiero agendar una valoración en The Skin Haus." % a["title"]
    # 9-nov-2026 (ventas, tanda 1): bloque de valoración después del segundo H2 (antes del tercero), con WhatsApp
    # que nombra el artículo. Así todos los artículos tienen una invitación dentro del texto.
    nota = '''<aside class="nota-cita"><p class="ceja">Valoración médica</p>
<p>¿Quieres saber si esto aplica para ti? Escríbenos y lo revisamos en tu valoración.</p>
<div class="acciones">%s%s</div></aside>''' % (
        B["boton_wa"]("Hola, leí «%s» y quiero saber si aplica para mí." % a["title"], "blog-medio", "Pregúntanos por WhatsApp"),
        B["por_formulario"]("blog-medio"))
    # 9-nov-2026 (ronda 2): los artículos de duración (cuánto dura, cuánto rinde, cuándo volver) enlazan la calculadora
    # permanente /cuando-repetir. Va en la plantilla, al final del texto: el cuerpo del artículo no se toca.
    calc = ""
    if re.search(r"cuanto-dura|cuanto-rinde|cuando-volver", a["slug"]) and set(a["tratamientos"]) & set(B["CON_CALCULADORA"]):
        calc = '''\n<aside class="nota-cita"><p class="ceja">Calculadora</p>
<p>¿Ya te lo aplicaste? Pon la fecha de tu última aplicación y mira cuándo te toca repetir. Sirve también si tienes un evento.</p>
<div class="acciones"><a class="enlace" href="%s" data-ev="clic_calculadora" data-destino="%s">Calcular mi fecha %s</a></div></aside>''' % (
            B["calculadora"].SLUG, B["calculadora"].SLUG, B["CIRC"])
    h2s = [m.start() for m in re.finditer(r"<h2[\s>]", a["cuerpo"])]
    texto = a["cuerpo"][:h2s[2]] + nota + "\n" + a["cuerpo"][h2s[2]:] if len(h2s) >= 3 else a["cuerpo"] + "\n" + nota
    interes = next((s for s in a["tratamientos"] if s in B["NOMBRE_DE"]), None)
    cuerpo = '''<section class="bloque art-cab"><div class="aura a1"></div><div class="caja sobre">
  <nav class="migas rev" aria-label="Migas"><a href="">Inicio</a><span>/</span><a href="blog/">Blog</a><span>/</span><span>%s</span></nav>
  <p class="ceja rev">%s</p>
  <h1 class="rev">%s</h1>
  <p class="sub rev">%s</p>
  <p class="art-meta rev">Equipo médico The Skin Haus · Actualizado el %s · %d min de lectura</p>
  <p class="art-meta rev" style="margin-top:12px">Guía: <a class="subrayado" href="%s">%s</a></p>
</div></section>
<section class="bloque" style="padding-top:0"><div class="caja"><div class="art-foto rev">%s</div></div></section>
<section class="bloque" style="padding-top:0"><div class="caja"><article class="lectura">
%s%s
<p class="aviso">Este contenido es informativo y no reemplaza una valoración médica. Los resultados varían en cada persona.</p>
</article></div></section>
%s
%s
%s
%s''' % (a.get("ceja", "Blog"), a.get("ceja", "Blog"), a.get("h1", a["title"]), a.get("intro", ""), fecha(a["actualizado"]), minutos, m, nombre_madre(m),
         B["img"](foto_de(a), a["title"], B["SIZES_ART"], ' fetchpriority="high"'), texto, calc, faq_html,
         B["cierre"]("Conversemos sobre lo que <em>quieres cuidar.</em>", msg=msg_blog, wa_primero=True), rel_html, otros_html)
    imagen = "%s/%s" % (B["DOMINIO"], B["foto_jpg"](foto_de(a)))
    ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["descripcion"],
           "datePublished": a["publicado"], "dateModified": a["actualizado"], "inLanguage": "es-CO",
           "image": imagen, "mainEntityOfPage": url, "url": url,
           "author": {"@type": "Organization", "name": "Equipo médico The Skin Haus", "url": B["DOMINIO"] + "/nosotros"},
           "publisher": {"@id": B["DOMINIO"] + "/#clinica"},
           "isPartOf": {"@type": "WebPage", "@id": "%s/%s" % (B["DOMINIO"], m), "name": nombre_madre(m)}, "about": [{"@type": "MedicalProcedure", "name": t["nombre"]} for t in rel]},
          B["CLINICA_LD"],
          B["migas_ld"]([("Inicio", ""), ("Blog", "blog/"), (a["title"], "blog/" + a["slug"])])]
    if a["faq"]:
        ld.append(B["faq_ld"](a["faq"]))
    t = a["title"]
    titulo = t + " · The Skin Haus" if len(t) + 16 <= 62 else t
    B["pagina"]("blog/" + a["slug"], titulo, a["descripcion"], cuerpo, activo="blog/", jsonld=ld, imagen=foto_de(a), precarga_sizes=B["SIZES_ART"], tipo="article", wa_msg=msg_blog, interes=interes)


def grupos(arts):
    """30-nov-2026: artículos agrupados por página madre. Primero lo general (antes de decidir), luego por tamaño."""
    g = {}
    for a in arts:
        g.setdefault(madre(a), []).append(a)
    orden = sorted(g, key=lambda k: (k != MADRE_GENERAL, -len(g[k]), k))
    return [(k, g[k]) for k in orden]


def indice(arts):
    msg = "Hola, vengo del blog de la web y quiero agendar mi valoración."
    # 30-nov-2026 (ronda 2 SEO): el blog se ordena por página madre. Cada grupo lleva el enlace a la página que vende
    # en Pereira, así quien llega por una búsqueda nacional ve dónde se hace eso aquí.
    gs = grupos(arts)
    temas = '<p class="busquedas rev"><span>Temas:</span> %s</p>' % " · ".join(
        '<a href="blog/#%s">%s</a>' % (k, nombre_madre(k).replace(" en Pereira", "")) for k, _ in gs)
    secciones = "".join('''
<section class="bloque" id="%s" style="padding-top:0"><div class="caja">
  <div class="centro"><p class="ceja rev">%d %s</p><h2 class="rev" style="margin-top:22px">%s</h2>
  <p class="rev" style="margin-top:18px"><a class="enlace" href="%s">%s %s</a></p></div>
  %s
</div></section>''' % (k, len(lista), "artículo" if len(lista) == 1 else "artículos",
                    "Antes de <em>decidir.</em>" if k == MADRE_GENERAL else nombre_madre(k).replace(" en Pereira", " <em>en Pereira.</em>"),
                    k, "Ver medicina estética en Pereira" if k == MADRE_GENERAL else "Ver " + nombre_madre(k), B["CIRC"], rejilla(lista))
        for k, lista in gs)
    cuerpo = '''<section class="bloque art-cab"><div class="aura a1"></div><div class="caja sobre centro">
  <h1 class="ceja rev">Blog de medicina estética en Pereira</h1>
  <p class="titular-vivo h1v" style="margin:26px 0 24px">%s</p>
  <p class="sub rev">Respuestas claras a lo que más se pregunta antes de un tratamiento: cuánto dura, cuánto vale, si se nota y en quién confiar. Escritas por el equipo médico de The Skin Haus.</p>
  %s
</div></section>
%s
%s''' % (B["palabras"]("Lo que conviene saber <em>antes de tu cita.</em>"), temas if arts else "",
         secciones if arts else '<section class="bloque"><div class="caja"><p class="centro sub">Muy pronto, los primeros artículos.</p></div></section>', B["cierre"](msg=msg))
    ld = [B["CLINICA_LD"], {"@context": "https://schema.org", "@type": "Blog", "name": "Blog de The Skin Haus",
                            "url": B["DOMINIO"] + "/blog/", "inLanguage": "es-CO",
                            "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": "%s/blog/%s" % (B["DOMINIO"], a["slug"]),
                                          "datePublished": a["publicado"]} for a in arts]},
          B["migas_ld"]([("Inicio", ""), ("Blog", "blog/")])]
    B["pagina"]("blog/index", "Blog de medicina estética en Pereira · The Skin Haus",
                "Respuestas claras sobre bótox, ácido hialurónico, manchas y cuidado de la piel, escritas por el equipo médico de The Skin Haus en Pereira.",
                cuerpo, activo="blog/", jsonld=ld, imagen="piel", wa_msg=msg)


def redireccion(a):
    """30-nov-2026: página de un artículo fusionado. Misma técnica que /resena: meta refresh + canonical al artículo
    que se quedó con su contenido (Google lo trata como redirección permanente). No va en el sitemap ni en el blog."""
    destino = "%s/%s" % (B["DOMINIO"], a["fusionado_en"].strip("/"))
    html = '''<!doctype html>
<html lang="es-CO"><head><meta charset="utf-8">
<title>Este artículo se unió a otro · The Skin Haus</title>
<link rel="canonical" href="%s">
<meta http-equiv="refresh" content="0;url=%s">
</head><body><p>Este artículo ahora está aquí: <a href="%s">%s</a></p></body></html>
''' % (destino, destino, destino, destino)
    with open(os.path.join(AQUI, "blog", a["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(html)


def generar():
    arts = cargar()
    os.makedirs(os.path.join(AQUI, "blog"), exist_ok=True)
    vivos = {a["slug"] + ".html" for a in arts + FUSIONADOS} | {"index.html"}
    for viejo in os.listdir(os.path.join(AQUI, "blog")):       # si un artículo vuelve a borrador, su página se quita
        if viejo.endswith(".html") and viejo not in vivos:
            os.remove(os.path.join(AQUI, "blog", viejo))
    for a in arts:
        articulo(a, arts)
    for a in FUSIONADOS:
        redireccion(a)
    indice(arts)
    return len(arts)
