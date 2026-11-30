# -*- coding: utf-8 -*-
# The Skin Haus · respuestas directas para buscadores con IA (noche SEO, 29-nov-2026).
# Bloque visible "En corto" al comienzo de las páginas que venden: 2 a 4 frases que responden la pregunta principal
# de la página con marca + ciudad + servicio + quién atiende. Lo usan build.py (páginas, llms.txt y llms-full.txt).
# Fuentes: SOLO lo que ya dice la web (datos.py y ampliacion.py: tiempos, sesiones, dirección, médica). Nada nuevo:
# sin precios, sin años de experiencia, sin estudios. La Dra. Valeria Enciso es MÉDICA ESTÉTICA (nunca dermatóloga).
# Las páginas vasculares no llevan bloque (son de otra empresa: se dejan como están).
# No se tocan aquí las páginas con "no tocar antes del 4-dic-2026" (plan orgánico del 13-nov) ni las que se miden
# hasta el 30-nov (relleno de labios y los 2 artículos de ácido hialurónico): ver _agencia/mejoras.md.

EN_CORTO_FECHA = "2026-11-29"          # fecha visible "Actualizado" y dateModified de las páginas con bloque

EN_CORTO = {
    "index": (
        'The Skin Haus es una clínica de medicina estética en Pereira, con una sola sede: la Torre Médica Oval, '
        'consultorio 904 (Av. Juan B. Gutiérrez #18-60, Pinares). La médica estética es la '
        '<a class="subrayado" href="dra-valeria-enciso">Dra. Valeria Enciso</a>: te valora en persona y arma contigo un plan de '
        '<a class="subrayado" href="toxina-botulinica">bótox</a>, <a class="subrayado" href="acido-hialuronico">ácido hialurónico</a>, '
        'bioestimuladores, labios, ojeras o calidad de piel. Se agenda por WhatsApp o en la '
        '<a class="subrayado" href="valoracion">página de valoración</a>, y el valor de cada tratamiento se da en la valoración, antes de empezar.'),
    "medicina-estetica": (
        'En The Skin Haus, en la Torre Médica Oval de Pereira, la medicina estética la valora y la acompaña la '
        '<a class="subrayado" href="dra-valeria-enciso">Dra. Valeria Enciso</a>, médica estética. Tratamos líneas de expresión con bótox, '
        'pérdida de volumen con ácido hialurónico, firmeza con bioestimuladores, y calidad de piel, manchas y cicatrices de acné '
        'con skinboosters, peelings y microagujas. Todo empieza con una valoración presencial, sin compromiso de hacerte ningún tratamiento.'),
    "toxina-botulinica": (
        'En The Skin Haus, en la Torre Médica Oval de Pereira, el bótox (toxina botulínica) se usa para suavizar las líneas de expresión '
        'de la frente, el entrecejo y las patas de gallo; te valora la <a class="subrayado" href="dra-valeria-enciso">Dra. Valeria Enciso</a>, '
        'médica estética. La cita toma de 20 a 30 minutos y vuelves a tu día de inmediato. El efecto se ve completo hacia las dos semanas, '
        'cuando hacemos control, y por lo general se repite cada 4 a 6 meses. El valor depende de las zonas y se da en la valoración; '
        'si estás comparando, lee <a class="subrayado" href="blog/precio-del-botox-en-pereira">cómo comparar el precio del bótox en Pereira</a>.'),
    "acido-hialuronico": (
        'En The Skin Haus, en la Torre Médica Oval de Pereira, usamos ácido hialurónico para devolver soporte, contorno o hidratación en '
        'labios, ojeras, pómulos, mentón o mandíbula; te valora la <a class="subrayado" href="dra-valeria-enciso">Dra. Valeria Enciso</a>, '
        'médica estética. La sesión toma de 30 a 45 minutos, puede haber inflamación leve de 24 a 72 horas y el efecto dura de 9 a 18 meses '
        'según la zona. Si alguna vez hiciera falta, se disuelve con una enzima. Cuánto producto necesitas se decide al verte; si te preguntas '
        'para qué alcanza una jeringa, lee <a class="subrayado" href="blog/cuanto-rinde-1-ml-de-acido-hialuronico">cuánto rinde 1 ml de ácido hialurónico</a>.'),
    "armonizacion-facial": (
        'En The Skin Haus, en la Torre Médica Oval de Pereira, la armonización facial es un plan por etapas que mira el rostro completo antes '
        'de tocar una zona: puede combinar ácido hialurónico, bótox, bioestimuladores o skinboosters, en poca cantidad. Te valora la '
        '<a class="subrayado" href="dra-valeria-enciso">Dra. Valeria Enciso</a>, médica estética, y te propone el plan con tiempos y costos claros. '
        'El valor depende de las zonas y los tratamientos, y se da por etapas en la valoración.'),
    "nosotros": (
        'The Skin Haus es una clínica de medicina estética en Pereira, con una sola sede: la Torre Médica Oval, consultorio 904, en la '
        'Av. Juan B. Gutiérrez #18-60 (Pinares). La médica estética es la <a class="subrayado" href="dra-valeria-enciso">Dra. Valeria Enciso</a>. '
        'Se escribe «Haus», no «House»: no es la marca coreana de cosméticos The Skin House ni otros negocios de nombre parecido, '
        'y su web oficial es theskinhaus.com.co.'),
    "dra-valeria-enciso": (
        'La Dra. Valeria Enciso es la médica estética de The Skin Haus, en la Torre Médica Oval de Pereira (consultorio 904). Valora en persona '
        'y acompaña los tratamientos de medicina estética: bótox, ácido hialurónico, relleno de labios, ojeras, bioestimuladores y calidad de piel. '
        'Atiende pacientes de Pereira, Dosquebradas, Santa Rosa de Cabal, La Virginia y Cartago, y con ella se agenda por WhatsApp o en la '
        '<a class="subrayado" href="valoracion">página de valoración</a>.'),
    "preguntas-frecuentes": (
        'Lo más preguntado sobre The Skin Haus, la clínica de medicina estética de la Torre Médica Oval de Pereira: la primera cita es una '
        'valoración presencial con la <a class="subrayado" href="dra-valeria-enciso">Dra. Valeria Enciso</a>, médica estética, sin compromiso '
        'de hacerte ningún tratamiento. El valor de cada tratamiento se da en esa valoración, antes de empezar, y se agenda por WhatsApp. '
        'Abajo están las respuestas por tratamiento.'),
}

# Pregunta del principio de cada página (va en llms.txt junto al bloque, para que la IA la encuentre tal cual).
PREGUNTA_DE = {
    "index": "¿Qué es The Skin Haus y dónde queda?",
    "medicina-estetica": "¿Dónde hacerse medicina estética en Pereira?",
    "toxina-botulinica": "¿Dónde ponerse bótox en Pereira y cómo es?",
    "acido-hialuronico": "¿Dónde ponerse ácido hialurónico en Pereira y cuánto dura?",
    "armonizacion-facial": "¿Cómo es una armonización facial en Pereira?",
    "nosotros": "¿Qué es The Skin Haus?",
    "dra-valeria-enciso": "¿Quién es la Dra. Valeria Enciso?",
    "preguntas-frecuentes": "¿Cómo es la primera cita en The Skin Haus?",
}

# Preguntas nuevas (pendientes del plan orgánico del 13-nov, libres desde el 24-nov).
# Armonización: "¿Cuánto dura el efecto?" con los tiempos que ya publica la web (datos.py).
FAQ_NUEVAS = {
    "armonizacion-facial": [
        ("¿Cuánto dura el efecto de una armonización facial?",
         "Depende de lo que lleve tu plan, porque cada tratamiento dura distinto. El bótox se repite por lo general cada 4 a 6 meses; "
         "el ácido hialurónico dura de 9 a 18 meses según la zona, y los bioestimuladores, de 12 a 24 meses según el producto, tu piel y tus hábitos. "
         "Por eso el mantenimiento también se planea por etapas, y en la valoración te decimos qué esperar de tu plan."),
    ],
}

# Subtítulo de la sección de preguntas (bótox: "bótox en Pereira" también en el h2, pendiente del 13-nov).
FAQ_H2 = {
    "toxina-botulinica": "Preguntas sobre el <em>bótox en Pereira.</em>",
}
