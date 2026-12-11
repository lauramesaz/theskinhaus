# Mejoras · The Skin Haus

La escribe la revisión de los lunes (rutina de la nube, 9:50) con lo que sale de `gsc.py`. La leen la rutina diaria
los martes, miércoles y viernes (día de mejora, desde el 30-nov-2026; ver `RUTINA.md`) y la tarea del navegador de los lunes (lista "Pedir indexación").

Estados: `[pendiente]` → `[mejorada AAAA-MM-DD · qué cambió]` o `[saltada AAAA-MM-DD · motivo]`.
"Libre desde" = última vez que cambió su title, descripción o texto + 21 días. Antes de esa fecha no se toca.
Tipo: **blog** (se edita `_agencia/articulos/<slug>.html`) o **servicio** (en `datos.py` solo `titulo=` y `desc=` de
esa página; nada más).

Revisión del 7-dic-2026 con Search Console del 8-nov al 5-dic (la siguiente la reemplaza).

## Para mejorar (en orden)

1. [pendiente] /blog/botox-y-acido-hialuronico-el-mismo-dia · blog · 356 apariciones, 0 clics, puesto 12,2 · libre desde 2026-12-19 (mejorada el 28-nov)
2. [pendiente] /blog/cuanto-rinde-1-ml-de-acido-hialuronico · blog · 99 apariciones, 1 clic, puesto 12,0 · libre desde 2026-12-22 (mejorada el 1-dic)
3. [pendiente] /blog/morados-e-inflamacion-despues-del-acido-hialuronico · blog · 99 apariciones, 1 clic, puesto 8,2 · libre desde 2026-12-23 (mejorada el 2-dic)
4. [pendiente] /blog/cuando-volver-a-ponerse-botox · blog · 58 apariciones, 0 clics, puesto 17,4 · libre desde 2026-12-25 (mejorada el 4-dic)
5. [pendiente] /blog/dermapen-cuantas-sesiones-cicatrices-de-acne · blog · 37 apariciones, 0 clics, puesto 11,3 · libre desde 2026-12-15 (mejorada el 24-nov; el 30-nov solo enlaces)

Hoy no está libre ninguna (la primera libre es la 5, el 15-dic): día de enlaces (sección siguiente) hasta entonces.

Salen sin clics pero no entran en la lista o están recién cambiadas: /blog/bioestimuladores-cuando-se-ven-los-resultados (33 apar., puesto 7,2), /blog/peeling-antes-de-un-viaje-a-la-playa (20; 6,0), /blog/cuanto-se-pela-la-piel-despues-de-un-peeling (19; 8,9), /blog/precio-del-botox-en-pereira (17; 12,7), /relleno-de-labios (17; 6,6; servicio), /blog/profhilo-o-skinbooster (16; 11,9), /limpieza-facial-medica (16; 19,5; servicio) y /blog/dermapen-o-peeling-cual-elegir (11; 6,0).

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

- [mejorada 2026-12-11 · actualización de artículo viejo: dato AAD (3 a 12 meses, diagnóstico), FAQ sin 'dermatología', mantenimiento con respaldo, enlaces a que-es-el-melasma y cuanto-cuesta-tratar-las-manchas] /blog/melasma-tratamiento-mas-efectivo · libre desde 2027-01-01

## Si ninguna está libre: día de enlaces

Toma un artículo publicado que tenga apariciones en Google (mira la última foto de `search-console.md`) y súmale
2 o 3 enlaces dentro del texto, solo donde la frase lo pida, hacia los servicios que menos enlaces reciben desde el
blog (conteo del 7-nov): `hiperhidrosis` 0; `microagujas`, `manchas-y-melasma`, `limpieza-facial-medica`,
`tratamiento-de-ojeras` y `cicatrices-de-acne` 2 cada uno; `skinboosters` 3. Si solo pones el enlace sobre palabras
que ya estaban, no cuenta como cambio de texto (no cambia `actualizado` y no reinicia las 3 semanas). Si agregas una
frase, pasa por el Policía y el Verificador como subagentes y sí cambia `actualizado`. Anota aquí qué artículo
tocaste: `[enlaces AAAA-MM-DD] /blog/<slug> → servicio1, servicio2`.

## Pedir indexación (máximo 10; la tarea del navegador las pide y las marca)

- [pendiente] /blog/cuanto-vale-1-ml-de-acido-hialuronico-en-pereira (Google no reconoce esta URL; publicada el 7-dic)
- [pendiente] /blog/botox-para-hombres (Descubierta: actualmente sin indexar; sigue igual desde el 16-nov)
- [pendiente] /blog/cuanto-cuesta-tratar-las-manchas-de-la-cara-en-pereira (artículo nuevo, 3-dic)
- [pendiente] /blog/cuando-volver-a-ponerse-botox (cambió el 4-dic: title, descripción y enlaces)
- [pendiente] /blog/morados-e-inflamacion-despues-del-acido-hialuronico (cambió el 2-dic: title, descripción y FAQ)
- [pendiente] /blog/cuanto-rinde-1-ml-de-acido-hialuronico (cambió el 1-dic: descripción y FAQ)
- [pendiente] /valoracion (cambió el 7-dic: valor visible y enlaces)
- [pendiente] /bioestimuladores (cambió el 7-dic: preguntas y enlaces)
- [pendiente] /dra-valeria-enciso (cambió el 7-dic: ficha para Google)
- [pendiente] /blog/ (índice del blog, cambió el 7-dic)

## Aparte: lo vascular (la agencia no lo toca; queda anotado para Claude y Laura)

- /varices · 77 apariciones, 0 clics, puesto 64,9 · /eco-doppler-venoso · 71, puesto 23,2 · /medicina-vascular · 71, puesto 72,4 · /aranitas-vasculares · 8, puesto 40,0
- "escleroterapia en pereira": 44 apariciones, puesto 63,3, y "escleroterapia pereira precio": 12, puesto 66,2, repartidas entre 4 páginas vasculares (sin dueña clara; decide Claude)

## Búsquedas sin dueña (solo se anotan; las decide Claude en una sesión de trabajo)

- ninguna nueva de medicina estética. Ojo: "skinbooster bogota" (10 apariciones, puesto 96,8) es otra ciudad y no se persigue; "manchas post acne" (16, puesto 23,4) la cubre /blog/manchas-que-deja-el-acne; "hidratación de labios sin pinchar" (7, puesto 64,7) la cubre /blog/como-hidratar-los-labios-sin-agrandarlos; "radiesse o sculptra" (7, puesto 47,9) la cubre /blog/sculptra-o-radiesse; "cuánto dura relleno ácido hialurónico labios" (8, puesto 14,1) la cubre /blog/cuanto-dura-el-relleno-de-labios.

## Hecho (últimas 4 semanas)

- [mejorada 2026-12-01 · descripción con "cuántas jeringas", FAQ nueva y enlaces] /blog/cuanto-rinde-1-ml-de-acido-hialuronico · libre desde 2026-12-22
- [mejorada 2026-12-02 · title nuevo, descripción, lista y FAQ] /blog/morados-e-inflamacion-despues-del-acido-hialuronico · libre desde 2026-12-23
- [mejorada 2026-12-04 · title, descripción y enlaces a skinboosters y microagujas] /blog/cuando-volver-a-ponerse-botox · libre desde 2026-12-25

- [mejorada 2026-11-24 · title nuevo con 'en Pereira', descripción con el dato 3 a 5 sesiones cada 4 semanas y una frase de folleto cambiada] /blog/dermapen-cuantas-sesiones-cicatrices-de-acne · libre desde 2026-12-15
- [mejorada 2026-11-28 · title nuevo con 'en Pereira' (59 car.), descripción de 141 car. con el consenso de especialistas, frase nueva con enlaces a manchas-y-melasma y tratamiento-de-ojeras] /blog/botox-y-acido-hialuronico-el-mismo-dia · libre desde 2026-12-19

- [mejorada 2026-11-13 · sesión de Claude: sección nueva + 1 pregunta + 3 enlaces a hermanos; title y descripción sin tocar] /blog/cuanto-dura-el-botox · libre desde 2026-12-04
- [mejorada 2026-11-13 · sesión de Claude: título de /bioestimuladores; secciones "en Pereira" en bioestimuladores y peelings; preguntas de valor y de dónde en 6 servicios; eco-doppler ampliado] · libres desde 2026-12-04

- [enlaces 2026-11-10] /blog/duele-el-botox → hiperhidrosis; /blog/botox-para-hombres → tratamiento-de-ojeras; /blog/dermapen-cuantas-sesiones-cicatrices-de-acne → microagujas (solo enlaces sobre palabras ya existentes)
- [enlaces 2026-11-12] /blog/peeling-en-piel-morena, /blog/peeling-antes-de-un-viaje-a-la-playa → manchas-y-melasma (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-20)
- [enlaces 2026-11-14] /blog/tratamientos-esteticos-antes-de-diciembre → limpieza-facial-medica; /blog/como-comparar-cotizaciones-de-tratamientos-esteticos → tratamiento-de-ojeras (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-24)
- [enlaces 2026-11-17] /blog/cuanto-rinde-1-ml-de-acido-hialuronico, /blog/medicina-estetica-en-dosquebradas-y-santa-rosa-de-cabal → skinboosters (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-24)
- [enlaces 2026-11-19] /blog/cuanto-se-pela-la-piel-despues-de-un-peeling, /blog/dermapen-cuantas-sesiones-cicatrices-de-acne → manchas-y-melasma (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-24)
- [enlaces 2026-11-26] /blog/primera-vez-en-medicina-estetica → microagujas (solo enlace sobre la palabra ya existente; ninguna página libre hasta 2026-11-28; no había otra frase que pidiera un enlace a hiperhidrosis, ojeras o los demás)
- [enlaces 2026-11-21] /blog/dermapen-cuantas-sesiones-cicatrices-de-acne → cicatrices-de-acne; /blog/cuanto-dura-el-botox → hiperhidrosis (solo enlaces sobre palabras ya existentes; ninguna página libre hasta 2026-11-24)
