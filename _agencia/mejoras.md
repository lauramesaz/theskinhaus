# Mejoras · The Skin Haus

La escribe la revisión de los lunes (rutina de la nube, 9:50) con lo que sale de `gsc.py`. La leen la rutina diaria
los martes, miércoles y viernes (día de mejora, desde el 30-nov-2026; ver `RUTINA.md`) y la tarea del navegador de los lunes (lista "Pedir indexación").

Estados: `[pendiente]` → `[mejorada AAAA-MM-DD · qué cambió]` o `[saltada AAAA-MM-DD · motivo]`.
"Libre desde" = última vez que cambió su title, descripción o texto + 21 días. Antes de esa fecha no se toca.
Tipo: **blog** (se edita `_agencia/articulos/<slug>.html`) o **servicio** (en `datos.py` solo `titulo=` y `desc=` de
esa página; nada más).

Revisión del 21-dic-2026 con Search Console del 22-nov al 19-dic (la siguiente la reemplaza).

## Para mejorar (en orden)

1. [mejorada 2026-12-22 · title y descripción nuevos (consenso de 15 especialistas), FAQ de hialuronidasa y enlace a que-es-la-hialuronidasa] /blog/botox-y-acido-hialuronico-el-mismo-dia · blog · 225 apariciones, 1 clic, puesto 15,0 · libre desde 2026-12-19 (mejorada el 28-nov)
2. [mejorada 2026-12-23 · lista de 4 preguntas antes de la valoración, frase de relleno fuera] /blog/cuanto-rinde-1-ml-de-acido-hialuronico · blog · 85 apariciones, 1 clic, puesto 19,0 · libre desde 2026-12-22 (mejorada el 1-dic)
3. [mejorada 2026-12-25 · tabla 'qué ves / qué hacer' con guía Murray 2021 y FDA, enlace a hialuronidasa] /blog/morados-e-inflamacion-despues-del-acido-hialuronico · blog · 48 apariciones, 1 clic, puesto 7,4 · libre desde 2026-12-23 (mejorada el 2-dic)
4. [pendiente] / (inicio) · para Claude · 26 apariciones, 1 clic, puesto 17,6 · libre desde 2026-12-20 (título y bloque "En corto" del 29-nov)
5. [pendiente] /precios · para Claude (build.py) · 21 apariciones, 1 clic, puesto 9,9 · libre desde 2026-12-28 (página creada el 7-dic)

Hoy (lunes) la rutina diaria no mejora; mañana martes ya están libres la 1 y la 4, y la 2 desde el 22-dic.

Salen sin clics pero no entran en la lista: /blog/bioestimuladores-cuando-se-ven-los-resultados (29 apar.; 8,6; libre desde 2026-12-28), /blog/cuanto-se-pela-la-piel-despues-de-un-peeling (24; 8,8), /microagujas (23; 12,8; servicio), /nosotros (15; 15,7) y /medicina-estetica (13; 12,4). /blog/cuando-volver-a-ponerse-botox ya no llega a la lista.

## Fusiones pendientes (las agrega Claude; la revisión de los lunes conserva esta sección)

Cómo fusionar: `RUTINA.md` → "Cómo fusionar". Se hacen en un día de mejora (martes, miércoles o viernes).

- [saltada 2026-12-04 · sin canibalización en Search Console; volver a mirar en la foto siguiente] [fusionar] /blog/cuando-volver-a-ponerse-botox y /blog/cuanto-dura-el-botox · se pisan: los dos responden "cuánto dura el
  bótox y cuándo repetir" (el Policía lo anotó el 14-nov: la sección "Qué pasa cuando se acaba el efecto" calca a
  cuando-volver). Search Console del 30-nov no muestra todavía una búsqueda compartida. **Libre desde 2026-12-04**
  (cuanto-dura-el-botox está congelado hasta esa fecha). Ese día: si search-console.md muestra a los dos en la misma
  búsqueda, fusiona el de menos apariciones en el otro; si no, anota [saltada · sin canibalización en Search Console] y
  vuelve a mirarlo en la foto siguiente.
- [vigilar] /blog/botox-o-acido-hialuronico (nuevo, 30-nov) y /blog/botox-y-acido-hialuronico-el-mismo-dia · el segundo
  aparece hoy para "botox y acido hialuronico" (sin "mismo día"), que es búsqueda de diferencias. Se separaron a propósito
  (comparativa = "cuál necesito"; el otro = "juntos el mismo día") y se enlazan entre sí. **Revisar desde 2026-12-19**:
  si Search Console los muestra a los dos en la misma búsqueda y ninguno gana, fusionar según `RUTINA.md`.

## Plan orgánico del 13-nov-2026 (sesión de Claude; detalle en search-console.md)

No tocar antes del 2026-12-04: /bioestimuladores (título nuevo), /peelings-medicos, /microagujas, /skinboosters,
/manchas-y-melasma, /tratamiento-de-ojeras, /eco-doppler-venoso y /blog/cuanto-dura-el-botox (texto y preguntas nuevas).
Pendiente para Claude desde el 2026-11-24: /armonizacion-facial (pregunta "¿cuánto dura el efecto?"), inicio (título con
"Medicina estética en Pereira" adelante) y /toxina-botulinica (solo si "botox pereira" sigue en el puesto 11 a 15).
**[hecho 2026-11-29 · noche SEO + IA de Claude]** armonización con la pregunta "¿Cuánto dura el efecto…?"; inicio con
título "Medicina estética en Pereira · The Skin Haus, Oval Médica"; bótox con el subtítulo "Preguntas sobre el bótox en
Pereira" (bruxismo no: falta que la Dra. diga si lo hace). Además, bloque visible "En corto" (respuesta directa para la
IA, fuente `respuestas_ia.py`) en inicio, /medicina-estetica, /toxina-botulinica, /acido-hialuronico,
/armonizacion-facial, /nosotros, /dra-valeria-enciso y /preguntas-frecuentes. **No tocar antes del 2026-12-20**
el título, la descripción ni el texto de esas 8 páginas (para medir).

**Tarea para el 2026-12-20 o después (puesta por Claude el 2026-12-07, aprobada por Laura con "ejecuta todo"):**
1. Antes de tocar nada, foto de `search-console.md` de las 8 páginas "En corto" (apariciones, clics, puesto) contra la
   del 2026-11-29, anotada aquí: eso dice si el bloque funcionó.
2. /preguntas-frecuentes: poner el valor de la valoración. Cambiar la primera pregunta de `PREGUNTAS_GENERALES` en
   `datos.py` para que diga "Tu valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento" y
   quitar el filtro `_como_antes_del_7dic` en `build.py`. Nunca junto a otra ciudad ni otro valor.
3. NO quitar marcas (bótox, Sculptra, Radiesse, Profhilo): son búsquedas reales del blog; eso lo decide Laura.


## Si ninguna está libre: día de enlaces

Toma un artículo publicado que tenga apariciones en Google (mira la última foto de `search-console.md`) y súmale
2 o 3 enlaces dentro del texto, solo donde la frase lo pida, hacia los servicios que menos enlaces reciben desde el
blog (conteo del 7-nov): `hiperhidrosis` 0; `microagujas`, `manchas-y-melasma`, `limpieza-facial-medica`,
`tratamiento-de-ojeras` y `cicatrices-de-acne` 2 cada uno; `skinboosters` 3. Si solo pones el enlace sobre palabras
que ya estaban, no cuenta como cambio de texto (no cambia `actualizado` y no reinicia las 3 semanas). Si agregas una
frase, pasa por el Policía y el Verificador como subagentes y sí cambia `actualizado`. Anota aquí qué artículo
tocaste: `[enlaces AAAA-MM-DD] /blog/<slug> → servicio1, servicio2`.

## Pedir indexación (máximo 10; la tarea del navegador las pide y las marca)

- [pendiente] /blog/que-son-los-bioestimuladores-de-colageno (Google no reconoce esta URL; publicada el 21-dic)
- [pendiente] /blog/botox-para-hombres (Google no reconoce esta URL; sigue sin indexar desde el 16-nov)
- [pendiente] /blog/que-es-el-melasma-y-por-que-aparece (rastreada, actualmente sin indexar)
- [pendiente] /blog/cuanto-vale-1-ml-de-acido-hialuronico-en-pereira (descubierta, actualmente sin indexar; publicada el 7-dic)
- [pendiente] /valoracion (cambió el 21-dic)
- [pendiente] /bioestimuladores (cambió el 21-dic)
- [pendiente] /blog/ (índice del blog, cambió el 21-dic)
- [pendiente] /medicina-estetica (cambió el 17-dic)
- [pendiente] /toxina-botulinica (cambió el 17-dic)
- [pendiente] /hiperhidrosis (cambió el 17-dic)

## Aparte: lo vascular (la agencia no lo toca; queda anotado para Claude y Laura)

- /eco-doppler-venoso · 103 apariciones, 0 clics, puesto 20,7 · /medicina-vascular · 94, puesto 66,8 · /varices · 93, puesto 65,1 · /aranitas-vasculares · 9, puesto 45,3
- "escleroterapia en pereira": 51 apariciones, puesto 61,9, y "escleroterapia pereira precio": 18, puesto 68,6, repartidas entre 4 páginas vasculares (sin dueña clara; decide Claude)

## Búsquedas sin dueña (solo se anotan; las decide Claude en una sesión de trabajo)

- ninguna nueva de medicina estética. "melasma" (31 apar., puesto 48) y "melasma que es" (17, puesto 78) tienen dueña (/manchas-y-melasma y /blog/que-es-el-melasma-y-por-que-aparece, esta última aún sin indexar); "que es mejor sculptra o radiesse" (18, puesto 43) la cubre /blog/sculptra-o-radiesse; "manchas post acne" (15, puesto 18) la cubre /blog/manchas-que-deja-el-acne.

## Hecho (últimas 4 semanas)

- [mejorada 2026-12-22 · title '¿Bótox y ácido hialurónico el mismo día en Pereira?', descripción con el consenso de 2016, FAQ de hialuronidasa y enlace a blog/que-es-la-hialuronidasa-y-para-que-sirve; fusión con botox-o-acido-hialuronico NO hecha: el primero gana en todas las búsquedas y las intenciones difieren; volver a mirar] /blog/botox-y-acido-hialuronico-el-mismo-dia · libre desde 2027-01-12

- [mejorada 2026-12-18 · actualización de artículo viejo: tabla AAD sobre exprimir puntos negros en casa con fuente y fecha, enlace a cicatrices-de-acne, sin cambios de title ni descripción] /blog/limpieza-facial-medica-o-de-spa · libre desde 2027-01-08

- [mejorada 2026-12-15 · actualización de artículo viejo: sección nueva con metaanálisis (74 % a 6 meses, 46 % a 12), tabla con fuente, descripción nueva] /blog/cuanto-dura-el-relleno-de-labios · libre desde 2027-01-05
- [mejorada 2026-12-11 · actualización de artículo viejo: dato AAD (3 a 12 meses, diagnóstico), FAQ sin 'dermatología', mantenimiento con respaldo, enlaces a que-es-el-melasma y cuanto-cuesta-tratar-las-manchas] /blog/melasma-tratamiento-mas-efectivo · libre desde 2027-01-01
- [mejorada 2026-12-01 · descripción con "cuántas jeringas", FAQ nueva y enlaces] /blog/cuanto-rinde-1-ml-de-acido-hialuronico · libre desde 2026-12-22
- [mejorada 2026-12-02 · title nuevo, descripción, lista y FAQ] /blog/morados-e-inflamacion-despues-del-acido-hialuronico · libre desde 2026-12-23
- [mejorada 2026-12-04 · title, descripción y enlaces a skinboosters y microagujas] /blog/cuando-volver-a-ponerse-botox · libre desde 2026-12-25

- [mejorada 2026-11-24 · title nuevo con 'en Pereira', descripción con el dato 3 a 5 sesiones cada 4 semanas y una frase de folleto cambiada] /blog/dermapen-cuantas-sesiones-cicatrices-de-acne · libre desde 2026-12-15
- [mejorada 2026-11-28 · title nuevo con 'en Pereira' (59 car.), descripción de 141 car. con el consenso de especialistas, frase nueva con enlaces a manchas-y-melasma y tratamiento-de-ojeras] /blog/botox-y-acido-hialuronico-el-mismo-dia · libre desde 2026-12-19


- [enlaces 2026-11-17] /blog/cuanto-rinde-1-ml-de-acido-hialuronico, /blog/medicina-estetica-en-dosquebradas-y-santa-rosa-de-cabal → skinboosters (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-24)
- [enlaces 2026-11-19] /blog/cuanto-se-pela-la-piel-despues-de-un-peeling, /blog/dermapen-cuantas-sesiones-cicatrices-de-acne → manchas-y-melasma (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-24)
- [enlaces 2026-11-26] /blog/primera-vez-en-medicina-estetica → microagujas (solo enlace sobre la palabra ya existente; ninguna página libre hasta 2026-11-28; no había otra frase que pidiera un enlace a hiperhidrosis, ojeras o los demás)
- [enlaces 2026-11-21] /blog/dermapen-cuantas-sesiones-cicatrices-de-acne → cicatrices-de-acne; /blog/cuanto-dura-el-botox → hiperhidrosis (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-24)
