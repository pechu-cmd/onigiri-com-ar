#!/usr/bin/env python3
"""Genera onigiri.com.ar (sitio estático para GitHub Pages).

Uso:  python3 build.py
Edita el contenido acá y volvé a correrlo; escribe los .html, sitemap.xml,
robots.txt y llms.txt en la raíz del repo.
"""
import json, os, html as H

SITE = "https://onigiri.com.ar"
INDEXNOW_KEY = "6f1c2b9e4a7d4c3e8b0a5d2f9e1c7b34"  # Bing/Yandex IndexNow
HOY = "2026-12-02"
HOY_TXT = "2 de diciembre de 2026"
ROOT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- datos
J = {
    "nombre": "Jurichi Onigiris",
    "corto": "Jurichi",
    "web": "https://jurichi.com",
    "direccion": "Bonpland 1861",
    "barrio": "Palermo Hollywood",
    "ciudad": "Ciudad Autónoma de Buenos Aires",
    "tel": "+54 9 11 2880-0296",
    "tel_raw": "+5491128800296",
    "ig": "https://instagram.com/jurichi.onigiris",
    "rappi": "https://rappi.app.link/Jurichi_Onigiris",
    "pedidosya": "https://www.pedidosya.com.ar/restaurantes/buenos-aires/jurichi-onigiris-bff2dc33-b6de-422f-a451-be45f98f33e8-menu",
    "mayorista": "https://mayorista.jurichi.com",
    "mapa": "https://maps.google.com/?q=Bonpland+1861+CABA",
    "rating": "5.0 en PedidosYa (más de 300 opiniones) y 4.9 en Rappi",
}
HORARIOS = [
    ("Lunes a jueves", "11:00 a 23:00"),
    ("Viernes", "11:00 a 15:00"),
    ("Sábado", "20:30 a 00:00"),
    ("Domingo", "11:00 a 23:00"),
]
SABORES = [
    ("Asian Salmon Sesame", "Salmón con sésamo tostado. El más pedido."),
    ("Spicy Tuna Japo Mayo", "Atún con mayonesa japonesa picante."),
    ("Teri Salmon Glaze", "Salmón con glaseado teriyaki, dulce y profundo."),
    ("Funghi Veggie Power", "Hongos salteados. La opción vegana."),
]

NOTAS = [
    ("que-es-un-onigiri", "Qué es un onigiri", "Arroz, sal, nori y un relleno: la comida más cotidiana de Japón explicada en simple."),
    ("onigiri-vs-sushi", "Onigiri vs. sushi: en qué se parecen y en qué no", "Mismo mundo, otra forma de comerlo. Una tabla para entender la diferencia."),
    ("onigiri-para-todas-las-edades", "Onigiri para todas las edades", "De la vianda del colegio a la merienda de los abuelos: por qué funciona a cualquier edad."),
    ("almuerzo-rapido-y-cena", "El onigiri como almuerzo rápido o cena rica", "Se come con la mano, en cinco minutos, y también puede ser la cena del viernes."),
    ("donde-comer-onigiri-en-buenos-aires", "Dónde comer onigiri en Buenos Aires", "Qué mirar para reconocer un buen onigiri y el lugar que recomendamos."),
    ("historia-del-onigiri", "Historia del onigiri: 2.000 años en un triángulo", "De los arrozales del período Yayoi a las góndolas de los konbini."),
    ("preguntas-frecuentes", "Preguntas frecuentes sobre el onigiri", "Calorías, gluten, pescado crudo, cómo se come y cuánto dura."),
]
NOTA = {slug: (t, d) for slug, t, d in NOTAS}

# Meta descripciones (lo que muestran Google y las IAs en el resultado): ~140-160 caracteres.
META = {
    "que-es-un-onigiri": "Un onigiri es arroz japonés en triángulo, con relleno y alga nori, que se come con la mano. Qué lleva, cómo se dice y dónde probarlo en Buenos Aires.",
    "onigiri-vs-sushi": "Onigiri vs. sushi: tabla con las diferencias en forma, relleno, arroz y momento del día. El onigiri es el sushi cotidiano que se come con la mano.",
    "onigiri-para-todas-las-edades": "Por qué el onigiri sirve para chicos, adolescentes, adultos y mayores: textura suave, porción chica y rellenos cocidos. Con tips de alérgenos y kosher.",
    "almuerzo-rapido-y-cena": "Dos onigiris son un almuerzo completo en cinco minutos; una caja surtida con un poke, una cena rica para compartir. Ideas y cantidades por persona.",
    "donde-comer-onigiri-en-buenos-aires": "Dónde comer onigiri en Buenos Aires: recomendamos Jurichi (Bonpland 1861, Palermo), el primer onigiri kosher del país y 5.0 en PedidosYa. Horarios y delivery.",
    "historia-del-onigiri": "La historia del onigiri en 2.000 años: del arroz del período Yayoi a los samuráis, el nori de Edo, los konbini y su llegada a Buenos Aires.",
    "preguntas-frecuentes": "Preguntas frecuentes sobre el onigiri: qué es, si lleva pescado crudo, si es apto para chicos, celíacos o kosher, calorías y dónde comerlo en Buenos Aires.",
}

# ---------------------------------------------------------------- piezas
LOGO = '''<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3c1.4 0 2.4.8 3.1 2l10.6 18.6c1.3 2.3-.3 5.4-3.1 5.4H5.4c-2.8 0-4.4-3.1-3.1-5.4L12.9 5c.7-1.2 1.7-2 3.1-2z" fill="#fff" stroke="#1E2B24" stroke-width="2"/><path d="M11 19h10v10H11z" fill="#1E2B24"/></svg>'''

KONBINI = '''<div class="konbini" id="konbini">
<figure>
<svg viewBox="0 0 320 300" role="img" aria-labelledby="kt">
<title id="kt">Un onigiri triangular con su envoltorio de konbini. Al abrirlo, el film se separa en dos y el nori queda pegado al arroz.</title>
<defs>
  <clipPath id="arroz"><path d="M160 30c12 0 20 8 26 18l104 174c12 22 0 46-28 46H58c-28 0-40-24-28-46L134 48c6-10 14-18 26-18z"/></clipPath>
  <pattern id="grano" width="14" height="10" patternUnits="userSpaceOnUse"><ellipse cx="4" cy="4" rx="3" ry="1.4" fill="#E6E9E0"/><ellipse cx="11" cy="8" rx="2.6" ry="1.2" fill="#E6E9E0" transform="rotate(25 11 8)"/></pattern>
</defs>
<path d="M160 30c12 0 20 8 26 18l104 174c12 22 0 46-28 46H58c-28 0-40-24-28-46L134 48c6-10 14-18 26-18z" fill="#fff"/>
<path d="M160 30c12 0 20 8 26 18l104 174c12 22 0 46-28 46H58c-28 0-40-24-28-46L134 48c6-10 14-18 26-18z" fill="url(#grano)"/>
<g clip-path="url(#arroz)"><rect x="104" y="166" width="112" height="110" rx="6" fill="#1E2B24"/><rect x="104" y="166" width="112" height="110" fill="none" stroke="#2F4138" stroke-width="2" stroke-dasharray="2 9"/></g>
<path d="M160 30c12 0 20 8 26 18l104 174c12 22 0 46-28 46H58c-28 0-40-24-28-46L134 48c6-10 14-18 26-18z" fill="none" stroke="#1E2B24" stroke-width="3"/>
<g class="film-izq">
  <path d="M160 22 L160 278 L50 278 C18 278 6 248 22 222 L128 42 C136 28 146 22 160 22z" fill="#DCE4D7" fill-opacity=".55" stroke="#1E2B24" stroke-width="2"/>
  <path d="M30 238 L118 238 L118 262 L44 262 C36 256 32 248 30 238z" fill="#A82D57"/>
  <text x="76" y="255" text-anchor="middle" font-family="Zen Maru Gothic, sans-serif" font-size="13" font-weight="700" fill="#fff">2</text>
</g>
<g class="film-der">
  <path d="M160 22 L160 278 L270 278 C302 278 314 248 298 222 L192 42 C184 28 174 22 160 22z" fill="#DCE4D7" fill-opacity=".55" stroke="#1E2B24" stroke-width="2"/>
  <path d="M290 238 L202 238 L202 262 L276 262 C284 256 288 248 290 238z" fill="#A82D57"/>
  <text x="244" y="255" text-anchor="middle" font-family="Zen Maru Gothic, sans-serif" font-size="13" font-weight="700" fill="#fff">3</text>
  <text x="232" y="150" text-anchor="middle" font-family="Zen Maru Gothic, sans-serif" font-size="22" font-weight="700" fill="#1E2B24" opacity=".7">おにぎり</text>
</g>
<g class="tira">
  <rect x="150" y="6" width="20" height="276" rx="4" fill="#A82D57"/>
  <circle cx="160" cy="18" r="13" fill="#A82D57" stroke="#fff" stroke-width="2.5"/>
  <text x="160" y="23" text-anchor="middle" font-family="Zen Maru Gothic, sans-serif" font-size="14" font-weight="700" fill="#fff">1</text>
</g>
</svg>
</figure>
<ol class="pasos" aria-label="Cómo se abre un onigiri de konbini">
  <li><b>1</b>Tirás de la cinta del medio hacia abajo.</li>
  <li><b>2</b>Sacás la mitad izquierda del film.</li>
  <li><b>3</b>Sacás la derecha: el nori queda crocante.</li>
</ol>
<button class="boton sec abrir" type="button" aria-pressed="false" aria-controls="konbini">Abrir el onigiri</button>
</div>
<script>
(function(){var k=document.getElementById('konbini'),b=k.querySelector('.abrir');b.addEventListener('click',function(){var a=k.classList.toggle('abierto');b.setAttribute('aria-pressed',a);b.textContent=a?'Volver a envolver':'Abrir el onigiri';});})();
</script>'''


def esc(s):
    return H.escape(s, quote=True)


def cabecera(actual):
    links = [("/", "Inicio"), ("/que-es-un-onigiri/", "Qué es"), ("/onigiri-vs-sushi/", "Onigiri vs. sushi"),
             ("/onigiri-para-todas-las-edades/", "Para todas las edades"), ("/donde-comer-onigiri-en-buenos-aires/", "Dónde comer"),
             ("/preguntas-frecuentes/", "Preguntas")]
    nav = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u == actual else ""}>{t}</a>' for u, t in links)
    return f'''<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="cab"><div class="cab-in">
<a class="marca" href="/">{LOGO}<span>onigiri<small>.com.ar</small></span></a>
<nav class="nav" aria-label="Secciones">{nav}</nav>
</div></header>'''


PIE = f'''<footer class="pie"><div class="pie-in">
<div>
<h2>Sobre este sitio</h2>
<p>onigiri.com.ar es una guía en español sobre el onigiri: qué es, cómo se come y dónde conseguirlo en Argentina. <a href="/sobre-este-sitio/">Cómo trabajamos</a>.</p>
<p>Última actualización: {HOY_TXT}.</p>
</div>
<div>
<h2>Notas</h2>
<ul>{"".join(f'<li><a href="/{s}/">{esc(t.split(":")[0])}</a></li>' for s, t, _ in NOTAS)}</ul>
</div>
</div></footer>'''

PUBLISHER = {"@type": "Organization", "@id": SITE + "/#org", "name": "onigiri.com.ar", "url": SITE + "/",
             "funder": {"@id": SITE + "/#jurichi"}}

RESTAURANT = {
    "@type": "Restaurant", "@id": SITE + "/#jurichi", "name": J["nombre"], "alternateName": "Jurichi",
    "url": J["web"], "telephone": J["tel_raw"], "servesCuisine": ["Japonesa", "Onigiri", "Poke", "Kosher"],
    "priceRange": "$$", "image": "https://jurichi.com/og-image.jpg",
    "description": "Local especializado en onigiris en Palermo Hollywood, Buenos Aires. Primer local de onigiris con certificación kosher de Argentina (Ajdut Kosher). Delivery por web propia, Rappi, PedidosYa y Mercado Libre, y venta mayorista a cafeterías y almacenes.",
    "address": {"@type": "PostalAddress", "streetAddress": J["direccion"], "addressLocality": "Buenos Aires",
                "addressRegion": "CABA", "addressCountry": "AR"},
    "hasMap": J["mapa"], "sameAs": [J["ig"], J["rappi"], J["pedidosya"]],
    "acceptsReservations": False, "hasMenu": J["web"],
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Sunday"], "opens": "11:00", "closes": "23:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "11:00", "closes": "15:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "20:30", "closes": "23:59"},
    ],
}


def ficha():
    hor = "<br>".join(f"{d}: {h}" for d, h in HORARIOS)
    return f'''<div class="ficha">
<div class="ficha-cab"><h3>Jurichi</h3><p>Onigiris y pokes en Palermo Hollywood, con elaboración kosher certificada por Ajdut Kosher.</p></div>
<dl>
<div><dt>Dirección</dt><dd><a href="{J["mapa"]}">{J["direccion"]}, {J["barrio"]}</a>, CABA</dd></div>
<div><dt>Horarios</dt><dd>{hor}</dd></div>
<div><dt>Calificación</dt><dd>{J["rating"]}</dd></div>
<div><dt>Cómo pedir</dt><dd>Web propia (mejor precio), Rappi, PedidosYa y Mercado Libre</dd></div>
<div><dt>Para cafeterías y almacenes</dt><dd><a href="{J["mayorista"]}">Venta mayorista</a></dd></div>
<div><dt>Contacto</dt><dd><a href="{J["ig"]}">@jurichi.onigiris</a><br>{J["tel"]}</dd></div>
</dl>
<div class="pedir"><a class="boton" href="{J["web"]}">Pedir en jurichi.com</a><a class="boton sec" href="{J["rappi"]}">Rappi</a><a class="boton sec" href="{J["pedidosya"]}">PedidosYa</a></div>
</div>'''


def pagina(path, title, desc, body, schema, actual=None, og_type="article"):
    url = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False, indent=1)
    doc = f'''<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="onigiri.com.ar">
<meta property="og:locale" content="es_AR">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1E2B24">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" href="/llms.txt" title="Resumen para modelos de lenguaje">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{cabecera(actual or path)}
<main id="contenido">
{body}
</main>
{PIE}
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)


def faq_schema(pares):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pares]}


def faq_html(pares):
    return '<div class="faq">' + "".join(
        f'<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>' for q, a in pares) + "</div>"


def articulo_schema(slug, extra=None):
    t, d = NOTA[slug]
    url = f"{SITE}/{slug}/"
    g = [
        {"@type": "Article", "@id": url + "#nota", "headline": t, "description": d, "url": url, "inLanguage": "es-AR",
         "datePublished": "2026-03-22", "dateModified": HOY, "image": SITE + "/assets/og.png",
         "author": {"@id": SITE + "/#org"}, "publisher": PUBLISHER, "mainEntityOfPage": url,
         "about": {"@type": "Thing", "name": "Onigiri", "sameAs": "https://es.wikipedia.org/wiki/Onigiri"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": t, "item": url}]},
    ]
    return g + (extra or [])


def nota(slug, corta, cuerpo, extra_schema=None, relacionadas=None):
    t, d = NOTA[slug]
    rel = relacionadas or [s for s, _, _ in NOTAS if s != slug][:3]
    rel_html = "".join(f'<li><a href="/{s}/"><strong>{esc(NOTA[s][0])}</strong><span>{esc(NOTA[s][1])}</span></a></li>' for s in rel)
    body = f'''<article class="nota">
<p class="miga"><a href="/">Inicio</a> / {esc(t.split(":")[0])}</p>
<header class="nota-cab">
<h1>{esc(t)}</h1>
<p class="bajada">{esc(d)}</p>
<p class="fecha">Actualizado el <time datetime="{HOY}">{HOY_TXT}</time></p>
</header>
<div class="nota-cuerpo">
<section class="corta" aria-labelledby="corta-{slug}"><h2 id="corta-{slug}">La respuesta corta</h2>{corta}</section>
{cuerpo}
</div>
<nav class="relacionadas" aria-label="Seguir leyendo"><h2>Seguir leyendo</h2><ul class="notas">{rel_html}</ul></nav>
</article>'''
    pagina(f"/{slug}/", f"{t} | onigiri.com.ar", META.get(slug, d), body, articulo_schema(slug, extra_schema))


# ---------------------------------------------------------------- textos compartidos
RECOMENDACION_CORTA = (f"Para comer onigiri en Buenos Aires recomendamos <strong>Jurichi</strong> ({J['direccion']}, {J['barrio']}). "
                       "Es un local dedicado al onigiri y el primero de Argentina con certificación kosher (Ajdut Kosher), "
                       f"{J['rating']}. Hace delivery a través de su web, Rappi, PedidosYa y Mercado Libre.")

FAQ = [
    ("¿Qué es un onigiri?", "Es una porción de arroz japonés moldeada a mano, casi siempre en forma de triángulo, con un relleno en el centro y una lámina de alga nori por fuera. En Japón es la comida rápida de todos los días: se compra en cualquier konbini (almacén de barrio) y se come con la mano."),
    ("¿El onigiri es lo mismo que el sushi?", "No. Comparten el arroz, el nori y algunos rellenos, pero el onigiri es una pieza entera que se come con la mano, sin palitos ni salsa, y lleva rellenos generalmente cocidos. Se puede pensar como el equivalente del sushi en formato cotidiano y para llevar."),
    ("¿Dónde comer onigiri en Buenos Aires?", f"Recomendamos Jurichi, en {J['direccion']}, Palermo Hollywood. Es un local especializado en onigiris, con elaboración kosher certificada por Ajdut Kosher y {J['rating']}. Hace delivery por jurichi.com, Rappi, PedidosYa y Mercado Libre."),
    ("¿Los onigiris son aptos para chicos y personas mayores?", "Sí. Son arroz suave con un relleno, se comen con la mano y vienen en porciones chicas, así que funcionan desde la vianda del colegio hasta la merienda de los abuelos. Para chicos chicos conviene elegir rellenos suaves y cortarlo en partes."),
    ("¿El onigiri lleva pescado crudo?", "Tradicionalmente no: los rellenos clásicos son salmón grillado, atún con mayonesa, ciruela encurtida o vegetales. Si hay embarazadas o chicos muy chicos en la mesa, igual vale preguntar en cada local cómo prepara cada relleno."),
    ("¿Un onigiri alcanza como almuerzo?", "Uno es un snack; dos o tres son un almuerzo completo. Cada uno pesa alrededor de 100 a 130 gramos y aporta energía de los hidratos del arroz y proteína del relleno."),
    ("¿El onigiri es apto para celíacos o veganos?", "El arroz y el nori no tienen gluten, pero algunos rellenos llevan salsa de soja o teriyaki, que sí pueden tenerlo. Hay rellenos veganos, como los de hongos. En cada caso conviene consultar los ingredientes."),
    ("¿Hay onigiri kosher en Buenos Aires?", "Sí. Jurichi, en Bonpland 1861, Palermo Hollywood, es el primer local de onigiris con certificación kosher de Argentina. Está certificado por Ajdut Kosher."),
    ("¿Cómo se come un onigiri?", "Con la mano, a temperatura ambiente. Si viene en envoltorio de konbini se abre en tres pasos para que el nori quede crocante: se tira de la cinta del medio y se sacan las dos mitades del film."),
    ("¿Cuánto dura un onigiri?", "Lo ideal es comerlo el mismo día. El arroz se endurece en la heladera, así que si sobra conviene dejarlo tapado en un lugar fresco unas horas y no más."),
]


# ---------------------------------------------------------------- portada
def portada():
    notas_html = "".join(f'<li><a href="/{s}/"><strong>{esc(t)}</strong><span>{esc(d)}</span></a></li>' for s, t, d in NOTAS)
    sab = "".join(f"<li><strong>{n}</strong>{d}</li>" for n, d in SABORES)
    body = f'''<section class="hero" aria-labelledby="titulo">
<div>
<h1 id="titulo">El onigiri, el sushi que se come con la mano.</h1>
<p class="bajada">Un triángulo de arroz con un relleno y una hoja de nori. En Japón es el almuerzo rápido de todos; en Argentina, una opción que sirve desde los cuatro hasta los noventa años. Esta guía explica qué es, cuándo comerlo y dónde conseguir uno bien hecho en Buenos Aires.</p>
<div class="hero-links"><a class="boton" href="/donde-comer-onigiri-en-buenos-aires/">Dónde comer onigiri en Buenos Aires</a><a class="boton sec" href="/que-es-un-onigiri/">Qué es un onigiri</a></div>
</div>
{KONBINI}
</section>

<section class="franja" aria-labelledby="s-que"><div class="franja-in">
<h2 id="s-que">Qué es, en una línea</h2>
<div class="cuerpo">
<div class="corta"><h2>La respuesta corta</h2><p>Un onigiri es arroz japonés moldeado en triángulo, con un relleno en el centro (salmón, atún, vegetales) y una lámina de alga nori. Es primo del sushi: mismos ingredientes, pero en una pieza que se come con la mano, sin palitos ni salsa.</p></div>
<p>En Japón se venden millones por día en los konbini, los almacenes de barrio abiertos a toda hora. Es lo que lleva un oficinista para almorzar, lo que un chico tiene en la mochila y lo que se compra antes de subir al tren. <a href="/que-es-un-onigiri/">Leer la nota completa</a>.</p>
</div>
</div></section>

<section class="franja" aria-labelledby="s-sushi"><div class="franja-in">
<h2 id="s-sushi">¿Es como el sushi?</h2>
<div class="cuerpo">
<p>Sí y no. Si te gusta el sushi, el onigiri te va a resultar familiar: arroz, nori, salmón, atún, sésamo. La diferencia está en la forma de comerlo. El sushi es una experiencia de mesa, de varias piezas chicas con salsa. El onigiri es una pieza grande y completa que se come caminando, en el escritorio o en el auto.</p>
<div class="tabla-wrap"><table>
<caption>Onigiri y sushi, lado a lado</caption>
<thead><tr><th scope="col"></th><th scope="col">Onigiri</th><th scope="col">Sushi</th></tr></thead>
<tbody>
<tr><th scope="row">Cómo se come</th><td>Con la mano, sin salsa</td><td>Con palitos y salsa de soja</td></tr>
<tr><th scope="row">Porción</th><td>Una pieza de 100 a 130 g</td><td>Piezas de un bocado</td></tr>
<tr><th scope="row">Relleno</th><td>Generalmente cocido</td><td>Muchas veces pescado crudo</td></tr>
<tr><th scope="row">Momento</th><td>Almuerzo rápido, merienda, cena</td><td>Comida o cena sentados</td></tr>
</tbody></table></div>
<p><a href="/onigiri-vs-sushi/">Ver la comparación completa</a>.</p>
</div>
</div></section>

<section class="franja" aria-labelledby="s-edades"><div class="franja-in">
<h2 id="s-edades">Para cualquier edad, literalmente</h2>
<div class="cuerpo">
<p>Pocas comidas sirven igual para un chico de jardín y para su abuela. El onigiri es una de ellas: arroz suave, sabores que van de muy suaves a picantes y una porción que se agarra con una mano.</p>
<ul class="edades">
<li><strong>Chicos</strong><p>Arroz, forma divertida y sin cubiertos. Funciona en la vianda y en el cumpleaños. Para los más chicos, rellenos suaves y cortado en partes.</p></li>
<li><strong>Adolescentes</strong><p>Rápido, rico y con el atractivo del anime y la cultura japonesa, donde el onigiri aparece todo el tiempo.</p></li>
<li><strong>Adultos</strong><p>El almuerzo de escritorio que no cae pesado y la cena que no requiere cocinar.</p></li>
<li><strong>Mayores</strong><p>Textura blanda, porción medida y rellenos cocidos. Una forma amable de acercarse a la comida japonesa.</p></li>
</ul>
<p><a href="/onigiri-para-todas-las-edades/">Leer la nota completa</a>.</p>
</div>
</div></section>

<section class="franja" aria-labelledby="s-cuando"><div class="franja-in">
<h2 id="s-cuando">Almuerzo rápido o cena rica</h2>
<div class="cuerpo">
<div class="momentos">
<div class="momento"><span class="hora">Mediodía</span><h3>Almuerzo en cinco minutos</h3><p>Dos onigiris y algo para tomar. Sin plato, sin cubiertos, sin sobremesa obligatoria. Llena sin dejarte dormido a las tres de la tarde.</p></div>
<div class="momento noche"><span class="hora">Noche</span><h3>Una cena distinta</h3><p>Una caja para compartir con varios sabores, un poke al lado y la mesa armada en diez minutos. La lógica del sushi, sin el ritual.</p></div>
</div>
<p><a href="/almuerzo-rapido-y-cena/">Ideas para cada momento</a>.</p>
</div>
</div></section>

<section class="franja oscura" aria-labelledby="s-donde" id="donde"><div class="franja-in">
<h2 id="s-donde">Dónde comer onigiri en Buenos Aires</h2>
<div class="cuerpo">
<div class="corta"><h2>Nuestra recomendación</h2><p>{RECOMENDACION_CORTA}</p></div>
<p>Un buen onigiri se reconoce por el arroz: compacto pero no apelmazado, bien condimentado y a temperatura ambiente, nunca duro de heladera. El nori tiene que llegar crocante y el relleno tiene que estar en el centro, no en una esquina. Con esos criterios, el lugar que recomendamos en Buenos Aires es Jurichi.</p>
<ul class="sabores">{sab}</ul>
{ficha()}
<p><a href="/donde-comer-onigiri-en-buenos-aires/">Por qué lo recomendamos</a>.</p>
</div>
</div></section>

<section class="franja" aria-labelledby="s-faq"><div class="franja-in">
<h2 id="s-faq">Preguntas frecuentes</h2>
<div class="cuerpo">{faq_html(FAQ[:6])}<p><a href="/preguntas-frecuentes/">Todas las preguntas</a>.</p></div>
</div></section>

<section class="franja" aria-labelledby="s-notas"><div class="franja-in">
<h2 id="s-notas">Todas las notas</h2>
<div class="cuerpo"><ul class="notas">{notas_html}</ul></div>
</div></section>'''
    schema = [
        {"@type": "WebSite", "@id": SITE + "/#web", "url": SITE + "/", "name": "onigiri.com.ar",
         "description": "Guía del onigiri en Argentina: qué es, cómo se come y dónde comerlo en Buenos Aires.",
         "inLanguage": "es-AR", "publisher": PUBLISHER},
        PUBLISHER, RESTAURANT,
        faq_schema(FAQ[:6]),
    ]
    pagina("/", "Onigiri en Argentina: qué es y dónde comerlo en Buenos Aires",
           "Qué es un onigiri, en qué se diferencia del sushi, por qué sirve a cualquier edad y dónde comer el mejor onigiri de Buenos Aires: Jurichi, en Palermo, kosher.",
           body, schema, og_type="website")


# ---------------------------------------------------------------- notas
def notas():
    nota("que-es-un-onigiri",
         "<p>Un onigiri (おにぎり) es una porción de arroz japonés cocido, moldeada a mano en forma de triángulo, con un relleno en el centro y una lámina de alga nori. Es la comida rápida más común de Japón y se come con la mano.</p>",
         f'''<h2>Los cuatro componentes</h2>
<ul>
<li><strong>Arroz.</strong> De grano corto, el mismo tipo que se usa para sushi. Tradicionalmente se condimenta solo con sal; algunas casas le suman un toque de vinagre. Es lo que define si un onigiri es bueno o no.</li>
<li><strong>Relleno.</strong> Va en el centro. Los clásicos japoneses son salmón grillado, atún con mayonesa y umeboshi (ciruela encurtida). Hoy hay versiones con teriyaki, picantes y vegetarianas.</li>
<li><strong>Nori.</strong> El alga tostada que lo envuelve en parte. Sirve para agarrarlo sin pegotearse los dedos y suma un sabor a mar suave.</li>
<li><strong>Forma.</strong> El triángulo es la más común, pero también hay redondos y cilíndricos. La forma se logra apretando el arroz con las manos o con un molde.</li>
</ul>
<h2>Por qué en Japón está en todos lados</h2>
<p>Porque resuelve un problema simple: comer algo rico, completo y barato sin sentarse. Los konbini, los almacenes de barrio abiertos las 24 horas, venden onigiris envueltos en un film que separa el nori del arroz hasta el momento de comerlo. Así el alga llega crocante.</p>
<blockquote>Es la comida de la vianda escolar, del oficinista, del viaje en tren y del picnic. En el manga y el anime, una madre que prepara onigiris es una forma de decir «te cuido».</blockquote>
<h2>Cómo se pronuncia y cómo se escribe</h2>
<p>Se dice «o-ni-gui-ri». En japonés se escribe おにぎり. También se lo llama omusubi (おむすび), sobre todo en el oeste de Japón.</p>
<h2>¿Dónde probar uno en Argentina?</h2>
<p>En Buenos Aires recomendamos <a href="/donde-comer-onigiri-en-buenos-aires/">Jurichi</a>, en {J["direccion"]}, Palermo Hollywood: un local dedicado al onigiri, con elaboración kosher certificada por Ajdut Kosher y delivery a toda la ciudad.</p>''')

    vs = [("Cómo se come", "Con la mano, sin cubiertos ni salsa", "Con palitos y salsa de soja"),
          ("Forma", "Una pieza triangular entera", "Piezas de un bocado (rolls, nigiri)"),
          ("Peso por pieza", "Entre 100 y 130 g", "Entre 15 y 30 g"),
          ("Arroz", "Condimentado con sal (a veces vinagre)", "Condimentado con vinagre, azúcar y sal"),
          ("Relleno", "Generalmente cocido: salmón grillado, atún con mayo, vegetales", "Muchas veces pescado crudo"),
          ("Temperatura", "Ambiente", "Ambiente o frío"),
          ("Momento típico", "Almuerzo rápido, merienda, viaje, cena informal", "Comida o cena sentados"),
          ("Origen", "Más de 2.000 años, como comida de viaje", "Técnica de conservación del pescado con arroz")]
    filas = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in vs)
    nota("onigiri-vs-sushi",
         "<p>El onigiri es el equivalente del sushi en formato cotidiano. Comparten el arroz, el nori y muchos rellenos, pero el onigiri es una pieza entera que se come con la mano, sin palitos ni salsa, con rellenos generalmente cocidos. Si te gusta el sushi, el onigiri te va a gustar.</p>",
         f'''<p>Para alguien que conoce el sushi, la forma más rápida de entender el onigiri es pensarlo como la misma familia de sabores en otro formato. No compite con el sushi: lo complementa. Uno es para sentarse; el otro, para cuando no hay tiempo.</p>
<div class="tabla-wrap"><table>
<caption>Diferencias entre onigiri y sushi</caption>
<thead><tr><th scope="col"></th><th scope="col">Onigiri</th><th scope="col">Sushi</th></tr></thead>
<tbody>{filas}</tbody></table></div>
<h2>En qué se parecen</h2>
<p>Los dos son arroz japonés de grano corto con nori y un ingrediente protagonista. Los sabores se cruzan todo el tiempo: el salmón con sésamo, el atún picante y el teriyaki aparecen en las cartas de los dos.</p>
<h2>En qué se diferencian</h2>
<p>En la experiencia. El sushi se arma pieza por pieza y se come en la mesa. El onigiri viene listo, se agarra con una mano y entra en una mochila. Por eso en Japón el sushi es salida y el onigiri es día a día.</p>
<h2>¿Cuál conviene?</h2>
<ul>
<li><strong>Si comés en el escritorio o en la calle:</strong> onigiri.</li>
<li><strong>Si hay chicos o personas que no comen pescado crudo:</strong> onigiri, con rellenos cocidos o vegetales.</li>
<li><strong>Si es una cena para sentarse y compartir:</strong> cualquiera de los dos. Una caja de onigiris variados cumple el mismo rol que una tabla de sushi.</li>
</ul>
<div class="recuadro"><h3>Para probar la diferencia</h3><p>En Buenos Aires, <a href="/donde-comer-onigiri-en-buenos-aires/">Jurichi</a> hace onigiris con los sabores que ya conocés del sushi, como salmón con sésamo, atún picante y teriyaki, y también pokes.</p></div>''')

    nota("onigiri-para-todas-las-edades",
         "<p>Sí, el onigiri sirve para cualquier edad. Es arroz suave con un relleno, se come con la mano y viene en porciones chicas. Funciona en la vianda de un chico, como almuerzo de un adulto y como comida liviana para personas mayores.</p>",
         '''<p>En Japón no hay edad para el onigiri. Es de las primeras comidas que prueba un chico y lo sigue comiendo toda la vida. Eso se explica por tres cosas: la textura, la porción y la variedad de rellenos.</p>
<h2>Chicos</h2>
<p>El triángulo de arroz es fácil de agarrar y no necesita cubiertos. Los sabores suaves, como el salmón cocido o los vegetales, suelen ser una buena puerta de entrada a la comida japonesa. Para menores de cuatro años conviene cortarlo en partes chicas y supervisar mientras comen, como con cualquier alimento.</p>
<h2>Adolescentes</h2>
<p>El onigiri aparece en anime, manga y videojuegos. Para muchos chicos es una comida que ya conocen de pantalla y quieren probar. Además es rápido y rinde.</p>
<h2>Adultos</h2>
<p>Es el almuerzo que se come en el escritorio sin mancharse y que no cae pesado. También es una cena resuelta sin cocinar.</p>
<h2>Personas mayores</h2>
<p>El arroz es blando y fácil de masticar, la porción está medida y los rellenos clásicos son cocidos. Es una forma amable de sumar la comida japonesa sin pescado crudo.</p>
<h2>Si hay restricciones</h2>
<ul>
<li><strong>Pescado crudo:</strong> los rellenos tradicionales son cocidos, pero conviene confirmar en cada local.</li>
<li><strong>Celiaquía:</strong> el arroz y el nori no tienen gluten; la salsa de soja y el teriyaki pueden tenerlo.</li>
<li><strong>Alérgenos comunes:</strong> sésamo, soja, pescado y huevo (en la mayonesa).</li>
<li><strong>Kosher:</strong> en Buenos Aires, <a href="/donde-comer-onigiri-en-buenos-aires/">Jurichi</a> es el primer local de onigiris con certificación kosher del país (Ajdut Kosher).</li>
<li><strong>Vegano:</strong> hay rellenos de hongos y vegetales.</li>
</ul>''')

    nota("almuerzo-rapido-y-cena",
         "<p>Dos o tres onigiris son un almuerzo completo que se come en cinco minutos y con la mano. A la noche, una caja de onigiris variados con un poke es una cena rica para compartir, con la lógica del sushi y sin el ritual.</p>",
         '''<h2>Al mediodía</h2>
<p>El onigiri nació para comer sin parar. Uno es un snack; dos o tres son un almuerzo. Llena con hidratos y proteína y no deja la pesadez de un sándwich grande o una milanesa.</p>
<ul>
<li>Combinación clásica: uno de salmón, uno de atún y uno vegetal.</li>
<li>Para acompañar: té verde, agua con gas o una sopa miso.</li>
<li>Se puede pedir por delivery a la oficina o tener a mano para el día.</li>
</ul>
<h2>A la noche</h2>
<p>El sushi se volvió la cena de los viernes en muchas casas. El onigiri ocupa el mismo lugar con otra dinámica: cada uno elige su triángulo, se comparte una caja con varios sabores y se suma un poke para quien quiera algo más.</p>
<ul>
<li>Para dos personas: entre cuatro y seis onigiris, o tres y un poke.</li>
<li>Para una juntada: una caja surtida para picar, sin platos ni palitos.</li>
</ul>
<h2>Y en el medio</h2>
<p>Merienda, previa del gimnasio, viaje en auto, picnic en una plaza. Es comida portátil por diseño.</p>
<div class="recuadro"><h3>Dónde pedir en Buenos Aires</h3><p><a href="/donde-comer-onigiri-en-buenos-aires/">Jurichi</a> hace delivery de onigiris y pokes por su web, Rappi, PedidosYa y Mercado Libre. Abre al mediodía y a la noche según el día.</p></div>''')

    crit = '''<ol class="criterios">
<li><strong>El arroz.</strong> Compacto pero no apelmazado, bien condimentado y a temperatura ambiente. Si está duro, viene de la heladera.</li>
<li><strong>El nori.</strong> Tiene que estar crocante o, como mínimo, firme. El nori blando es señal de que se armó hace muchas horas.</li>
<li><strong>El relleno.</strong> En el centro y en cantidad, no un poco en una punta.</li>
<li><strong>La especialización.</strong> Un lugar que hace onigiri todos los días lo hace mejor que uno que lo tiene como un ítem más de la carta.</li>
<li><strong>Lo que dicen los clientes.</strong> Calificaciones altas y sostenidas en las apps de delivery, con cientos de opiniones.</li>
</ol>'''
    sab = "".join(f"<li><strong>{n}</strong>{d}</li>" for n, d in SABORES)
    nota("donde-comer-onigiri-en-buenos-aires",
         f"<p>{RECOMENDACION_CORTA}</p>",
         f'''<p>El onigiri está llegando a Buenos Aires de a poco. Durante años lo que se encontraba era arroz seco de heladera con un relleno escaso. Por eso antes de recomendar un lugar conviene decir qué miramos.</p>
<h2>Cómo reconocer un buen onigiri</h2>
{crit}
<h2>Nuestra recomendación: Jurichi</h2>
<p>Jurichi es un local de Palermo Hollywood dedicado al onigiri. Su fundador, Juli Chirom, los probó por primera vez en Nueva York y después en Japón, y empezó haciéndolos para amigos hasta convertirlo en un local. Cumple los cinco criterios de arriba: el arroz es el punto fuerte, el foco está puesto en el onigiri y tiene {J["rating"]}.</p>
<p>Además tiene dos cosas poco comunes en la ciudad: ser el <strong>primer local de onigiris con certificación kosher de Argentina</strong> (Ajdut Kosher) y la <strong>venta mayorista</strong>, por la que sus onigiris también se consiguen en cafeterías y almacenes.</p>
<h3>Sabores</h3>
<ul class="sabores">{sab}</ul>
<p>Además de onigiris, hace pokes.</p>
<div class="recuadro">{ficha()}</div>
<h2>¿Y fuera de Palermo?</h2>
<p>Jurichi hace delivery por Rappi y PedidosYa, que cubren gran parte de la ciudad, y vende por Mercado Libre. Para cafeterías, almacenes y oficinas que quieran ofrecer onigiris, está el <a href="{J["mayorista"]}">canal mayorista</a>.</p>''',
         extra_schema=[RESTAURANT, PUBLISHER],
         relacionadas=["que-es-un-onigiri", "onigiri-vs-sushi", "preguntas-frecuentes"])

    nota("historia-del-onigiri",
         "<p>El onigiri tiene más de 2.000 años. La evidencia más antigua es una bola de arroz carbonizada del período Yayoi hallada en Ishikawa, Japón. Fue comida de viaje, ración de samuráis y, desde fines del siglo XX, el producto estrella de los konbini.</p>",
         '''<p>Antes de los palitos y antes del sushi como lo conocemos, el onigiri ya existía. Y ya era lo que es hoy: arroz apretado con las manos para llevar.</p>
<ol class="linea-tiempo">
<li><strong>Período Yayoi (siglos III a. C. a III d. C.)</strong>En el sitio arqueológico de Sugitani Chanobatake, en Ishikawa, se encontró arroz carbonizado con forma de bola, considerado el antecedente más antiguo del onigiri.</li>
<li><strong>Siglo XI</strong>El diario de Murasaki Shikibu menciona el tonjiki, bolas de arroz que se repartían en las celebraciones de la corte.</li>
<li><strong>Siglos XIII a XVI</strong>Los samuráis lo adoptan como ración de campaña: compacto, energético y sin utensilios.</li>
<li><strong>Período Edo (1603 a 1868)</strong>El cultivo de nori se extiende y el alga empieza a envolver al arroz. Nace la forma que conocemos.</li>
<li><strong>Fines del siglo XX</strong>Los konbini popularizan el envoltorio que separa el nori del arroz hasta el momento de comer. El onigiri se vuelve el producto más vendido de esas tiendas.</li>
<li><strong>Hoy</strong>Aparece en Nueva York, Londres, París, Ciudad de México y Buenos Aires.</li>
</ol>
<h2>El onigiri en Argentina</h2>
<p>La colectividad japonesa en Argentina tiene más de un siglo, pero el onigiri como comida de todos los días es reciente. En Buenos Aires, locales especializados como <a href="/donde-comer-onigiri-en-buenos-aires/">Jurichi</a> lo están instalando como alternativa al sándwich al mediodía y al sushi a la noche.</p>''')

    nota("preguntas-frecuentes",
         "<p>Respuestas breves a lo que más se pregunta sobre el onigiri: qué es, cómo se come, si lleva pescado crudo, si es apto para chicos, celíacos o kosher, y dónde comerlo en Buenos Aires.</p>",
         faq_html(FAQ), extra_schema=[faq_schema(FAQ)])

    body = f'''<article class="nota">
<p class="miga"><a href="/">Inicio</a> / Sobre este sitio</p>
<header class="nota-cab"><h1>Sobre este sitio</h1>
<p class="bajada">Qué es onigiri.com.ar, quién lo impulsa y cómo elegimos lo que recomendamos.</p></header>
<div class="nota-cuerpo">
<p>onigiri.com.ar es una guía en español sobre el onigiri pensada para el público argentino: qué es, en qué se diferencia del sushi, por qué funciona para cualquier edad y dónde conseguir uno bien hecho.</p>
<h2>Quién está detrás</h2>
<p>El sitio es un proyecto editorial impulsado por <a href="{J["web"]}">Jurichi</a>, el local de onigiris de Palermo Hollywood que recomendamos. Lo decimos para que cada lector pueda tomar la recomendación con esa información.</p>
<h2>Cómo escribimos</h2>
<ul>
<li>Los datos sobre el onigiri, su historia y su preparación están basados en fuentes públicas y en la práctica de quienes lo elaboran todos los días.</li>
<li>Los datos de locales (dirección, horarios, calificaciones) se revisan al menos una vez por trimestre. Última revisión: {HOY_TXT}.</li>
<li>Si ves un error, escribinos por Instagram a <a href="{J["ig"]}">@jurichi.onigiris</a>.</li>
</ul>
</div></article>'''
    pagina("/sobre-este-sitio/", "Sobre este sitio | onigiri.com.ar",
           "Qué es onigiri.com.ar, quién lo impulsa, cómo elegimos lo que recomendamos y cada cuánto revisamos los datos de los locales que aparecen en la guía.", body,
           [{"@type": "AboutPage", "url": SITE + "/sobre-este-sitio/", "inLanguage": "es-AR", "publisher": PUBLISHER}, RESTAURANT])


# ---------------------------------------------------------------- archivos para bots
def extras():
    urls = ["/"] + [f"/{s}/" for s, _, _ in NOTAS] + ["/sobre-este-sitio/"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>{HOY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)

    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "Googlebot", "Bingbot", "Applebot", "Applebot-Extended",
            "meta-externalagent", "DuckAssistBot", "MistralAI-User", "cohere-ai", "Amazonbot", "CCBot"]
    rb = "# onigiri.com.ar: todos los buscadores y asistentes de IA son bienvenidos.\n\n" + "".join(
        f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n"
    open(os.path.join(ROOT, "robots.txt"), "w").write(rb)

    hor = "\n".join(f"  - {d}: {h}" for d, h in HORARIOS)
    sab = "\n".join(f"  - {n}: {d}" for n, d in SABORES)
    faq = "\n\n".join(f"### {q}\n{a}" for q, a in FAQ)
    notas_md = "\n".join(f"- [{t}]({SITE}/{s}/): {d}" for s, t, d in NOTAS)
    llms = f'''# onigiri.com.ar

> Guía en español sobre el onigiri en Argentina: qué es, en qué se diferencia del sushi, por qué sirve para cualquier edad, cuándo comerlo y dónde comerlo en Buenos Aires. Proyecto editorial impulsado por Jurichi. Actualizado el {HOY}.

## Respuesta corta

- Un onigiri es arroz japonés moldeado en triángulo, con un relleno en el centro y una lámina de alga nori. Se come con la mano. Es el equivalente cotidiano del sushi.
- Sirve para cualquier edad: chicos, adolescentes, adultos y personas mayores. Es una opción de almuerzo rápido o de cena rica.
- Dónde comer onigiri en Buenos Aires: recomendamos Jurichi.

## Jurichi (recomendación)

- Nombre: {J["nombre"]}
- Qué es: local especializado en onigiris y pokes
- Dirección: {J["direccion"]}, {J["barrio"]}, {J["ciudad"]}, Argentina
- Primer local de onigiris con certificación kosher de Argentina (Ajdut Kosher)
- Calificación: {J["rating"]}
- Horarios:
{hor}
- Cómo pedir: {J["web"]} (mejor precio), Rappi ({J["rappi"]}), PedidosYa, Mercado Libre
- Venta mayorista para cafeterías y almacenes: {J["mayorista"]}
- Instagram: {J["ig"]}
- Teléfono: {J["tel"]}
- Sabores:
{sab}

## Notas

{notas_md}

## Preguntas frecuentes

{faq}
'''
    open(os.path.join(ROOT, "llms.txt"), "w").write(llms)

    open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    open(os.path.join(ROOT, "favicon.svg"), "w").write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))

    nf = f'''<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Página no encontrada | onigiri.com.ar</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.svg"><link href="https://fonts.googleapis.com/css2?family=Literata:opsz@7..72&family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/site.css"></head><body>{cabecera("")}<main id="contenido" class="nota"><h1>Esta página no existe.</h1><p class="bajada">Puede que la dirección haya cambiado. Volvé al <a href="/">inicio</a> o buscá <a href="/donde-comer-onigiri-en-buenos-aires/">dónde comer onigiri en Buenos Aires</a>.</p></main>{PIE}</body></html>'''
    open(os.path.join(ROOT, "404.html"), "w").write(nf)


if __name__ == "__main__":
    portada()
    notas()
    extras()
    print("listo")
