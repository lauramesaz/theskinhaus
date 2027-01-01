# Mejoras · The Skin Haus

La escribe la revisión de los lunes (rutina de la nube, 9:50) con lo que sale de `gsc.py`. La leen la rutina diaria
los martes, miércoles y viernes (día de mejora, desde el 30-nov-2026; ver `RUTINA.md`) y la tarea del navegador de los lunes (lista "Pedir indexación").

Estados: `[pendiente]` → `[mejorada AAAA-MM-DD · qué cambió]` o `[saltada AAAA-MM-DD · motivo]`.
"Libre desde" = última vez que cambió su title, descripción o texto + 21 días. Antes de esa fecha no se toca.
Tipo: **blog** (se edita `_agencia/articulos/<slug>.html`) o **servicio** (en `datos.py` solo `titulo=` y `desc=` de
esa página; nada más).

Revisión del 28-dic-2026 con Search Console del 29-nov al 26-dic (la siguiente la reemplaza).

## Para mejorar (en orden)

1. [pendiente] /blog/botox-y-acido-hialuronico-el-mismo-dia · blog · 129 apariciones, 1 clic, puesto 13,7 · libre desde 2027-01-12 (mejorada el 22-dic)
2. [pendiente] /blog/cuanto-rinde-1-ml-de-acido-hialuronico · blog · 126 apariciones, 1 clic, puesto 14,2 · libre desde 2027-01-13 (mejorada el 23-dic)
3. [pendiente] /precios · para Claude (build.py) · 22 apariciones, 1 clic, puesto 9,8 · libre desde 2026-12-28 (página creada el 7-dic)
4. [pendiente] /blog/morados-e-inflamacion-despues-del-acido-hialuronico · blog · 67 apariciones, 0 clics, puesto 7,9 · libre desde 2027-01-15 (mejorada el 25-dic)
5. [mejorada 2026-12-29 · title 'Microagujas o dermapen en Pereira', descripción nueva de 147 car. con pregunta, datos de la ficha y 'sin acné activo'] /microagujas · servicio (titulo= y desc= en datos.py) · 35 apariciones, 0 clics, puesto 9,3 · libre desde 2026-12-22 (último cambio 1-dic)

Hoy (lunes) la rutina diaria no mejora; mañana martes están libres la 3 y la 5. Las 1, 2 y 4 se tocaron la semana pasada: esperar a su fecha.

Salen sin clics pero no entran en la lista: /armonizacion-facial (27 apar.; 11,9; cambió el 25-dic), /blog/dermapen-o-peeling-cual-elegir (26; 14,3), /limpieza-facial-medica (25; 11,3; cambió el 23-dic), /blog/bioestimuladores-cuando-se-ven-los-resultados (23; 9,5), /blog/cuanto-se-pela-la-piel-despues-de-un-peeling (22; 9,1), /nosotros (18; 14,4) y /tratamiento-de-ojeras (17; 10,6).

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

- [pendiente] /blog/que-es-un-skinbooster-y-para-que-sirve (Google no reconoce esta URL; publicada el 28-dic)
- [pendiente] /blog/cuanto-vale-1-ml-de-acido-hialuronico-en-pereira (Google no reconoce esta URL; publicada el 7-dic)
- [pendiente] /blog/botox-para-hombres (Google no reconoce esta URL; sigue así desde el 16-nov)
- [pendiente] /skinboosters (cambió el 28-dic)
- [pendiente] /blog/ (índice del blog, cambió el 28-dic)
- [pendiente] /valoracion (cambió el 28-dic)
- [pendiente] /armonizacion-facial (cambió el 25-dic)
- [pendiente] /preguntas-frecuentes (cambió el 25-dic)
- [pendiente] /peelings-medicos (cambió el 24-dic)
- [pendiente] /limpieza-facial-medica (cambió el 23-dic)

## Aparte: lo vascular (la agencia no lo toca; queda anotado para Claude y Laura)

- /eco-doppler-venoso · 118 apariciones, 2 clics, puesto 14,0 · /varices · 96, puesto 40,9 · /medicina-vascular · 75, puesto 54,3 · /aranitas-vasculares · 15, 1 clic, puesto 25,1 · /cuperosis-y-rojeces · 5
- "escleroterapia en pereira": 34 apariciones, puesto 50,6, y "escleroterapia pereira precio": 20, puesto 62,6, repartidas entre 4 páginas vasculares (el puesto mejoró frente a la semana pasada, de 62 a 51; decide Claude si hay dueña clara)

## Búsquedas sin dueña (solo se anotan; las decide Claude en una sesión de trabajo)

- ninguna nueva. Sudoración de axilas ("hiperhidrosis axilar" 39 apar., puesto 58; "hipersudoracion en axilas" 18; "sudor en las axilas" 18) tiene dueña (/hiperhidrosis y /blog/que-es-la-hiperhidrosis-axilar, 140 apariciones, 0 clics, puesto 50) pero está lejos; "cuántas jeringas ácido hialurónico necesito" (14, puesto 14,8) y "1 ml de ácido hialurónico para qué alcanza" (12, puesto 8,2) las cubre /blog/cuanto-rinde-1-ml-de-acido-hialuronico; "melasma" y "melasma que es" tienen dueña (/manchas-y-melasma y /blog/que-es-el-melasma-y-por-que-aparece, ya en Google).

## Hecho (últimas 4 semanas)

- [mejorada 2027-01-01 · actualización de artículo viejo: tabla de cotización con etiqueta FDA 10/2024 e INVIMA 019-2025/323-2024, sección Fuentes, title/H1/descripción sin "bótox"] /blog/botox-o-toxina-botulinica-es-lo-mismo · libre desde 2027-01-22

- [mejorada 2026-12-29 · title 'Microagujas o dermapen en Pereira' y descripción nueva (147 car.)] /microagujas · libre desde 2027-01-19

- [mejorada 2026-12-25 · tabla 'qué ves / qué hacer' con guía Murray 2021 y FDA, enlace a hialuronidasa] /blog/morados-e-inflamacion-despues-del-acido-hialuronico · libre desde 2027-01-15
- [mejorada 2026-12-23 · lista de 4 preguntas antes de la valoración, frase de relleno fuera] /blog/cuanto-rinde-1-ml-de-acido-hialuronico · libre desde 2027-01-13
- [mejorada 2026-12-22 · title '¿Bótox y ácido hialurónico el mismo día en Pereira?', descripción con el consenso de 2016, FAQ de hialuronidasa y enlace a blog/que-es-la-hialuronidasa-y-para-que-sirve; fusión con botox-o-acido-hialuronico NO hecha: el primero gana en todas las búsquedas y las intenciones difieren; volver a mirar] /blog/botox-y-acido-hialuronico-el-mismo-dia · libre desde 2027-01-12

- [mejorada 2026-12-18 · actualización de artículo viejo: tabla AAD sobre exprimir puntos negros en casa con fuente y fecha, enlace a cicatrices-de-acne, sin cambios de title ni descripción] /blog/limpieza-facial-medica-o-de-spa · libre desde 2027-01-08

- [mejorada 2026-12-15 · actualización de artículo viejo: sección nueva con metaanálisis (74 % a 6 meses, 46 % a 12), tabla con fuente, descripción nueva] /blog/cuanto-dura-el-relleno-de-labios · libre desde 2027-01-05
- [mejorada 2026-12-11 · actualización de artículo viejo: dato AAD (3 a 12 meses, diagnóstico), FAQ sin 'dermatología', mantenimiento con respaldo, enlaces a que-es-el-melasma y cuanto-cuesta-tratar-las-manchas] /blog/melasma-tratamiento-mas-efectivo · libre desde 2027-01-01
- [mejorada 2026-12-01 · descripción con "cuántas jeringas", FAQ nueva y enlaces] /blog/cuanto-rinde-1-ml-de-acido-hialuronico · libre desde 2026-12-22
- [mejorada 2026-12-02 · title nuevo, descripción, lista y FAQ] /blog/morados-e-inflamacion-despues-del-acido-hialuronico · libre desde 2026-12-23
- [mejorada 2026-12-04 · title, descripción y enlaces a skinboosters y microagujas] /blog/cuando-volver-a-ponerse-botox · libre desde 2026-12-25
