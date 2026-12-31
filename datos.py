# -*- coding: utf-8 -*-
# The Skin Haus · contenido de la web. Editar aquí y correr:  python3 build.py

MARCA = "The Skin Haus"
CIUDAD = "Pereira"
DOMINIO = "https://theskinhaus.com.co"          # comprado en GoDaddy 28-sep-2026 (principal SIN www)
WHATSAPP = "573174412203"
TELEFONO_VISIBLE = "+57 317 441 2203"
DIRECCION = "Torre Médica Oval, consultorio 904 · Av. Juan B. Gutiérrez #18-60, Pinares · Pereira"
COORDENADAS = (4.8027788, -75.6857281)       # edificio Oval Médica (Google Maps, 3-nov-2026); antes estaban sueltas en build.py
HORARIO = [("Lunes a viernes", "8:00 a. m. – 6:00 p. m."), ("Sábados", "9:00 a. m. – 1:00 p. m.")]  # PENDIENTE
INSTAGRAM = "https://www.instagram.com/"         # PENDIENTE: usuario real
CORREO = "hola@theskinhaus.com.co"                 # PENDIENTE

# ------------------------------------------------------------------ tratamientos
# linea: frase corta · intro: 1 párrafo · para: a quién · como: (duración, sesiones, recuperación)
# pasos: cómo es la cita · faq: preguntas
ESTETICA = [
    dict(slug="toxina-botulinica", nombre="Toxina botulínica", foto="facial",
         linea="Relaja las líneas de expresión sin quitarte la expresión.",
         intro="Suaviza las arrugas que aparecen al gesticular —frente, entrecejo y patas de gallo— relajando de forma temporal y localizada el músculo que las marca. Bien dosificada, la cara descansa; no se congela.",
         para=["Líneas de expresión en frente, entrecejo o contorno de ojos", "Quienes quieren prevenir que esas líneas se marquen más", "Sudoración excesiva en axilas o manos (hiperhidrosis)"],
         como=("20–30 minutos", "Una sesión; se repite cada 4–6 meses", "Vuelves a tu día de inmediato"),
         faq=[("¿Voy a quedar con la cara rígida?", "No es la idea. Dosificamos según tu musculatura y tus gestos para que el resultado se vea natural y conserves tu expresión."),
              ("¿Cuándo se ve el efecto?", "Empieza a notarse entre el día 3 y el 7, y se ve completo alrededor de las dos semanas, cuando hacemos control."),
              ("¿Duele?", "Son punciones muy finas y rápidas. La mayoría lo describe como una molestia leve y breve.")]),
    dict(slug="acido-hialuronico", nombre="Ácido hialurónico", foto="retrato",
         linea="Volumen y soporte donde tu rostro los fue perdiendo.",
         intro="Un gel compatible con tu piel que devuelve soporte, contorno o hidratación profunda en zonas puntuales: labios, ojeras, pómulos, mentón o mandíbula. El objetivo es armonía, no cambiar quién eres.",
         para=["Pérdida de volumen en pómulos, sienes u ojeras", "Labios que quieres definir o hidratar sutilmente", "Perfilar mentón o línea mandibular"],
         como=("30–45 minutos", "Una sesión; dura de 9 a 18 meses según la zona", "Puede haber inflamación leve 24–72 horas"),
         faq=[("¿Se puede revertir?", "Sí. El ácido hialurónico se puede disolver con una enzima si alguna vez fuera necesario."),
              ("¿Se nota que me hice algo?", "Trabajamos por capas y en poca cantidad. Lo que la gente suele notar es que te ves bien, no qué te hiciste."),
              ("¿Cuánto producto voy a necesitar?", "Lo definimos en la valoración, después de analizar tu rostro en reposo y en movimiento.")]),
    dict(slug="bioestimuladores", nombre="Bioestimuladores de colágeno", foto="piel",
         linea="Tu piel vuelve a producir lo que necesita.",
         intro="Sustancias como la hidroxiapatita de calcio o el ácido poliláctico estimulan a tu propia piel a fabricar colágeno nuevo. El cambio es progresivo: más firmeza, mejor calidad de piel y un rostro que se sostiene mejor.",
         para=["Flacidez leve a moderada en rostro, cuello o cuerpo", "Piel que se siente más delgada o sin firmeza", "Quienes prefieren un cambio gradual y natural"],
         como=("40–60 minutos", "1 a 3 sesiones, separadas 4–8 semanas", "Enrojecimiento o sensibilidad por 1–3 días"),
         faq=[("¿Cuándo veo resultados?", "El colágeno tarda en formarse: los cambios se empiezan a notar hacia la semana 6–8 y siguen mejorando por meses."),
              ("¿Es lo mismo que un relleno?", "No. El relleno aporta volumen inmediato; el bioestimulador mejora la calidad y firmeza de la piel desde adentro."),
              ("¿Cuánto dura?", "Entre 12 y 24 meses, según el producto, tu piel y tus hábitos.")]),
    dict(slug="skinboosters", nombre="Skinboosters", foto="piel",
         linea="Hidratación profunda que se ve en la luz de tu piel.",
         intro="Microinyecciones de ácido hialurónico ligero, a veces combinado con vitaminas y aminoácidos, que hidratan desde adentro. La piel se ve más luminosa, suave y uniforme, sin cambiar volúmenes.",
         para=["Piel opaca, deshidratada o con textura irregular", "Líneas finas en mejillas, cuello o escote", "Preparar la piel antes de un evento importante"],
         como=("30–40 minutos", "3 sesiones, cada 3–4 semanas; mantenimiento semestral", "Pequeñas pápulas que desaparecen en 24–48 horas"),
         faq=[("¿Me cambia la forma de la cara?", "No. Mejora la calidad de la piel; no aporta volumen."),
              ("¿Puedo combinarlo con otros tratamientos?", "Sí, suele complementar muy bien la toxina y los <a href=\"bioestimuladores\">bioestimuladores</a>. Lo planeamos juntos."),
              ("¿Hay que cuidarse después?", "Evita maquillaje por 12 horas y sol directo por unos días. Te damos las indicaciones por escrito.")]),
    dict(slug="peelings-medicos", nombre="Peelings médicos", foto="piel",
         linea="Renovar la piel, capa por capa, con criterio médico.",
         intro="Soluciones de ácidos elegidas para tu tipo de piel que aceleran la renovación celular. Ayudan con manchas, textura, poros y marcas de acné. Desde peelings suaves sin descamación visible hasta renovaciones más profundas.",
         para=["Manchas, tono irregular o melasma", "Textura rugosa, poros dilatados o marcas de acné", "Piel apagada que necesita renovarse"],
         como=("30 minutos", "Serie de 3 a 6 sesiones, cada 2–4 semanas", "Según la profundidad: de ninguna a una semana de descamación"),
         faq=[("¿Me voy a pelar mucho?", "Depende del peeling. Te explicamos antes qué esperar y elegimos la intensidad según tu agenda y tu piel."),
              ("¿Sirve para pieles morenas?", "Sí, con la elección correcta del ácido y una buena preparación. Por eso valoramos antes."),
              ("¿Puedo hacerlo en cualquier época?", "Sí, con protector solar estricto. En temporadas de mucho sol preferimos opciones más suaves.")]),
    dict(slug="microagujas", nombre="Microagujas", foto="facial",
         linea="Microestímulos precisos para que la piel se repare mejor.",
         intro="Un dispositivo con agujas finísimas crea microcanales controlados que activan la reparación natural de la piel. Mejora cicatrices de acné, poros, textura y firmeza. Puede potenciarse con activos o plasma.",
         para=["Cicatrices de acné y marcas", "Poros dilatados y textura irregular", "Estrías recientes o piel sin firmeza"],
         como=("45–60 minutos", "3 a 5 sesiones, cada 4 semanas", "Enrojecimiento tipo sol por 24–48 horas"),
         faq=[("¿Duele?", "Aplicamos anestesia tópica antes. Se siente una vibración y un leve raspado."),
              ("¿Cuándo puedo maquillarme?", "Después de 24 horas, con productos limpios."),
              ("¿Es para todo tipo de piel?", "Para la mayoría. En acné activo o algunas condiciones de piel primero tratamos eso.")]),
    dict(slug="manchas-y-melasma", nombre="Manchas y melasma", foto="retrato",
         linea="Un plan para el tono de tu piel, no una solución mágica.",
         intro="Las manchas tienen causas distintas —sol, hormonas, inflamación— y por eso no se tratan igual. Combinamos cuidado en casa, peelings, láser o tecnologías según tu diagnóstico, con metas realistas y seguimiento.",
         para=["Melasma en frente, mejillas o bigote", "Manchas por sol o por la edad", "Marcas oscuras que dejó el acné"],
         como=("Plan por etapas", "Sesiones según el diagnóstico", "Variable; siempre con fotoprotección"),
         faq=[("¿El melasma se cura?", "Es una condición crónica: se controla y mejora mucho, pero necesita mantenimiento. Te lo decimos claro desde el inicio."),
              ("¿Por qué necesito valoración?", "Porque tratar una mancha con el método equivocado puede oscurecerla. El diagnóstico va primero."),
              ("¿Qué hago en casa?", "Te armamos una rutina sencilla con los productos que de verdad necesitas.")]),
    dict(slug="limpieza-facial-medica", nombre="Limpieza facial médica", foto="facial",
         linea="El punto de partida de una piel bien cuidada.",
         intro="Una limpieza profunda hecha con criterio médico: extracción cuidadosa, exfoliación, activos según tu piel e hidratación. Es ideal para empezar, para mantener y para preparar otros tratamientos.",
         para=["Puntos negros, poros obstruidos o brotes leves", "Piel que necesita mantenimiento mensual", "Antes de un evento o de otros procedimientos"],
         como=("60 minutos", "Cada 4–6 semanas", "Vuelves a tu día de inmediato"),
         faq=[("¿En qué se diferencia de una limpieza en spa?", "La hace personal entrenado bajo supervisión médica y se ajusta a tu diagnóstico de piel."),
              ("¿Sirve si tengo acné?", "Sí, adaptada. Si el acné es activo, también te orientamos con el manejo médico."),
              ("¿Queda la piel roja?", "Puede quedar un rubor leve por unas horas.")]),
]

VASCULAR = [
    dict(slug="aranitas-vasculares", nombre="Arañitas vasculares", foto="vascular",
         h1="Arañitas vasculares: <em>tratamiento en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         linea="Piernas más limpias, con un tratamiento sencillo y ambulatorio.",
         intro="Las arañitas (telangiectasias) son pequeños vasos visibles, rojos o violeta. Con escleroterapia —microinyecciones de una sustancia que cierra el vaso— y, cuando conviene, láser, van desapareciendo de forma progresiva.",
         para=["Arañitas rojas o violeta en muslos y piernas", "Venitas azules pequeñas (reticulares)", "Quienes quieren mejorar la apariencia de sus piernas"],
         como=("30–45 minutos", "2 a 4 sesiones, cada 4–6 semanas", "Caminas de inmediato; medias de compresión unos días"),
         faq=[("¿Por qué necesito una ecografía antes?", "Porque muchas arañitas son la señal visible de un problema venoso más profundo. Si no se trata la causa, vuelven."),
              ("¿Duele la escleroterapia?", "Se usan agujas muy finas. Se siente como pequeños pinchazos."),
              ("¿Pueden volver a salir?", "Los vasos tratados no vuelven, pero pueden aparecer nuevos. Te enseñamos cómo prevenirlos.")]),
    dict(slug="varices", nombre="Várices", foto="vascular",
         h1="Várices: <em>tratamiento en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         linea="Más que estética: tus venas también hablan de tu salud.",
         intro="Las várices son venas dilatadas por insuficiencia venosa: la sangre no regresa bien al corazón. Con un diagnóstico preciso elegimos el tratamiento mínimamente invasivo adecuado, casi siempre ambulatorio y sin cirugía abierta.",
         para=["Venas abultadas o visibles en las piernas", "Pesadez, cansancio, calambres o hinchazón al final del día", "Antecedentes familiares de várices"],
         como=("Según la técnica", "Plan definido tras el eco-doppler", "Retomas actividades en pocos días"),
         faq=[("¿Las várices son solo estéticas?", "No siempre. Pueden avanzar y causar hinchazón, cambios en la piel o úlceras. Por eso vale la pena valorarlas."),
              ("¿Hay que operarse?", "Hoy la mayoría se trata con técnicas mínimamente invasivas en consultorio. Te explicamos las opciones según tu caso."),
              ("¿Qué pasa si no las trato?", "Depende del caso. En la valoración te decimos con claridad si es urgente o si puede esperar.")]),
    dict(slug="eco-doppler-venoso", nombre="Eco-doppler venoso", foto="vascular",
         h1="Eco-doppler venoso <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         # 9-nov-2026 (Search Console: 58 apariciones, puesto 8, 0 clics): título y descripción propios, con lo que la ficha ya afirma
         # 15-dic-2026 (T37, Search Console 16-nov a 13-dic: 82 apariciones, puesto 22,6; ya trae "precio de un doppler venoso"
         # y "donde hacen doppler venoso"): título y descripción con dónde y valor. El valor NO está publicado: se confirma por WhatsApp.
         titulo="Eco-doppler venoso en Pereira: cómo es, dónde y cómo pedirlo",
         desc="Una ecografía de las venas de las piernas para saber de dónde vienen las várices. 30 a 40 min, sin ayunas, en la Torre Médica Oval de Pereira.",
         linea="Ver cómo circula tu sangre antes de decidir nada.",
         intro="Una ecografía que muestra en tiempo real cómo funcionan las venas de tus piernas: si las válvulas cierran bien, dónde hay reflujo y cuál es el origen de las várices o arañitas. Es el mapa para un tratamiento acertado.",
         para=["Antes de tratar arañitas o várices", "Pesadez, hinchazón o dolor en piernas", "Seguimiento después de un tratamiento vascular"],
         como=("30–40 minutos", "Un examen", "Sin preparación ni recuperación"),
         faq=[("¿Duele?", "Es una ecografía: no lleva agujas ni radiación. Lo que se siente es el gel sobre la piel y la presión suave del transductor."),
              ("¿Tengo que ir en ayunas?", "No. Ven con ropa cómoda que permita descubrir las piernas."),
              ("¿Me entregan resultado?", "Sí, en la misma cita: sales con tu mapa venoso y sabiendo qué sigue.")]),
    dict(slug="cuperosis-y-rojeces", nombre="Cuperosis y rojeces", foto="retrato",
         h1="Cuperosis y rojeces: <em>tratamiento en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         linea="Donde la piel y los vasos se encuentran.",
         intro="Los vasitos visibles en nariz y mejillas, el enrojecimiento persistente y la rosácea tienen un componente vascular. Los tratamos con láser o luz pulsada y una rutina que calme la piel, uniendo nuestras dos especialidades.",
         para=["Vasitos visibles en nariz y mejillas", "Enrojecimiento persistente o rosácea", "Piel reactiva que se enrojece con facilidad"],
         como=("20–30 minutos", "2 a 4 sesiones, cada 4 semanas", "Rubor leve por algunas horas"),
         faq=[("¿La rosácea se cura?", "Se controla. Con tratamiento y cuidados, los brotes se reducen mucho."),
              ("¿Puedo tomar sol después?", "Hay que evitarlo unos días y usar protector siempre. Te damos indicaciones claras."),
              ("¿Sirve para pieles morenas?", "Ajustamos la tecnología y los parámetros a tu fototipo. Lo definimos en la valoración.")]),
]

TODOS = ESTETICA + VASCULAR

# pasos de la experiencia (home)
CAMINO = [
    ("Te escuchamos", "Conversamos sobre lo que quieres cuidar y lo que no quieres cambiar."),
    ("Evaluamos", "Analizamos tu piel, tu rostro o tus venas con criterio médico antes de recomendar."),
    ("Tu plan", "Te explicamos opciones, tiempos y costos. Decides con calma, sin presión."),
    ("Te acompañamos", "El cuidado continúa después de tu cita, con controles y seguimiento."),
]

PREGUNTAS_GENERALES = [
    ("¿La valoración tiene costo?", "Te lo confirmamos al agendar. En la valoración médica revisamos tu caso y definimos un plan, sin compromiso de hacerte ningún tratamiento."),
    ("¿Quién me atiende?", "Siempre un médico. Los procedimientos los realiza o supervisa directamente el equipo médico de la clínica."),
    ("¿Puedo hacerme un tratamiento el mismo día de la valoración?", "En muchos casos sí, si el médico lo considera adecuado y tú te sientes lista o listo para decidir."),
]

# ------------------------------------------------------------------ para escanear rápido
# 2 datos clave por tratamiento (tarjetas) + frase corta de para qué sirve
CLAVE = {
    "toxina-botulinica": ("Líneas de expresión", "20–30 min", "Sin incapacidad"),
    "acido-hialuronico": ("Volumen y contorno", "30–45 min", "Dura 9–18 meses"),
    "bioestimuladores": ("Firmeza y colágeno", "1–3 sesiones", "Cambio progresivo"),
    "skinboosters": ("Hidratación y luz", "3 sesiones", "Sin incapacidad"),
    "peelings-medicos": ("Manchas y textura", "30 min", "Serie de 3–6"),
    "microagujas": ("Cicatrices y poros", "45–60 min", "Rubor 24–48 h"),
    "manchas-y-melasma": ("Tono uniforme", "Plan por etapas", "Con seguimiento"),
    "limpieza-facial-medica": ("Piel limpia y sana", "60 min", "Sin incapacidad"),
    "aranitas-vasculares": ("Piernas más limpias", "30–45 min", "Caminas de inmediato"),
    "varices": ("Venas y pesadez", "Ambulatorio", "Sin cirugía abierta"),
    "eco-doppler-venoso": ("Diagnóstico preciso", "30–40 min", "Sin preparación"),
    "cuperosis-y-rojeces": ("Rojeces del rostro", "20–30 min", "2–4 sesiones"),
}


# ================================================================== SEO medicina estética (19-oct-2026)
# Estrategia: _agencia/estrategia.md. Solo medicina estética en Pereira.
ACTUALIZADO = "2026-10-27"          # fecha de la última revisión de las páginas fijas (va al sitemap)
AREA = ["Pereira", "Dosquebradas", "Santa Rosa de Cabal", "La Virginia", "Cartago"]

# Por tratamiento de estética: título y descripción para Google, h1 visible (opcional),
# secciones largas (h2, html) y preguntas reales de Google que se suman a las de la página.
SEO = {
    "toxina-botulinica": dict(
        titulo="Toxina botulínica en Pereira · The Skin Haus",   # 31-dic-2026 (T50): sin la marca (Res. 1896/2023)
        desc="Toxina botulínica en Pereira con criterio médico: frente, entrecejo y patas de gallo en 20–30 minutos y sin incapacidad. Valoración en la Torre Médica Oval.",
        h1="Toxina botulínica <em>en Pereira</em>",
        secciones=[
            ("¿Por qué decimos toxina botulínica?",
             "<p>Porque es el nombre del medicamento. Botox® es una marca registrada de toxina botulínica tipo A, y por eso en Pereira mucha gente lo llama así. Existen otras marcas con registro sanitario.</p>"
             "<p>Lo que de verdad importa no es el nombre de la caja: es que el producto tenga registro INVIMA, que lo aplique un médico y que la dosis se decida después de ver cómo se mueve tu cara. En la valoración te decimos qué producto usamos y por qué.</p>"),
            ("Cómo es tu cita de toxina botulínica en Pereira",
             "<p>Primero conversamos y miramos tus gestos: cómo levantas las cejas, cómo frunces, cómo sonríes. Con eso decidimos dónde y cuánto. Luego limpiamos la piel y aplicamos con agujas muy finas, en pocos minutos.</p>"
             "<p>La cita completa toma de 20 a 30 minutos y vuelves a tu día de inmediato, así que cabe a la hora del almuerzo o al salir del trabajo. El efecto empieza a notarse entre el día 3 y el 7 y a las dos semanas te vemos en control.</p>"),
            ("Cuidados después de la aplicación",
             "<p>Las primeras horas evita acostarte, hacer ejercicio intenso y masajear la zona tratada. Si al día siguiente no ves nada, es normal: la toxina necesita unos días para actuar. Te damos las indicaciones por escrito.</p>"
             "<p>Si quieres el detalle, lee <a href=\"blog/que-no-hacer-despues-del-botox\">qué no hacer después de la aplicación</a> y <a href=\"blog/cuanto-dura-el-botox\">cuánto dura la toxina botulínica</a>, mes a mes.</p>"),
            ("Lo que la toxina botulínica no hace",
             "<p>No rellena ni levanta: relaja. Las arrugas que se ven con la cara quieta, los surcos o la pérdida de volumen se trabajan mejor con <a href=\"acido-hialuronico\">ácido hialurónico</a> o <a href=\"bioestimuladores\">bioestimuladores</a>. Si es tu caso, te lo decimos en la valoración en vez de poner más toxina.</p>"),
        ],
        faq=[("¿Cuánto vale una sesión de toxina botulínica en Pereira?", "Depende de las zonas que tratemos y de la cantidad de producto que necesita tu musculatura. Te damos el valor exacto en la valoración, antes de empezar, para que decidas con toda la información. Si estás comparando, lee <a href=\"blog/precio-del-botox-en-pereira\">cómo comparar precios de toxina botulínica en Pereira</a>."),
             ("¿Cuánto dura el efecto de la toxina botulínica en la cara?", "Por lo general se repite cada 4 a 6 meses. Cuánto te dura a ti depende de tu musculatura, la zona tratada y tus hábitos."),
             ("¿Hay distintas marcas de toxina botulínica?", "Sí. Botox® es una marca registrada de toxina botulínica tipo A. Hay otras marcas con registro sanitario; lo importante es que el producto sea legal y lo aplique un médico.")]),

    "acido-hialuronico": dict(
        titulo="Ácido hialurónico en Pereira: labios, ojeras y pómulos",
        h1="Ácido hialurónico <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
        desc="Ácido hialurónico en Pereira para labios, ojeras, pómulos, mentón y mandíbula. Resultados que duran de 9 a 18 meses según la zona y que se pueden revertir.",
        secciones=[
            ("¿Para qué zonas sirve el ácido hialurónico?",
             "<ul><li><strong><a href=\"relleno-de-labios\">Labios</a>.</strong> Definir el contorno, hidratar o dar un volumen sutil.</li>"
             "<li><strong><a href=\"tratamiento-de-ojeras\">Ojeras</a>.</strong> Suavizar la sombra cuando la ojera es un hundimiento.</li>"
             "<li><strong>Pómulos y sienes.</strong> Devolver soporte donde el rostro lo fue perdiendo.</li>"
             "<li><strong>Mentón y mandíbula.</strong> Perfilar y dar proporción al tercio inferior.</li></ul>"
             "<p>Cuando el objetivo es el rostro completo y no una zona suelta, lo planeamos como una <a href=\"armonizacion-facial\">armonización facial</a>.</p>"),
            ("¿Cuánto ácido hialurónico voy a necesitar?",
             "<p>Se habla mucho de “1 ml”, que es una jeringa pequeña. Cuánto hace falta depende de la zona, de cuánto soporte perdiste y del resultado que buscas. Por eso no cotizamos por mililitro a ciegas: primero miramos tu rostro en reposo y en movimiento, y luego te proponemos un plan.</p>"
             "<p>Nuestro criterio es sencillo: menos, mejor puesto. Preferimos quedarnos cortos y completar después que pasarnos.</p>"),
            ("Antes de un evento",
             "<p>Puede haber inflamación leve o algún morado durante 24 a 72 horas. Si tienes un grado, un matrimonio o una foto importante, agenda con un margen de por lo menos dos semanas.</p>"
             "<p>Y si alguna vez hiciera falta, el ácido hialurónico se puede disolver con una enzima llamada hialuronidasa. Es una de las razones por las que lo preferimos para empezar.</p>"),
        ],
        faq=[("¿Cuánto dura el ácido hialurónico?", "Entre 9 y 18 meses, según la zona, el producto y cómo lo procesa tu cuerpo. En las zonas con mucho movimiento, como los labios, suele durar menos."),
             ("¿Cuánto cobran por inyectar ácido hialurónico en Pereira?", "Depende de las zonas y de la cantidad de producto que necesites. Te damos el valor exacto en la valoración, después de ver tu rostro y antes de empezar.")]),

    "bioestimuladores": dict(
        titulo="Bioestimuladores de colágeno en Pereira: 1 a 3 sesiones",   # 13-nov-2026: antes "… · The Skin Haus"; no tocar antes del 4-dic-2026
        h1="Bioestimuladores de colágeno <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
        desc="Bioestimuladores de colágeno en Pereira (ácido poliláctico e hidroxiapatita de calcio) para flacidez y firmeza. Un cambio progresivo que dura de 12 a 24 meses.",
        secciones=[
            ("Sculptra, Radiesse y otros nombres que has oído",
             "<p>Quizás los conoces por sus marcas. Sculptra es ácido poliláctico y Radiesse es hidroxiapatita de calcio: dos sustancias distintas que tienen algo en común, hacen que tu propia piel fabrique colágeno nuevo.</p>"
             "<p>No hay uno mejor que otro en general. Cuál conviene depende de tu piel, de la zona y de si buscas sobre todo firmeza o también un poco de soporte. En la valoración te decimos cuál usaríamos en tu caso y por qué.</p>"),
            ("¿Para quién es y para quién no?",
             "<p>Es una buena opción si notas flacidez leve o moderada, la piel más delgada o un rostro que se sostiene menos que antes. También en cuello o en zonas del cuerpo.</p>"
             "<p>Si la flacidez es marcada, ningún inyectable reemplaza una cirugía, y te lo vamos a decir con claridad.</p>"),
            ("¿Cuándo se ven los resultados?",
             "<p>El colágeno tarda en formarse. Los cambios se empiezan a notar hacia la semana 6 a 8 y siguen mejorando durante meses. Por eso se planean de 1 a 3 sesiones, separadas de 4 a 8 semanas.</p>"
             "<p>Es un tratamiento para quien prefiere verse mejor poco a poco, sin un “cambio” de un día para otro.</p>"),
        ],
        faq=[("¿Qué es mejor, Sculptra o Radiesse?", "Ninguno es mejor en general. Son sustancias distintas que estimulan colágeno; cuál conviene depende de tu piel, la zona y el objetivo. Lo definimos en la valoración."),
             ("¿Cuánto duran los bioestimuladores en la cara?", "Entre 12 y 24 meses, según el producto, tu piel y tus hábitos.")]),

    "skinboosters": dict(
        titulo="Skinbooster en Pereira: piel hidratada y luminosa",
        h1="Skinboosters <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
        desc="Skinboosters en Pereira para piel opaca o sin brillo: 3 sesiones cada 3 a 4 semanas, sin cambiar volúmenes. Valoración: $150.000, que se abonan al tratamiento.",   # 7-dic-2026: antes "microinyecciones de ácido hialurónico ligero…"; el título no se toca
        secciones=[
            ("¿Skinbooster o Profhilo?",
             "<p>Profhilo es una de las marcas más conocidas de este tipo de tratamiento. Otros skinboosters combinan ácido hialurónico con vitaminas y aminoácidos. Todos buscan lo mismo: mejorar la calidad de la piel, no cambiar la forma de tu cara.</p>"
             "<p>En la valoración miramos tu piel y te decimos qué producto conviene y cuántas sesiones necesitas.</p>"),
            ("Si es para un evento, empieza con tiempo",
             "<p>La serie inicial son 3 sesiones con 3 a 4 semanas entre una y otra: unos dos meses en total. Si es para un grado, un matrimonio o diciembre, lo ideal es empezar con ese margen.</p>"
             "<p>Después, un mantenimiento cada seis meses ayuda a sostener el resultado.</p>"),
        ],
        faq=[("¿Cuánto tiempo dura el efecto del skinbooster?", "Con la serie inicial de 3 sesiones y un mantenimiento cada seis meses, la mejoría se sostiene. Sin mantenimiento, la piel vuelve poco a poco a su estado anterior."),
             ("¿Cuántas sesiones de skinbooster necesito?", "Normalmente 3, cada 3 a 4 semanas, y luego mantenimiento semestral. Lo ajustamos según tu piel.")]),

    "peelings-medicos": dict(
        titulo="Peeling químico en Pereira: manchas, poros y acné",
        h1="Peelings médicos <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
        desc="Peelings médicos en Pereira elegidos para tu tipo de piel: manchas, textura, poros y marcas de acné. Desde peelings suaves sin descamación hasta más profundos.",
        secciones=[
            ("Los tipos de peeling",
             "<p>Los peelings se suelen dividir en superficiales, medios y profundos, según hasta qué capa de la piel actúan. A más profundidad, más descamación y más días de cuidado.</p>"
             "<p>Elegimos el ácido y la intensidad según tu piel, tu tono y tu agenda. Si tienes una semana ocupada, hay opciones que casi no se notan.</p>"),
            ("Peeling y sol: la regla que no se negocia",
             "<p>Durante la serie la piel queda más sensible al sol. El protector solar todos los días, también cuando está nublado, es parte del tratamiento. En temporadas de mucho sol preferimos opciones más suaves.</p>"),
        ],
        faq=[("¿Cuántas sesiones de peeling necesito?", "Lo habitual es una serie de 3 a 6 sesiones, cada 2 a 4 semanas. Depende de lo que queremos mejorar."),
             ("¿Cuáles son los tipos de peeling?", "Superficiales, medios y profundos, según hasta qué capa de la piel actúan. En la valoración elegimos el que conviene a tu piel.")]),

    "microagujas": dict(
        titulo="Microagujas o dermapen en Pereira · The Skin Haus",
        desc="¿Cicatrices de acné o poros que se notan? Microagujas en Pereira: 3 a 5 sesiones cada 4 semanas, 45 a 60 min y rubor de 24 a 48 h. Sin acné activo.",
        h1="Microagujas en Pereira <em>(dermapen)</em>",
        secciones=[
            ("Microagujas, dermapen o microneedling",
             "<p>Son nombres para lo mismo. Dermapen es una marca de dispositivo muy conocida, y “microneedling” es el término en inglés. La idea es crear microcanales controlados para que la piel active su propia reparación.</p>"),
            ("Qué esperar, sesión a sesión",
             "<p>La mejoría es gradual: la piel se ve más uniforme después de cada sesión y el cambio se acumula. Para <a href=\"cicatrices-de-acne\">cicatrices de acné</a> profundas lo combinamos con otros tratamientos, y te decimos desde el inicio hasta dónde se puede llegar.</p>"
             "<p>Si tienes acné activo, primero tratamos eso. Hacer microagujas sobre un brote no es buena idea.</p>"),
        ],
        faq=[("¿Qué tan efectivo es el dermapen en la cara?", "Mejora textura, poros y cicatrices de forma progresiva, a lo largo de varias sesiones. No borra las cicatrices: las suaviza."),
             ("¿Qué riesgos tiene el dermapen?", "Enrojecimiento y sensibilidad por 24 a 48 horas. Con mala técnica o poca higiene puede haber infección o manchas; por eso se hace en consultorio, con material estéril y sin acné activo.")]),

    "manchas-y-melasma": dict(
        titulo="Tratamiento de manchas y melasma en Pereira · The Skin Haus",
        h1="Manchas y melasma: <em>tratamiento en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
        desc="Tratamiento de manchas en la cara y melasma en Pereira con un plan por etapas: diagnóstico, cuidado en casa, peelings y tecnologías según tu tipo de mancha.",
        secciones=[
            ("No todas las manchas son iguales",
             "<ul><li><strong>Melasma.</strong> Manchas en frente, mejillas o bigote, muy ligadas a las hormonas y al sol.</li>"
             "<li><strong>Manchas por sol o por la edad.</strong> Aparecen en las zonas más expuestas con los años.</li>"
             "<li><strong>Marcas que deja el acné.</strong> Manchas oscuras o rojizas donde hubo un brote.</li></ul>"
             "<p>Cada una se trata distinto. Usar el método equivocado puede oscurecer una mancha, por eso el diagnóstico va primero.</p>"),
            ("¿Qué es lo más efectivo para el melasma?",
             "<p>La constancia. Protector solar todos los días, una rutina en casa bien elegida y tratamientos en consultorio por etapas, como <a href=\"peelings-medicos\">peelings médicos</a>. El melasma se controla y mejora mucho, pero no se cura: necesita mantenimiento. Desconfía de las promesas de quitarlo para siempre.</p>"),
            ("¿Qué médico trata las manchas de la cara?",
             "<p>Las manchas se tratan en medicina estética y en dermatología. Si en la valoración vemos una lesión que debe revisar un dermatólogo, por ejemplo un lunar que cambió de forma o de color, te lo decimos y te orientamos.</p>"),
        ],
        faq=[("¿Qué especialista quita las manchas de la cara?", "Un médico con formación en piel: medicina estética o dermatología. Lo importante es que primero diagnostique qué tipo de mancha tienes."),
             ("¿Por qué me salen manchas en la cara?", "Por el sol, por cambios hormonales, por inflamación (<a href=\"blog/manchas-que-deja-el-acne\">como el acné</a>) o por la edad. Muchas veces se suman varias causas.")]),

    "limpieza-facial-medica": dict(
        titulo="Limpieza facial profunda en Pereira · The Skin Haus",
        h1="Limpieza facial médica <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
        desc="Limpieza facial médica en Pereira: extracción cuidadosa, exfoliación, activos según tu piel e hidratación, en 60 minutos. Ideal cada 4 a 6 semanas.",
        secciones=[
            ("¿Qué incluye la limpieza facial?",
             "<ol><li>Revisión de tu piel para elegir los productos.</li><li>Limpieza y exfoliación.</li>"
             "<li>Extracción cuidadosa de puntos negros y poros obstruidos.</li><li>Activos según lo que tu piel necesita.</li>"
             "<li>Hidratación para cerrar.</li></ol><p>Son unos 60 minutos y vuelves a tu día de inmediato.</p>"),
            ("Limpieza médica o limpieza de spa",
             "<p>Las dos pueden sentirse bien. La diferencia es el criterio: la nuestra la hace personal entrenado bajo supervisión médica, se ajusta a tu diagnóstico y, si hay acné activo, te orientamos también con el manejo médico.</p>"
             "<p>Además es un buen punto de partida para preparar la piel antes de otros tratamientos.</p>"),
        ],
        faq=[("¿Cada cuánto debo hacerme una limpieza facial?", "Cada 4 a 6 semanas como mantenimiento. Si tu piel es grasa o tiene tendencia al acné, puede ser con más frecuencia; te lo decimos según tu piel."),
             ("¿Cuánto vale una limpieza facial en Pereira?", "Te damos el valor al agendar. Incluye la revisión de tu piel y los activos que elegimos para ti.")]),
}

# Páginas nuevas por búsqueda (19-oct-2026): mismos campos que ESTETICA + "padre" (página de la que dependen).
# Solo tratamientos que la web ya ofrecía dentro de ESTETICA.
BUSQUEDAS = [
    dict(slug="relleno-de-labios", nombre="Relleno de labios", foto="retrato", padre="acido-hialuronico",
         linea="Labios definidos e hidratados, que siguen pareciendo tuyos.",
         intro="Con ácido hialurónico podemos definir el contorno, dar un poco de volumen o simplemente hidratar en profundidad. Trabajamos en poca cantidad y respetando la proporción de tu boca con el resto de tu cara.",
         para=["Labios finos o que perdieron volumen con los años", "Contorno poco definido o asimetrías leves", "Labios resecos que quieres hidratar sin agrandar"],
         como=("30–45 minutos", "Una sesión", "Inflamación leve 24–72 horas"),
         faq=[("¿Cuánto cobran por un relleno de labios en Pereira?", "Depende de la cantidad de producto y de lo que buscamos: hidratar, definir o dar volumen. Te damos el valor exacto en la valoración, antes de empezar. La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
              ("¿Cuánto dura el relleno de labios?", "Varios meses. En los labios suele durar menos que en otras zonas porque es una zona con mucho movimiento. Te damos una referencia según el producto y tu caso."),
              ("¿Se puede revertir?", "Sí. El ácido hialurónico se puede disolver con una enzima (hialuronidasa) si alguna vez fuera necesario."),
              ("¿Se va a notar que me hice algo?", "La idea es que se note que te ves bien, no qué te hiciste. Empezamos con poca cantidad y, si hace falta, completamos después.")],
         titulo="Relleno de labios en Pereira: natural, reversible, 30–45 min",
         h1="Relleno de labios <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         desc="Relleno de labios en Pereira: natural y reversible, en 30 a 45 minutos. Tu valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona al tratamiento.",   # 7-dic-2026: antes sin el valor de la valoración (busca "labios pereira precio", puesto 3); el título no se toca
         secciones=[
             ("Relleno de labios natural en Pereira",
              "<p>Si lo que te frena es el miedo a que se note, empecemos por ahí. Un relleno de labios no tiene que ser “más boca”. Puede ser solo perfilar el borde, corregir una asimetría leve o devolver hidratación a unos labios que se ven secos.</p>"
              "<p>Antes de poner producto miramos tu cara completa: la nariz, el mentón, cómo sonríes. La boca tiene que verse en armonía con todo lo demás.</p>"),
             ("Definir, hidratar o dar volumen",
              "<ul><li><strong>Definir.</strong> Marcar el contorno para que el labio se vea más nítido.</li>"
              "<li><strong>Hidratar.</strong> Mejorar la textura y las líneas finas sin cambiar el tamaño.</li>"
              "<li><strong>Volumen sutil.</strong> Un poco más de cuerpo, en poca cantidad.</li></ul>"
              "<p>Muchas veces es una mezcla de las tres. Lo definimos juntos en la valoración.</p>"),
             ("Antes de un evento",
              "<p>Los labios se pueden inflamar durante 24 a 72 horas y a veces aparece un pequeño morado. Si tienes una fecha importante, agenda con por lo menos dos semanas de margen. Y si es tu primera vez, mejor todavía con más tiempo.</p>"),
         ]),

    dict(slug="tratamiento-de-ojeras", nombre="Tratamiento de ojeras", foto="facial", padre="acido-hialuronico",
         linea="Una mirada más luminosa, sin cambiar tu expresión.",
         intro="No todas las ojeras son iguales. Cuando la ojera es un hundimiento debajo del ojo, el ácido hialurónico puede suavizar esa sombra. Cuando es pigmento o una bolsa, la solución es otra, y te lo decimos.",
         para=["Ojera hundida que da aspecto de cansancio", "Sombra marcada entre el párpado y la mejilla", "Quienes quieren una mirada más fresca sin cirugía"],
         como=("30–45 minutos", "Una sesión", "Inflamación leve 24–72 horas"),
         faq=[("¿El ácido hialurónico quita las ojeras oscuras?", "Si lo oscuro es pigmento, no. El ácido hialurónico mejora la sombra que produce un hundimiento. Para el pigmento hay otros tratamientos, como peelings o manejo de manchas."),
              ("¿Cuánto dura el tratamiento de ojeras?", "El ácido hialurónico dura de 9 a 18 meses según la zona y la persona. Te damos una referencia para tu caso en la valoración."),
              ("¿Es seguro rellenar las ojeras?", "Es una zona delicada que pide experiencia, poca cantidad y buena técnica. Todo procedimiento tiene riesgos; por eso lo hace un médico después de valorarte.")],
         titulo="Tratamiento de ojeras en Pereira · The Skin Haus",
         h1="Tratamiento de ojeras <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         desc="Tratamiento de ojeras en Pereira: si es hundida, el ácido hialurónico suaviza la sombra en 30–45 min. Valoración: $150.000, que se abonan al tratamiento.",   # 7-dic-2026: antes "Si es pigmento o bolsa, te decimos qué sirve."; el título no se toca
         secciones=[
             ("¿Qué tipo de ojera tienes?",
              "<ul><li><strong>Hundida.</strong> Un surco entre el párpado y la mejilla que hace sombra. Es la que mejor responde al ácido hialurónico.</li>"
              "<li><strong>Pigmentada.</strong> La piel es más oscura en esa zona. Se trabaja como una mancha, con <a href=\"manchas-y-melasma\">manejo de manchas</a>.</li>"
              "<li><strong>Bolsa.</strong> Un abultamiento debajo del ojo. Rellenar puede empeorarla; a veces la respuesta es una cirugía de párpados y te orientamos.</li></ul>"
              "<p>Muchas personas tienen una mezcla. Por eso la valoración pesa tanto aquí.</p>"),
             ("Por qué preferimos poca cantidad",
              "<p>La piel debajo del ojo es fina y cualquier exceso se nota. Trabajamos con poco producto, en el plano correcto, y preferimos completar después que pasarnos. El objetivo es que te veas natural, con tus mismos rasgos.</p>"
              "<p>Y a veces la ojera no se trata solo en la ojera: si el rostro en general se sostiene menos, el plan puede empezar por devolver soporte en el pómulo con <a href=\"acido-hialuronico\">ácido hialurónico</a> o firmeza a la piel con <a href=\"bioestimuladores\">bioestimuladores de colágeno</a>. Lo definimos en la valoración.</p>"),   # 7-dic-2026: enlace a bioestimuladores
         ]),

    dict(slug="armonizacion-facial", nombre="Armonización facial", foto="retrato", padre="acido-hialuronico",
         linea="Proporción, no volumen. Que tu rostro se vea en equilibrio.",
         intro="Armonizar es mirar el rostro completo antes de tocar una sola zona. A veces es un poco de soporte en el pómulo, otras definir el mentón o relajar una línea de expresión. El plan se arma por etapas y con poca cantidad.",
         para=["Quienes sienten su rostro cansado o desproporcionado", "Perfil con mentón o mandíbula poco definidos", "Quienes quieren un plan completo, no un tratamiento suelto"],
         como=("Plan por etapas", "Sesiones según el plan", "Según los tratamientos elegidos"),
         faq=[("¿Cuánto cuesta una armonización facial en Pereira?", "Depende del plan: qué zonas, qué tratamientos y cuánto producto. Te damos el valor en la valoración, por etapas, para que decidas con calma."),
              ("¿Se hace todo en una sola cita?", "No necesariamente. Muchas veces conviene hacerlo por etapas: así el cambio es gradual y podemos ajustar en el control."),
              ("¿Se ve natural?", "Ese es el objetivo. No buscamos cambiar quién eres, sino que tu rostro se vea en proporción y natural.")],
         titulo="Armonización facial en Pereira: natural y por etapas",
         h1="Armonización facial <em>en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         desc="Armonización facial en Pereira: un plan por etapas con ácido hialurónico, bótox o bioestimuladores, pensado para tu proporción y no para cambiar quién eres.",
         secciones=[
             ("Qué puede incluir una armonización facial",
              "<ul><li><strong><a href=\"acido-hialuronico\">Ácido hialurónico</a></strong> para pómulos, mentón, mandíbula o <a href=\"relleno-de-labios\">labios</a>.</li>"
              "<li><strong><a href=\"toxina-botulinica\">Toxina botulínica</a></strong> para relajar líneas de expresión.</li>"
              "<li><strong><a href=\"bioestimuladores\">Bioestimuladores</a></strong> para firmeza y calidad de piel.</li>"
              "<li><strong><a href=\"skinboosters\">Skinboosters</a></strong> para hidratación y luz.</li></ul>"
              "<p>No siempre hacen falta todos. Muchas veces dos cosas bien elegidas hacen más que cinco.</p>"),
             ("Lo que no hacemos",
              "<p>No copiamos rostros de redes sociales ni ponemos producto para “llenar”. Evitamos los excesos y los resultados genéricos. Si algo no te va a favorecer, te lo decimos aunque lo traigas en la lista.</p>"),
             ("Cómo empieza una armonización facial en Pereira",
              "<p>Con una valoración presencial: miramos tu rostro de frente, de perfil y en movimiento, conversamos sobre lo que quieres cuidar y lo que no quieres cambiar, y te proponemos un plan por etapas con tiempos y costos claros.</p>"),
         ]),

    dict(slug="hiperhidrosis", nombre="Hiperhidrosis", foto="manos", padre="toxina-botulinica",
         linea="Toxina botulínica para el sudor excesivo de axilas y manos.",
         intro="Cuando el sudor de axilas o manos no depende del calor ni del ejercicio y te cambia la forma de vestirte o de saludar, la toxina botulínica puede reducirlo de forma temporal, actuando sobre la señal que activa las glándulas del sudor.",
         para=["Sudor excesivo en axilas que mancha la ropa", "Manos que sudan aunque no haga calor", "Quienes ya probaron antitranspirantes sin resultado"],
         como=("Una cita corta", "Una sesión; el efecto dura meses", "Vuelves a tu día de inmediato"),
         faq=[("¿Duele la toxina botulínica para el sudor?", "Son punciones muy finas y superficiales. En las manos la zona es más sensible; te explicamos antes cómo manejamos la molestia."),
              ("¿Cuánto dura el efecto de la toxina botulínica en las axilas?", "Varios meses. Cuando el sudor vuelve a aumentar, se repite. Te damos una referencia según la zona en la valoración."),
              ("¿Dejo de sudar en todo el cuerpo?", "No. Solo disminuye el sudor en la zona tratada; el resto del cuerpo sigue regulando la temperatura normalmente.")],
         titulo="Hiperhidrosis en Pereira: toxina botulínica para el sudor",   # 31-dic-2026 (T50): sin la marca
         h1="Hiperhidrosis: <em>tratamiento en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         desc="Hiperhidrosis en Pereira: la toxina botulínica reduce el sudor excesivo de axilas y manos de forma temporal, en una cita corta y sin incapacidad.",
         secciones=[
             ("Cómo funciona",
              "<p>La <a href=\"toxina-botulinica\">toxina botulínica</a> se aplica con agujas muy finas en la piel de la zona que suda. Actúa sobre la señal nerviosa que activa las glándulas del sudor, y la sudoración en esa zona baja durante meses.</p>"
              "<p>No es permanente: cuando el efecto pasa, se repite.</p>"),
             ("Cuándo conviene revisar otra causa primero",
              "<p>Si el sudor empezó de repente, es en todo el cuerpo, aparece de noche o viene con otros síntomas como fiebre o pérdida de peso, puede tener otra causa y hay que revisarla antes. En la valoración te lo preguntamos y, si hace falta, te orientamos con el especialista adecuado.</p>"),
         ]),

    dict(slug="cicatrices-de-acne", nombre="Cicatrices de acné", foto="piel", padre="microagujas",
         linea="Mejorar la textura que dejó el acné, paso a paso.",
         intro="Las marcas del acné no son todas iguales: hay hundimientos, textura irregular y manchas oscuras o rojizas. Por eso las tratamos combinando microagujas, peelings y manejo de manchas, en un plan por etapas y con metas realistas.",
         para=["Cicatrices hundidas o textura irregular", "Marcas oscuras o rojizas que dejó el acné", "Poros dilatados después de años de acné"],
         como=("45–60 minutos por sesión", "3 a 5 sesiones, cada 4 semanas", "Rubor tipo sol 24–48 horas"),
         faq=[("¿Se pueden quitar del todo las cicatrices de acné?", "Casi nunca del todo. Lo que sí se logra es suavizarlas de forma visible y mejorar la textura. Te decimos desde el inicio qué esperar en tu caso."),
              ("¿Cuántas sesiones necesito?", "Con microagujas, normalmente de 3 a 5 sesiones cada 4 semanas, a veces combinadas con peelings. Depende del tipo y la profundidad de las cicatrices."),
              ("¿Sirve si tengo la piel morena?", "Sí, eligiendo bien la técnica y preparando la piel. Por eso valoramos antes de empezar.")],
         titulo="Tratamiento de cicatrices de acné en Pereira · The Skin Haus",
         h1="Cicatrices de acné: <em>tratamiento en Pereira</em>",   # 7-nov-2026: Pereira también en el título visible
         desc="Tratamiento de cicatrices de acné en Pereira con microagujas, peelings y manejo de manchas: un plan por etapas de 3 a 5 sesiones, con metas realistas.",
         secciones=[
             ("¿Cicatriz o mancha?",
              "<p>Una cicatriz cambia la textura: se siente o se ve como un hundimiento. Una mancha cambia el color: la piel está lisa, pero más oscura o rojiza. Las cicatrices se trabajan con <a href=\"microagujas\">microagujas</a>; las manchas, con <a href=\"peelings-medicos\">peelings</a> y <a href=\"manchas-y-melasma\">manejo de manchas</a>. Casi siempre hay de las dos.</p>"),
             ("Primero, el acné activo",
              "<p>Si todavía tienes brotes, empezamos por controlarlos. Tratar cicatrices sobre un acné activo no funciona bien y puede irritar la piel.</p>"),
             ("Qué se puede esperar",
              "<p>La mejoría es progresiva y se acumula sesión a sesión. No borramos cicatrices: las suavizamos para que la piel se vea más uniforme. Con esa meta clara, el tratamiento se disfruta más y se abandona menos.</p>"),
         ]),
]

CLAVE.update({
    "relleno-de-labios": ("Definición e hidratación", "30–45 min", "Reversible"),
    "tratamiento-de-ojeras": ("Mirada más luminosa", "30–45 min", "Según tu ojera"),
    "armonizacion-facial": ("Proporción y equilibrio", "Plan por etapas", "Resultado natural"),
    "hiperhidrosis": ("Sudor excesivo", "Cita corta", "Sin incapacidad"),
    "cicatrices-de-acne": ("Textura y marcas", "3–5 sesiones", "Plan por etapas"),
})

# preguntas de la página /medicina-estetica
PREGUNTAS_ESTETICA = [
    ("¿Qué es la medicina estética?", "Es la rama de la medicina que trata la calidad de la piel, las arrugas, la pérdida de volumen y las manchas con procedimientos mínimamente invasivos, como la toxina botulínica, el ácido hialurónico o los peelings, siempre después de una valoración médica."),
    ("¿Quién me atiende en The Skin Haus?", "Siempre un médico. Los procedimientos los realiza o supervisa directamente el equipo médico de la clínica, en la Torre Médica Oval de Pereira."),
    ("¿Atienden pacientes de Dosquebradas y Santa Rosa de Cabal?", "Sí. Estamos en la Torre Médica Oval, en Pereira, y atendemos a pacientes de toda el área: Dosquebradas, Santa Rosa de Cabal, La Virginia y Cartago."),
    ("¿Puedo hacerme el tratamiento el mismo día de la valoración?", "En muchos casos sí, si el médico lo considera adecuado y tú te sientes lista o listo para decidir."),
]

# Médico vascular (confirmado por Laura 19-oct-2026: es el mismo de Seravena, Medellín). Perfil completo en Seravena.
MEDICO_VASCULAR = dict(
    nombre="Dr. José David Puerta Rojas",
    titulo="Médico internista · Subespecialista en medicina vascular",
    perfil="https://www.clinicaseravena.com/dr-jose-david-puerta-rojas",
    doctoralia="https://www.doctoralia.co/perfil/jose-david-puerta-rojas",
)

# ---------------------------------------------------------------- ampliación de páginas cortas (19-oct-2026)
SEO["skinboosters"]["secciones"] += [
    ("Qué se siente y qué cuidar después",
     "<p>Son microinyecciones superficiales repartidas en la zona. Se sienten como pinchazos pequeños y rápidos. Después pueden quedar unas pápulas, como granitos de agua, que desaparecen en 24 a 48 horas.</p>"
     "<p>Ese día evita el maquillaje por 12 horas y el sol directo por unos días. Te damos las indicaciones por escrito para que no tengas que acordarte de memoria.</p>"),
    ("Para quién no es",
     "<p>Si lo que buscas es levantar o rellenar, el skinbooster se queda corto: no aporta volumen. Para eso existen el <a href=\"acido-hialuronico\">ácido hialurónico</a> o los <a href=\"bioestimuladores\">bioestimuladores</a>, y muchas veces se combinan. En la valoración te decimos qué tiene sentido para tu piel.</p>"),
]
SEO["skinboosters"]["faq"] += [
    ("¿Duele el skinbooster?", "Son pinchazos pequeños y rápidos. La mayoría lo tolera bien; si tu piel es sensible, te explicamos antes cómo manejamos la molestia."),
]

SEO["peelings-medicos"]["secciones"] += [
    ("Antes y después de tu peeling",
     "<p>Antes, a veces preparamos la piel unas semanas con productos en casa, sobre todo si hay manchas o si tu piel es morena. Después, la regla es simple: hidratar, no arrancar la piel que se descama y usar protector solar todos los días.</p>"
     "<p>Según la profundidad, puedes no notar descamación o tener alrededor de una semana de piel pelándose. Te decimos qué esperar antes de empezar, para que lo planees con tu agenda.</p>"),
    ("¿Peeling o microagujas?",
     "<p>El peeling trabaja mejor el color y la superficie: manchas, tono apagado, poros. Las <a href=\"microagujas\">microagujas</a> trabajan mejor la textura: cicatrices y firmeza. Para <a href=\"cicatrices-de-acne\">cicatrices de acné</a> muchas veces se combinan en un mismo plan.</p>"),
]
SEO["peelings-medicos"]["faq"] += [
    ("¿Puedo hacerme un peeling si tengo melasma?", "Sí, con el ácido y la intensidad correctos y con protección solar estricta. El melasma se trata con cuidado porque un método equivocado puede oscurecerlo; por eso valoramos primero."),
]

# limpieza-facial-medica: "Si tienes acné" y "Una buena forma de empezar" pasaron al bloque del 23-dic-2026 (T39), más abajo.

SEO["microagujas"]["secciones"] += [
    ("Cuidados después de la sesión",
     "<p>La piel queda roja, como después de un día de sol, por 24 a 48 horas. Puedes maquillarte después de 24 horas con productos limpios. Evita el sol, el ejercicio intenso y las piscinas los primeros días, y usa protector solar todos los días.</p>"),
]
SEO["microagujas"]["faq"] += [
    ("¿Cuántas sesiones de dermapen necesito?", "Normalmente de 3 a 5 sesiones, separadas 4 semanas. Depende de lo que queremos mejorar: no es lo mismo afinar poros que suavizar cicatrices profundas."),
]

# ---------------------------------------------------------------- plan orgánico (13-nov-2026)
# Qué muestra Google en Pereira el 13-nov-2026 ("Más preguntas": cuánto vale / cuánto cobran) y qué contestan las
# páginas que salen arriba: el valor y el "dónde". Aquí se contesta sin cifras (qué define el valor) y con la
# dirección que ya publica la web. Todo sale de este archivo y de _agencia/hechos.md §A y §B. Detalle y fechas en
# _agencia/search-console.md ("Plan orgánico 13-nov-2026"). No tocar estas páginas antes del 4-dic-2026.
_DRA = '<a href="dra-valeria-enciso">Dra. Valeria Enciso</a>'

SEO["bioestimuladores"]["secciones"] += [
    ("Bioestimuladores en Pereira: cómo es la cita",
     "<p>Empieza con una valoración presencial en la Torre Médica Oval, en Pinares. Miramos tu piel, dónde notas la flacidez y qué esperas ver. Con eso definimos qué producto conviene y cuántas sesiones tendría tu plan, que suelen ser de 1 a 3.</p>"
     "<p>La aplicación toma entre 40 y 60 minutos. Puedes salir con enrojecimiento o sensibilidad por 1 a 3 días, así que mejor no la dejes para la víspera de una fecha importante. Si vienes desde Dosquebradas o Santa Rosa de Cabal, pregunta de una vez cuántas citas son y organizas los viajes.</p>"),
]
SEO["bioestimuladores"]["faq"] += [
    ("¿Cuánto valen los bioestimuladores de colágeno en Pereira?", "Depende del producto, de la zona y de cuántas sesiones necesite tu piel, que suelen ser de 1 a 3. El valor exacto te lo damos en la valoración, antes de empezar. Pregunta por el plan completo y no solo por la primera sesión. La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
    ("¿Dónde ponerse bioestimuladores en Pereira?", "Con un médico que te valore en persona y con un producto con registro INVIMA que puedas verificar. En The Skin Haus te valora la " + _DRA + ", médica estética, en la Torre Médica Oval (consultorio 904), en Pinares."),
]

SEO["peelings-medicos"]["secciones"] += [
    ("Tu peeling químico en Pereira, paso a paso",
     "<p>Primero hay una valoración presencial en la Torre Médica Oval. Miramos tu tipo de piel, tu tono y qué quieres mejorar, y con eso elegimos el ácido y la intensidad. Cada sesión dura unos 30 minutos y lo habitual es una serie de 3 a 6, cada 2 a 4 semanas.</p>"
     "<p>El cielo nublado de Pereira engaña: el protector solar va todos los días, haya sol o no. Y si trabajas de cara al público y no puedes pelarte, dilo en la cita. Hay opciones que casi no se notan.</p>"),
]
SEO["peelings-medicos"]["faq"] += [
    ("¿Cuánto cuesta una sesión de peeling en Pereira?", "Depende del tipo de peeling y de cuántas sesiones tenga tu serie. Como se elige según tu piel, el valor se da en la valoración, antes de la primera sesión. La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
    ("¿Dónde hacerme un peeling químico en Pereira?", "En un consultorio médico donde valoren tu piel antes de aplicar cualquier ácido. Nosotros estamos en la Torre Médica Oval, consultorio 904, en Pinares, y atendemos también a pacientes de Dosquebradas y Santa Rosa de Cabal."),
]

SEO["microagujas"]["faq"] += [
    ("¿Cuánto vale una sesión de dermapen en Pereira?", "Depende de la zona, de si se combina con activos y de cuántas sesiones necesites; lo habitual son de 3 a 5. Te damos el valor en la valoración, cuando ya sabemos qué queremos mejorar. La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
    ("¿Dónde hacerme microagujas en Pereira?", "En The Skin Haus se hacen en consultorio y con material estéril, en la Torre Médica Oval de Pinares. La primera cita es una valoración presencial; si hay acné activo, primero tratamos eso."),
]

SEO["skinboosters"]["faq"] += [
    ("¿Cuánto vale un skinbooster en Pereira?", "El valor depende de la zona y del número de sesiones; el plan habitual son 3, cada 3 a 4 semanas. Lo sabes en la valoración, antes de la primera aplicación. La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
]

SEO["manchas-y-melasma"]["faq"] += [
    ("¿Cuánto cuesta un tratamiento de manchas en la cara en Pereira?", "No hay un valor único porque no hay un solo tratamiento: el plan va por etapas y cambia según el tipo de mancha. En la valoración te decimos qué etapas tendría el tuyo y su valor, antes de empezar. La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
]

next(b for b in BUSQUEDAS if b["slug"] == "tratamiento-de-ojeras")["faq"] += [
    ("¿Cuánto cuesta el tratamiento de ojeras en Pereira?", "Depende del tipo de ojera y de cuánto producto haga falta, y en ojeras preferimos poca cantidad. El valor exacto se da en la valoración, después de mirar tu ojera y antes de empezar. La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
]

# ---------------------------------------------------------------- bioestimuladores (7-dic-2026)
# Bing nos pone 2.º en "bioestimuladores pereira" y la competencia en Google gana con preguntas. Solo datos de
# _agencia/hechos.md y de esta misma página: semanas 6 a 8, 1 a 3 sesiones cada 4 a 8 semanas, 1 a 3 días de
# enrojecimiento, cara, cuello y cuerpo, flacidez leve o moderada. Sin marcas nuevas ni promesas.
SEO["bioestimuladores"]["faq"] += [
    ("¿Los bioestimuladores sirven para el cuello o el cuerpo?", "Sí. Además de la cara, se usan en el cuello y en algunas zonas del cuerpo cuando la flacidez es leve o moderada. Cuántas sesiones necesita cada zona lo definimos en la valoración, al ver tu piel."),
    ("¿Puedo combinar bioestimuladores con toxina botulínica o ácido hialurónico?", "Sí, y es frecuente. Cada uno hace algo distinto: la <a href=\"toxina-botulinica\">toxina botulínica</a> relaja las líneas de expresión, el <a href=\"acido-hialuronico\">ácido hialurónico</a> devuelve soporte en una zona y el bioestimulador mejora la firmeza de la piel. Se planean por etapas, para que cada uno se note y no se encimen."),
    ("¿Me alcanza para una fecha especial, como un matrimonio o diciembre?", "Depende de cuánto falte. Los cambios se empiezan a notar hacia la semana 6 a 8, las sesiones van separadas de 4 a 8 semanas y después de cada una puede haber enrojecimiento de 1 a 3 días. Si la fecha está cerca, en la valoración te decimos qué sí alcanza a verse a tiempo."),
    ("¿Sirven si la flacidez es marcada?", "Están pensados para la flacidez leve o moderada. Si es marcada, ningún inyectable reemplaza una cirugía, y te lo decimos con claridad en la valoración."),
]
SEO["skinboosters"]["faq"] += [
    ("¿Skinbooster o bioestimulador de colágeno?", "Hacen cosas distintas. El skinbooster hidrata y le devuelve brillo a la piel. El <a href=\"bioestimuladores\">bioestimulador de colágeno</a> trabaja la firmeza cuando la piel se ve más delgada o se sostiene menos. Si tienes las dos cosas, se pueden combinar en un mismo plan."),
]
next(b for b in BUSQUEDAS if b["slug"] == "relleno-de-labios")["faq"] += [
    ("¿Y si lo que me preocupa es la piel alrededor de la boca?", "Las líneas finas alrededor de los labios muchas veces no se tratan con más volumen. Para la calidad de la piel están los <a href=\"skinboosters\">skinboosters</a>, y si la piel se ve más delgada o menos firme, los <a href=\"bioestimuladores\">bioestimuladores de colágeno</a>. En la valoración miramos la boca completa y te decimos qué conviene."),
]
# preguntas que entraron el 7-dic-2026: /preguntas-frecuentes (congelada hasta el 20-dic) no las muestra todavía
PREGUNTAS_7DIC = {q for q, _ in SEO["bioestimuladores"]["faq"][-4:] + SEO["skinboosters"]["faq"][-1:]
                  + next(b for b in BUSQUEDAS if b["slug"] == "relleno-de-labios")["faq"][-1:]}

# Eco-doppler venoso (vascular): Search Console 11-oct a 7-nov, 58 apariciones, puesto 8,4, 0 clics.
# 15-dic-2026 (T37, Search Console 16-nov a 13-dic: 82 apariciones, puesto 22,6): la página responde arriba qué es, quién
# lo hace y cómo pedirlo; suma paso a paso, preparación, qué pasa después y señales de alarma, cada dato de salud con su
# fuente. Tiempos (30-40 min, sin ayunas, mapa venoso en la misma cita): los que la página ya publicaba. Precio: no hay
# cifra publicada, se confirma por WhatsApp. Médico: el que ya figura en la web (MEDICO_VASCULAR), sin "Revisado por".
_F = ' target="_blank" rel="noopener"'
F_DOPPLER = "https://medlineplus.gov/spanish/pruebas-de-laboratorio/ecografia-doppler/"      # MedlinePlus: ecografía Doppler
F_TVP = "https://medlineplus.gov/spanish/ency/article/000156.htm"                             # MedlinePlus: trombosis venosa profunda
F_VARICES = "https://medlineplus.gov/spanish/ency/article/001109.htm"                         # MedlinePlus: venas varicosas
F_CONSENSO = "https://www.scielo.org.ar/scielo.php?script=sci_arttext&amp;pid=S1852-99922015000200003"  # Rev Argent Radiol 2015 (Berardi y Ciccioli)
F_GUIA = "https://doi.org/10.1016/j.jvsv.2022.09.004"                                         # guías SVS/AVF/AVLS de várices, parte I (2022)
_ECO = next(t for t in VASCULAR if t["slug"] == "eco-doppler-venoso")
_ECO["sub_hero"] = ("Es una ecografía de las venas de tus piernas: muestra si la sangre circula bien y de dónde vienen las várices "
                    "o las arañitas. En The Skin Haus la medicina vascular está a cargo del Dr. José David Puerta Rojas.")
_ECO["boton_hero"] = "Pide tu eco-doppler por WhatsApp"
_ECO["aviso_hero"] = "Sin ayunas · 30 a 40 minutos · El valor te lo confirmamos por WhatsApp antes de agendar."
_ECO["autor"] = "Texto: The Skin Haus · Actualizado el 15 de diciembre de 2026."
_ECO["secciones"] = [
    ("Para qué sirve un eco-doppler venoso",
     "<p>Te salieron venitas nuevas, las piernas te pesan al final del día o ya te dijeron que tienes várices. La pregunta de fondo es la misma: qué está pasando por dentro.</p>"
     "<p>El eco-doppler responde eso. Usa ondas de sonido para mostrar qué tan bien circula la sangre por las venas y, en las piernas, ayuda a diagnosticar várices y coágulos, según <a class=\"subrayado\" href=\"" + F_DOPPLER + "\"" + _F + ">MedlinePlus</a>, de la Biblioteca Nacional de Medicina de Estados Unidos.</p>"
     "<p>Por eso va antes de tratar <a href=\"aranitas-vasculares\">arañitas</a> o <a href=\"varices\">várices</a>. Las guías de las sociedades vasculares de Estados Unidos lo recomiendan como el examen para estudiar el reflujo en las venas de las piernas (<a class=\"subrayado\" href=\"" + F_GUIA + "\"" + _F + ">SVS, AVF y AVLS, 2022</a>).</p>"
     "<p>Preferimos mirar primero y tratar después: así el tratamiento apunta a la causa y no solo a lo que se ve.</p>"),
    ("Cómo es el examen, paso a paso",
     "<ol><li><strong>Descubres las piernas.</strong> Te quitas la ropa de la zona que se va a examinar.</li>"
     "<li><strong>Gel y transductor.</strong> Se pone un gel sobre la piel y se desliza el transductor, un aparato parecido a una varita. Puede que escuches el sonido de la sangre al pasar.</li>"
     "<li><strong>Una parte se hace de pie.</strong> Para buscar insuficiencia venosa, el consenso de especialistas indica examinar de pie y hacer maniobras, como apretar la pantorrilla o pedirte que pujes, para ver si la sangre se devuelve (<a class=\"subrayado\" href=\"" + F_CONSENSO + "\"" + _F + ">Revista Argentina de Radiología, 2015</a>).</li>"
     "<li><strong>Se revisa toda la pierna.</strong> Las de la superficie (las safenas), las profundas y las perforantes, que unen unas con otras.</li>"
     "<li><strong>Sin agujas ni radiación.</strong> No necesita recuperación: sigues con tu día.</li></ol>"),
    ("Cómo prepararte",
     "<ul><li>No necesitas ayuno.</li>"
     "<li>Ven con ropa cómoda que permita descubrir las piernas. Una falda o un short es más práctico que un jean ajustado.</li>"
     "<li>Si tienes una ecografía anterior de las piernas, tráela.</li></ul>"
     "<p>Si en tu caso hace falta algo más, te lo decimos por WhatsApp al agendar.</p>"),
    ("Qué pasa después: el resultado y tu plan",
     "<p>En la misma cita sales con tu mapa venoso: un dibujo de tus piernas que marca dónde hay reflujo y desde dónde empieza, como propone el <a class=\"subrayado\" href=\"" + F_CONSENSO + "\"" + _F + ">consenso de especialistas</a> para el informe.</p>"
     "<p>Con ese mapa hay tres caminos:</p>"
     "<ul><li><strong>Las venas funcionan bien.</strong> Un resultado normal significa que la sangre circula de forma sana por las venas examinadas (<a class=\"subrayado\" href=\"" + F_DOPPLER + "\"" + _F + ">MedlinePlus</a>). También es una respuesta.</li>"
     "<li><strong>Arañitas sin un problema de fondo.</strong> Se pueden tratar con escleroterapia, que consiste en inyectar en la vena una solución que la endurece hasta que desaparece (<a class=\"subrayado\" href=\"" + F_VARICES + "\"" + _F + ">MedlinePlus</a>). Así es la <a href=\"aranitas-vasculares\">escleroterapia para arañitas en Pereira</a>.</li>"
     "<li><strong>Reflujo en venas más grandes.</strong> Ahí el plan va por el <a href=\"varices\">tratamiento de las várices</a>. Para esas existen procedimientos con láser o radiofrecuencia (<a class=\"subrayado\" href=\"" + F_VARICES + "\"" + _F + ">MedlinePlus</a>).</li></ul>"
     "<p>Si algo puede esperar, te lo decimos con la misma claridad que si no puede.</p>"),
    ("Cuándo no esperar a la cita",
     "<p>Un eco-doppler programado sirve para estudiar várices y arañitas. Estas señales no deben esperar turno:</p>"
     "<ul><li><strong>Una sola pierna hinchada y dolorosa, con la piel caliente o enrojecida.</strong> Pueden ser síntomas de un coágulo (trombosis venosa profunda): busca atención médica pronto (<a class=\"subrayado\" href=\"" + F_TVP + "\"" + _F + ">MedlinePlus</a>).</li>"
     "<li><strong>Dolor en el pecho o dificultad para respirar</strong>, sobre todo si además tienes la pierna así: ve a urgencias (<a class=\"subrayado\" href=\"" + F_TVP + "\"" + _F + ">MedlinePlus</a>).</li>"
     "<li><strong>Várices que de pronto duelen o se hinchan mucho, fiebre o enrojecimiento de la pierna, o una herida que no sana.</strong> Consulta con tu médico (<a class=\"subrayado\" href=\"" + F_VARICES + "\"" + _F + ">MedlinePlus</a>).</li></ul>"),
    ("Cuánto cuesta y cómo pedirlo",
     "<p>El valor no está publicado en la web: te lo confirmamos por WhatsApp antes de agendar, con lo que incluye la cita: el examen, el mapa venoso y la explicación del médico.</p>"
     "<p>Para pedirlo, escríbenos por WhatsApp al " + TELEFONO_VISIBLE + " o usa el botón de esta página. Se hace en la Torre Médica Oval, consultorio 904, en Pinares.</p>"),
]
_ECO["faq"] += [
    ("¿Para qué sirve el eco-doppler venoso?", "Para saber si tus várices o arañitas vienen de una vena que no cierra bien y, si es así, desde dónde. Con eso se elige el tratamiento."),
    ("¿Cuánto dura un eco-doppler venoso?", "Entre 30 y 40 minutos. No necesita preparación ni recuperación."),
    ("¿Dónde hacerme un eco-doppler venoso en Pereira?", "En The Skin Haus, en la Torre Médica Oval (consultorio 904), en Pinares. La medicina vascular está a cargo del Dr. José David Puerta Rojas, médico internista con subespecialidad en medicina vascular."),
    ("¿Cuánto cuesta un eco-doppler venoso particular en Pereira?", "No está publicado en la web. Te lo confirmamos por WhatsApp antes de agendar. Incluye el mapa venoso y la explicación del médico en la misma cita."),
]

# 15-dic-2026 (T37): las páginas hermanas enlazan al eco-doppler con texto que dice qué es.
_ARA = next(t for t in VASCULAR if t["slug"] == "aranitas-vasculares")
_ARA["faq"][0] = ("¿Por qué necesito una ecografía antes?", "Porque muchas arañitas son la señal visible de un problema venoso más profundo, y el <a href=\"eco-doppler-venoso\">eco-doppler venoso</a> muestra si lo hay. Si no se trata la causa, vuelven.")
_VAR = next(t for t in VASCULAR if t["slug"] == "varices")
_VAR["faq"].append(("¿Qué examen necesito antes de tratar las várices?", "Un <a href=\"eco-doppler-venoso\">eco-doppler venoso</a>, la ecografía de las venas de las piernas. Muestra si las válvulas cierran bien y dónde hay reflujo, y con ese mapa se decide la técnica. No pide ayuno."))

# 22-dic-2026 (T38, Search Console Colombia 23-nov a 20-dic): "escleroterapia en pereira" sale en 3 páginas (/varices 49
# apariciones, puesto 67,8; /medicina-vascular 46; /eco-doppler-venoso 15) y "escleroterapia pereira precio" en /varices (18)
# y /medicina-vascular (17). Página dueña: /varices (la que Google más muestra; la escleroterapia trata arañitas Y várices
# pequeñas, y /varices ya es la página del tratamiento de las venas). /aranitas-vasculares y /medicina-vascular le pasan un
# enlace "escleroterapia en Pereira" sin cambiar sus títulos. Precio: no hay cifra publicada de escleroterapia ni de la
# valoración vascular (precios.html: "te confirmamos el valor al agendar"), así que la página explica de qué depende.
# Médico: el que ya publica la web (MEDICO_VASCULAR). Cada dato de salud con su fuente, abiertas el 22-dic-2026.
# Sesiones: la web publica "2 a 4 sesiones, cada 4-6 semanas" en /aranitas-vasculares; aquí no se da intervalo propio.
F_CLEVE = "https://my.clevelandclinic.org/health/treatments/6763-sclerotherapy"               # Cleveland Clinic: Sclerotherapy
F_NHS = "https://www.nhs.uk/conditions/varicose-veins/treatment/"                              # NHS: Varicose veins, treatment
F_MSD = ("https://www.msdmanuals.com/es/hogar/trastornos-del-coraz%C3%B3n-y-los-vasos-sangu%C3%ADneos/"
         "trastornos-venosos/ara%C3%B1as-vasculares")                                          # Manual MSD: arañas vasculares


def _fte(url, nombre):
    return '<a class="subrayado" href="%s"%s>%s</a>' % (url, _F, nombre)


_VAR["h1"] = "Escleroterapia y várices <em>en Pereira</em>"
_VAR["titulo"] = "Escleroterapia y várices en Pereira · The Skin Haus"
_VAR["desc"] = ("Arañitas o várices pequeñas en las piernas: cómo funciona la escleroterapia en Pereira, para quién no es, "
                "cuántas sesiones y cuánto se usan las medias.")
_VAR["sub_hero"] = ("¿Arañitas o várices pequeñas en las piernas? La escleroterapia las cierra con inyecciones hasta que se desvanecen; "
                    "las várices grandes se estudian primero con un eco-doppler. En The Skin Haus "
                    "la medicina vascular está a cargo del Dr. José David Puerta Rojas, con valoración presencial en Pereira.")
_VAR["boton_hero"] = "Pide tu valoración por WhatsApp"
_VAR["aviso_hero"] = "Valoración presencial en la Torre Médica Oval · El valor te lo confirmamos por WhatsApp antes de agendar."
_VAR["autor"] = "Texto: The Skin Haus · Actualizado el 22 de diciembre de 2026 · Fuentes consultadas el 22 de diciembre de 2026."
_VAR["fecha"] = "2026-12-22"
_VAR["about_ld"] = {"@type": "MedicalProcedure", "name": "Escleroterapia",
                    "description": "Inyección en la vena de una solución que la cierra; se usa sobre todo en arañitas y várices pequeñas."}
_VAR["secciones"] = [
    ("Qué es la escleroterapia y para qué venas sirve",
     "<p>Se inyecta en la vena una solución salina o química, y la vena se endurece y desaparece (" + _fte(F_VARICES, "MedlinePlus") + ", "
     "de la Biblioteca Nacional de Medicina de Estados Unidos).</p>"
     "<p>Funciona bien en las venas pequeñas: <a href=\"aranitas-vasculares\">arañitas</a> rojas o violeta y várices pequeñas, "
     "casi siempre en las piernas (" + _fte(F_CLEVE, "Cleveland Clinic") + "). MedlinePlus la nombra entre las opciones para cuando hay pocas várices.</p>"
     "<p>Las várices grandes son otro caso. En el sistema de salud británico, la escleroterapia con espuma se suele ofrecer cuando no son adecuadas "
     "las técnicas que cierran la vena por dentro con calor, como el láser o la radiofrecuencia (" + _fte(F_NHS, "NHS") + "). "
     "Antes de escoger la técnica, miramos de dónde viene el problema.</p>"),
    ("Para quién sí y para quién no",
     "<ul><li><strong>Suele ser una opción:</strong> arañitas en las piernas y várices pequeñas (" + _fte(F_CLEVE, "Cleveland Clinic") + ").</li>"
     "<li><strong>Várices grandes o abultadas, o con pesadez e hinchazón: primero un <a href=\"eco-doppler-venoso\">eco-doppler venoso</a>.</strong> "
     "El especialista suele hacer esa ecografía para confirmar las várices y planear el tratamiento (" + _fte(F_NHS, "NHS") + "), y las guías "
     "de las sociedades vasculares de Estados Unidos la recomiendan para estudiar el reflujo (" + _fte(F_GUIA, "SVS, AVF y AVLS, 2022") + "). "
     "Con ese mapa se ve si la escleroterapia basta o si hace falta otra técnica.</li>"
     "<li><strong>No durante el embarazo ni la lactancia.</strong> Cleveland Clinic los pone entre los casos en que no se hace, y el NHS "
     "indica que los procedimientos para várices no se suelen recomendar en el embarazo.</li>"
     "<li><strong>No con un coágulo activo en una vena, ni si no puedes levantarte de la cama</strong> (" + _fte(F_CLEVE, "Cleveland Clinic") + "). "
     "Si tuviste un coágulo antes, depende de la causa y de qué tan serio fue: cuéntalo en la valoración.</li></ul>"),
    ("Qué esperar: sesiones, medias y efectos posibles",
     "<ul><li><strong>Sesiones.</strong> Puede hacer falta más de una (" + _fte(F_CLEVE, "Cleveland Clinic") + "), y en zonas extensas puede hacer falta "
     "repartirlo en varias (" + _fte(F_MSD, "Manual MSD") + "). Cuántas y cada cuánto lo define el médico al ver tus venas.</li>"
     "<li><strong>Medias de compresión.</strong> Se llevan medias o vendajes de tres a siete días, según Cleveland Clinic; "
     "con espuma, cerca de una semana, según el NHS.</li>"
     "<li><strong>Vuelves a tu día.</strong> Te vas a casa el mismo día y retomas casi todo de inmediato (" + _fte(F_NHS, "NHS") + ").</li>"
     "<li><strong>Efectos posibles.</strong> Moretones, enrojecimiento, manchas cafés y bultitos; las venas más grandes pueden quedar duras "
     "por unos meses (" + _fte(F_CLEVE, "Cleveland Clinic") + "). Si la piel se oscurece, ese cambio suele desaparecer, a menudo por completo "
     "(" + _fte(F_MSD, "Manual MSD") + ").</li>"
     "<li><strong>Cuándo se nota.</strong> Las arañitas suelen responder en tres a seis semanas; las venas más grandes pueden tardar de tres a "
     "cuatro meses (" + _fte(F_CLEVE, "Cleveland Clinic") + ").</li>"
     "<li><strong>Pueden salir otras.</strong> Las arañitas pequeñas pueden persistir o volver a aparecer después del primer tratamiento "
     "(" + _fte(F_MSD, "Manual MSD") + ").</li></ul>"),
    ("¿Cuánto cuesta la escleroterapia en Pereira?",
     "<p>No publicamos una cifra porque depende de tu caso:</p>"
     "<ul><li>cuántas sesiones necesites;</li><li>el tamaño y la cantidad de venas que hay que tratar;</li>"
     "<li>si antes hace falta un <a href=\"eco-doppler-venoso\">eco-doppler venoso</a>.</li></ul>"
     "<p>El valor del tratamiento te lo damos en la valoración vascular, en persona, en la Torre Médica Oval (consultorio 904), en Pinares. "
     "Lo que cuesta esa primera cita te lo decimos por WhatsApp al " + TELEFONO_VISIBLE + " antes de agendar.</p>"),
]
_VAR["faq"] += [
    ("¿Cuánto cuesta la escleroterapia en Pereira?", "No hay una cifra fija: cambia con el número de sesiones, las venas que hay que tratar y si antes hace falta un "
     "<a href=\"eco-doppler-venoso\">eco-doppler venoso</a>. Escríbenos por WhatsApp y te decimos cuánto vale la valoración en Pereira, "
     "que es donde sale el valor del tratamiento."),
    ("¿La escleroterapia duele?", "Se siente el pinchazo de la aguja y a veces un ardor leve, según " + _fte(F_CLEVE, "Cleveland Clinic") + ". "
     "Después puede haber algo de dolor y moretones (" + _fte(F_NHS, "NHS") + "). El " + _fte(F_MSD, "Manual MSD") + " sí las describe "
     "como dolorosas; si eso te preocupa, dilo en la valoración."),
]
# Las hermanas enlazan a la página dueña con el texto de la búsqueda (sin cambiar sus títulos).
_ARA["faq"][1] = ("¿Duele la escleroterapia?", "Se usan agujas muy finas. Se siente como pequeños pinchazos. Qué pasa después "
                  "lo explicamos en <a href=\"varices\">escleroterapia en Pereira</a>.")

# 23-dic-2026 (T39, Search Console Colombia 23-nov a 21-dic): "limpieza facial pereira" en puesto 13,7 en esta página, la
# búsqueda de dinero sin trabajar mejor puesta. Receta de /varices (T38): title y H1 con la búsqueda, entrada que responde,
# para quién sí y para quién no, qué esperar, de qué depende el precio. Precio: /precios no publica valor de la limpieza
# ("te damos el valor en la valoración"); sí el de la valoración ($150.000, se abona), así que entra a CON_PRECIO.
# Datos de la clínica: los que ya publica la web (60 min, cada 4-6 semanas, rubor leve unas horas, personal entrenado bajo
# supervisión médica, mismo día si el médico lo considera adecuado). Datos de salud: AAD y MedlinePlus, abiertas el 23-dic-2026.
# No repite la tabla AAD del artículo limpieza-facial-medica-o-de-spa: la enlaza. Los 3 artículos ya enlazan a esta página.
F_AAD_EXF = "https://www.aad.org/public/everyday-care/skin-care-secrets/routine/safely-exfoliate-at-home"   # AAD: How to safely exfoliate at home
F_AAD_ROS = "https://www.aad.org/public/diseases/rosacea/insider/tips"                                  # AAD: 7 rosacea skin care tips
F_AAD_POP = "https://www.aad.org/public/diseases/acne/skin-care/popping"                                # AAD: Pimple popping
F_AAD_HAB = "https://www.aad.org/public/diseases/acne/skin-care/habits-stop"                            # AAD: 10 skin care habits that can worsen acne
F_ML_ACNE = "https://medlineplus.gov/spanish/ency/article/000873.htm"                                   # MedlinePlus: Acné
_LIM = next(t for t in ESTETICA if t["slug"] == "limpieza-facial-medica")
_LIM["sub_hero"] = ("Antes de tocar tu piel, la miramos. Con eso decidimos cómo limpiarla, cuánto exfoliar y qué extraer. "
                    "Son unos 60 minutos. Te valora la Dra. Valeria Enciso, en la Torre Médica Oval de Pereira.")
_LIM["boton_hero"] = "Pide tu cita por WhatsApp"
_LIM["aviso_hero"] = ("Valoración presencial en la Torre Médica Oval, consultorio 904 · Si el médico lo considera adecuado, "
                      "la limpieza puede ser el mismo día.")
_LIM["autor"] = "Texto: The Skin Haus · Actualizado el 23 de diciembre de 2026 · Fuentes consultadas el 23 de diciembre de 2026."
_LIM["fecha"] = "2026-12-23"
_LIM["about_ld"] = {"@type": "MedicalProcedure", "name": "Limpieza facial médica",
                    "description": "Revisión de la piel, limpieza, exfoliación, extracción de puntos negros y poros obstruidos, activos e hidratación."}
# Las preguntas van en _LIM["faq"] (no en _LSEO) para que la guía interna del equipo (guia_whatsapp.py, 3 primeras) las tome.
_LIM["faq"] = [
    ("¿Cuánto vale una limpieza facial en Pereira?", "El valor depende de lo que encontremos en tu piel; te lo damos en la valoración, "
     "antes de empezar."),
    ("¿Sirve si tengo acné?", "Con brotes leves, sí, y la extracción se adapta para no irritar. Si los granos están muy rojos, hay quistes "
     "o el acné va a peor, primero lo ve el médico (" + _fte(F_ML_ACNE, "MedlinePlus") + ")."),
    ("¿Cada cuánto debo hacerme una limpieza facial?", "Cada 4 a 6 semanas como mantenimiento. Si tu piel es grasa o tiene tendencia al "
     "acné, puede ser con más frecuencia; lo ajustamos a cómo responde tu piel."),
    ("¿Me la puedo hacer el mismo día de la valoración?", "En muchos casos sí, si el médico lo considera adecuado y tú quieres."),
    ("¿Puedo sacarme los puntos negros en casa entre una limpieza y otra?", "Mejor no. Según la " + _fte(F_AAD_POP, "AAD") + ", exprimir "
     "en casa puede llevar bacterias de las manos a la piel, empujar el contenido más hondo y dejar cicatrices. Mantén las manos lejos de la cara."),
]
_LSEO = SEO["limpieza-facial-medica"]
_LSEO["titulo"] = "Limpieza facial en Pereira, con criterio médico · Skin Haus"
_LSEO["h1"] = "Limpieza facial en Pereira, <em>con criterio médico</em>"
_LSEO["desc"] = ("¿Puntos negros o poros tapados? Antes de tu limpieza facial en Pereira miramos tu piel. Qué incluye, cuándo no "
                 "conviene, qué pasa después y cómo se da el valor.")
_LSEO["secciones"] = [
    ("¿Qué incluye la limpieza facial?",
     "<ol><li>Revisión de tu piel para elegir los productos.</li><li>Limpieza y exfoliación.</li>"
     "<li>Extracción cuidadosa de puntos negros y poros obstruidos.</li><li>Activos según lo que tu piel necesita.</li>"
     "<li>Hidratación para cerrar.</li></ol><p>Son unos 60 minutos.</p><p>El primer paso es el que más pesa.</p>"
     "<p>De esa revisión sale qué tan fuerte va la exfoliación y qué activos entran.</p>"),
    ("Para quién sí y para quién no",
     "<ul><li><strong>Suele ser para ti</strong> si tienes puntos negros, poros tapados o brotes leves, si quieres un mantenimiento "
     "cada 4 a 6 semanas o si vas a empezar otros tratamientos y quieres preparar la piel.</li>"
     "<li><strong>Acné intenso: primero el médico.</strong> Si hay mucho enrojecimiento alrededor de los granos, quistes, o el acné "
     "va empeorando, " + _fte(F_ML_ACNE, "MedlinePlus") + " aconseja consultar. Restregar la piel la irrita y puede hacer que el acné "
     "brote más (" + _fte(F_AAD_HAB, "AAD") + "). La limpieza no reemplaza el tratamiento del acné: en la valoración vemos qué va primero.</li>"
     "<li><strong>Rosácea: no es la indicada.</strong> Lo aconsejado es no frotar, restregar ni masajear la piel con rosácea, y dejar "
     "de exfoliarla (" + _fte(F_AAD_ROS, "AAD") + ").<br>Con rosácea, preferimos no hacerla. Si lo tuyo son las rojeces, mira "
     "<a href=\"cuperosis-y-rojeces\">cuperosis y rojeces</a>.</li>"
     "<li><strong>Piel quemada por el sol o con heridas abiertas: se aplaza.</strong> En esos casos no se exfolia (" + _fte(F_AAD_EXF, "AAD") + "). "
     "Esperamos a que la piel se recupere.</li>"
     "<li><strong>Si usas medicamentos o cremas que te pelan la piel, cuéntalo.</strong> Algunos medicamentos y productos de venta libre "
     "ponen la piel más sensible, y exfoliar encima puede resecarla más o sacar brotes (" + _fte(F_AAD_EXF, "AAD") + "). "
     "Con eso ajustamos la limpieza o movemos la fecha.</li>"
     "<li><strong>Piel morena o con manchas que dejan los granitos: exfoliación suave.</strong> Una exfoliación fuerte puede dejar más "
     "manchas en esa piel (" + _fte(F_AAD_EXF, "AAD") + ").</li></ul>"),
    ("Qué esperar al salir y en los días siguientes",
     "<ul><li><strong>Al salir.</strong> Puede quedarte un rubor leve unas horas; nada que te impida volver al trabajo.</li>"
     "<li><strong>No exfolies de más en casa.</strong> Exfoliar en exceso puede dejar la piel roja e irritada (" + _fte(F_AAD_EXF, "AAD") + "). "
     "Lávate la cara con suavidad, sin restregar (" + _fte(F_ML_ACNE, "MedlinePlus") + ").</li>"
     "<li><strong>No exprimas lo que vuelva a salir.</strong> Hacerlo en casa puede traer infección, más inflamación y cicatrices "
     "(" + _fte(F_AAD_POP, "AAD") + "); la tabla completa está en <a href=\"blog/limpieza-facial-medica-o-de-spa\">limpieza facial médica o de spa</a>.</li>"
     "<li><strong>Los puntos negros pueden volver.</strong> Para que no ganen terreno, la " + _fte(F_AAD_POP, "AAD") + " habla de un plan "
     "de cuidado de la piel, y la limpieza cada 4 a 6 semanas hace parte del plan que te proponemos. Con piel grasa o tendencia al acné puede ser más "
     "seguido; las señales de que ya te toca están en <a href=\"blog/cada-cuanto-hacerse-una-limpieza-facial\">cada cuánto hacerse una limpieza facial</a>.</li></ul>"),
    ("Limpieza médica o limpieza de spa",
     "<p>Las dos pueden sentirse bien. La diferencia es quién mira tu piel antes de tocarla. Aquí la hace personal entrenado bajo "
     "supervisión médica, y se ajusta a lo que vimos en tu piel.</p>"
     "<p>Si nunca te has hecho nada en la cara, es una buena manera de conocernos. Sales sabiendo qué le sirve a tu piel, y hacerte algo "
     "más queda en tus manos.</p>"),
    ("¿Cuánto cuesta la limpieza facial en Pereira?",
     "<p>No publicamos un valor fijo porque depende de lo que encontremos en tu piel y de los activos que necesite.</p>"
     "<p>La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento. En esa cita te damos el valor "
     "de la limpieza antes de empezar y, si el médico lo considera adecuado y tú quieres, te la puedes hacer ese mismo día.</p>"
     "<p>Si estás comparando precios, en <a href=\"blog/cuanto-vale-una-limpieza-facial-en-pereira\">cuánto vale una limpieza facial en Pereira</a> "
     "te explicamos qué debería incluir una cotización antes de compararla.</p>"
     "<p>Antes de la cita, anota qué cremas o medicamentos te estás poniendo en la cara y llévalo.</p>"),
]
_LSEO["faq"] = []

# 25-dic-2026 (T45, Search Console Colombia 27-nov a 24-dic): "armonizacion facial pereira" en puesto 10,2 (6 apariciones)
# en esta página, la búsqueda de dinero sin trabajar mejor puesta. Receta de /limpieza-facial-medica (T39) y /varices (T38):
# title y H1 con la búsqueda, entrada que responde, para quién sí y para quién no, qué esperar, de qué depende el precio.
# Precio: /precios no publica valor de la armonización ("dependen de lo que encontremos"); sí el de la valoración ($150.000,
# se abona), así que entra a CON_PRECIO. Datos de la clínica: los que ya publica la web (tiempos de cada tratamiento en
# ESTETICA, hialuronidasa, margen de dos semanas antes de un evento, mismo día si el médico lo considera adecuado).
# Datos de salud: FDA, ASPS, AAD, MedlinePlus y Manual MSD, abiertas el 25-dic-2026. "Toxina botulínica", nunca la marca.
# Las secciones de ampliacion.py ("Cada tratamiento tiene su propio tiempo", "Tu primera armonización…", "Cuándo no es lo
# que necesitas") y la pregunta de respuestas_ia.FAQ_NUEVAS pasaron aquí, reescritas sin la marca.
F_FDA_REL = "https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers"   # FDA: Dermal Fillers (Soft Tissue Fillers)
F_FDA_CONS = "https://www.fda.gov/consumers/consumer-updates/dermal-filler-dos-and-donts-wrinkles-lips-and-more"  # FDA: Dermal Filler Do's and Don'ts
F_ASPS_CAND = "https://www.plasticsurgery.org/cosmetic-procedures/dermal-fillers/candidates"                     # ASPS: Dermal fillers, candidates
F_AAD_REL = "https://www.aad.org/public/cosmetic/wrinkles/fillers-preparation"                                  # AAD: Fillers, preparation
F_ML_TOX = "https://medlineplus.gov/spanish/druginfo/meds/a608013-es.html"                                       # MedlinePlus: inyección de toxina botulínica tipo A
F_MSD_TDC = ("https://www.msdmanuals.com/es/professional/trastornos-psiqui%C3%A1tricos/"
             "trastorno-obsesivo-compulsivo-y-trastornos-relacionados/trastorno-dism%C3%B3rfico-corporal")     # Manual MSD (profesionales): trastorno dismórfico corporal
F_MSD_TDC_H = ("https://www.msdmanuals.com/es/hogar/breve-informaci%C3%B3n-trastornos-de-salud-mental/"
               "trastorno-obsesivo-compulsivo-y-trastornos-relacionados/trastorno-dism%C3%B3rfico-corporal")   # Manual MSD (pacientes)
_ARM = next(b for b in BUSQUEDAS if b["slug"] == "armonizacion-facial")
_ARM["titulo"] = "Armonización facial en Pereira, por etapas · Skin Haus"
_ARM["h1"] = "Armonización facial en Pereira, <em>por etapas</em>"
_ARM["desc"] = ("¿Cara cansada o sin proporción? Así planeamos una armonización facial en Pereira: qué incluye, para quién "
                "no es, qué esperar y de qué depende el valor.")
_ARM["sub_hero"] = ("Te vemos de frente, de perfil y en movimiento, y elegimos contigo una primera etapa con poca cantidad. "
                    "Lo demás se decide después del control. "
                    "Te valora la Dra. Valeria Enciso, médica estética, en la Torre Médica Oval de Pereira.")
_ARM["boton_hero"] = "Pide tu valoración por WhatsApp"
_ARM["aviso_hero"] = ("Valoración presencial en la Torre Médica Oval, consultorio 904 · El plan y su valor te los damos antes de empezar.")
_ARM["autor"] = "Texto: The Skin Haus · Actualizado el 25 de diciembre de 2026 · Fuentes consultadas el 25 de diciembre de 2026."
_ARM["fecha"] = "2026-12-25"
_ARM["about_ld"] = {"@type": "MedicalProcedure", "name": "Armonización facial",
                    "description": "Plan por etapas para el rostro completo que puede combinar ácido hialurónico, toxina botulínica, "
                                   "bioestimuladores de colágeno y skinboosters, según la valoración médica."}
_ARM["faq"] = [
    ("¿Cuánto cuesta una armonización facial en Pereira?", "No hay una tarifa única. Antes de empezar te damos el valor de cada etapa, "
     "así puedes decidir si sigues después del control. "
     "La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."),
    ("¿Se hace todo en una sola cita?", "No siempre. Los skinboosters suelen empezar con una serie de 3 sesiones, "
     "y la toxina botulínica se revisa en el control de las dos semanas. Lo que sí puede pasar es que la primera etapa sea el mismo "
     "día de la valoración, si la doctora lo considera adecuado y tú quieres."),
    ("¿Puedo empezar con un solo tratamiento?", "Sí. Una etapa, un control y luego decidimos juntos si seguimos."),
    ("¿Cuánto dura el efecto de una armonización facial?", "Depende de lo que lleve tu plan, porque cada tratamiento dura distinto. "
     "La toxina botulínica se repite por lo general cada 4 a 6 meses; el ácido hialurónico dura de 9 a 18 meses según la zona, y los "
     "bioestimuladores, de 12 a 24 meses según el producto, tu piel y tus hábitos. Así que no todo se repite al mismo tiempo."),
    ("¿Qué pasa si no me gusta el resultado?", "Lo hablamos en el control. El ácido hialurónico se puede disolver con una enzima, la "
     "hialuronidasa, si fuera necesario, y el efecto de la toxina botulínica es temporal. Los bioestimuladores actúan poco a poco y duran "
     "de 12 a 24 meses, así que se deciden con más calma. Empezar con poca cantidad nos deja ese margen."),
    ("¿Me la puedo hacer si estoy embarazada o lactando?", "No es el momento. La " + _fte(F_FDA_REL, "FDA") + " dice que no se conoce la "
     "seguridad de los rellenos durante el embarazo ni la lactancia, y " + _fte(F_ML_TOX, "MedlinePlus") + " pide avisarle al médico antes "
     "de la toxina botulínica. Si quieres, en la valoración dejamos el plan listo para después."),
]
_ARM["secciones"] = [
    ("Qué puede incluir una armonización facial",
     "<ul><li><strong><a href=\"acido-hialuronico\">Ácido hialurónico</a></strong> para devolver soporte en pómulos, mentón o mandíbula, "
     "o para <a href=\"relleno-de-labios\">labios</a> y <a href=\"tratamiento-de-ojeras\">ojeras hundidas</a>.</li>"
     "<li><strong><a href=\"toxina-botulinica\">Toxina botulínica</a></strong> para relajar líneas de expresión.</li>"
     "<li><strong><a href=\"bioestimuladores\">Bioestimuladores</a></strong> para firmeza y calidad de piel.</li>"
     "<li><strong><a href=\"skinboosters\">Skinboosters</a></strong> para hidratación y luz.</li></ul>"
     "<p>No siempre hacen falta todos. Muchas veces dos cosas bien elegidas hacen más que cinco.</p>"
     "<p>Un relleno es un procedimiento médico, no un tratamiento cosmético, según la " + _fte(F_FDA_REL, "FDA") + ". "
     "Lo indica y lo aplica un médico después de verte.</p>"),
    ("Para quién sí y para quién no",
     "<ul><li><strong>Suele ser para ti</strong> si lo que te molesta no es una zona sola sino el conjunto, y prefieres ir paso a paso. La " + _fte(F_ASPS_CAND, "ASPS") + " (la sociedad de cirujanos "
     "plásticos de Estados Unidos) describe como buen candidato a los rellenos a quien está sano, no fuma y tiene metas realistas.</li>"
     "<li><strong>Embarazo o lactancia: se aplaza.</strong> No se conoce la seguridad de los rellenos en esas etapas (" + _fte(F_FDA_REL, "FDA") + "), "
     "y antes de la toxina botulínica hay que contarle al médico si estás embarazada o lactando (" + _fte(F_ML_TOX, "MedlinePlus") + ").</li>"
     "<li><strong>Infección o piel inflamada en la zona: primero se maneja eso.</strong> La " + _fte(F_FDA_REL, "FDA") + " indica aplazar "
     "el relleno hasta controlar la inflamación, y la toxina no se inyecta en una zona infectada (" + _fte(F_ML_TOX, "MedlinePlus") + "). "
     "Si te salen fuegos (herpes labial), cuéntalo (" + _fte(F_AAD_REL, "AAD") + ").</li>"
     "<li><strong>Problemas de coagulación, alergias graves o medicamentos: dilo antes.</strong> La " + _fte(F_FDA_REL, "FDA") + " pide "
     "avisar si tienes un trastorno de la coagulación o alergias graves. La " + _fte(F_AAD_REL, "AAD") + " pide contar todos los medicamentos, "
     "también los de venta libre, como aspirina o ibuprofeno, y suplementos como vitamina E, ajo, jengibre o hierba de San Juan.</li>"
     "<li><strong>Enfermedades de los músculos o los nervios, como la miastenia gravis o la ELA.</strong> Con ellas el riesgo de que la toxina "
     "se extienda fuera de la zona probablemente es mayor (" + _fte(F_ML_TOX, "MedlinePlus") + "). Cuéntalo antes de empezar.</li>"
     "<li><strong>Si quieres otra cara, no es para ti.</strong> No copiamos rostros de redes sociales. Si algo no te va a favorecer, "
     "te lo decimos aunque lo traigas en la lista.</li>"
     "<li><strong>Si un defecto que otros no ven te ocupa la cabeza horas cada día, primero habla con un profesional de salud mental.</strong> "
     "El trastorno dismórfico corporal hace gastar mucho tiempo y energía preocupándose por el aspecto (" + _fte(F_MSD_TDC_H, "Manual MSD") + "). "
     "En esas personas, los tratamientos estéticos no suelen funcionar y pueden aumentar la preocupación (" + _fte(F_MSD_TDC, "Manual MSD") + "). "
     "Si lo notamos en la valoración, te lo decimos con respeto.</li>"
     "<li><strong>Flacidez marcada o bolsas debajo de los ojos: puede que la respuesta sea otra.</strong> Para algunas personas, una cirugía "
     "como un lifting o una cirugía de párpados puede ser lo más indicado (" + _fte(F_ASPS_CAND, "ASPS") + ").</li></ul>"),
    ("Qué esperar: cada tratamiento tiene su tiempo",
     "<p>Una armonización no se ve completa al salir de la cita.</p>"
     "<ul><li><strong>Toxina botulínica.</strong> Empieza a notarse entre el día 3 y el 7 y se ve completa hacia las dos semanas, "
     "cuando hacemos control.</li>"
     "<li><strong>Ácido hialurónico.</strong> El soporte se ve desde el principio, pero puede haber inflamación leve de 24 a 72 horas.</li>"
     "<li><strong>Bioestimuladores.</strong> El colágeno tarda: los cambios se notan hacia la semana 6 a 8 y siguen mejorando por meses.</li>"
     "<li><strong>Skinboosters.</strong> La serie inicial suele ser de 3 sesiones, con 3 a 4 semanas entre una y otra.</li></ul>"
     "<p>Vemos cómo responde tu cara a un paso antes de dar el siguiente.</p>"),
    ("Lo que puede pasar después",
     "<ul><li><strong>Lo frecuente.</strong> Moretones, hinchazón, enrojecimiento, dolor o picazón donde se inyectó. Suelen aparecer pronto "
     "y muchas veces se van en días o semanas (" + _fte(F_FDA_CONS, "FDA") + ").</li>"
     "<li><strong>Lo más serio.</strong> El riesgo más importante de los rellenos es que entren a un vaso sanguíneo por accidente, lo que "
     "puede causar muerte de la piel, un derrame cerebral o ceguera (" + _fte(F_FDA_CONS, "FDA") + "). Por eso la FDA aconseja que los "
     "aplique un profesional de la salud con licencia y experiencia, y no comprar rellenos que se venden directo al público.</li>"
     "<li><strong>Con la toxina botulínica.</strong> Puede caer un párpado o una ceja, o costar mover parte de la cara "
     "(" + _fte(F_ML_TOX, "MedlinePlus") + ").</li>"
     "<li><strong>No es para siempre.</strong> El efecto de la mayoría de los rellenos aprobados por la FDA es temporal (" + _fte(F_FDA_CONS, "FDA") + "), "
     "y el plan incluye mantenimiento.</li></ul>"
     "<p>Si después de la cita algo te duele cada vez más o te preocupa, escríbenos de inmediato.</p>"
     "<p>Si hay una fecha que importa, cuenta hacia atrás desde ese día: la toxina necesita unas dos semanas para verse completa, y después del ácido "
     "hialurónico conviene dejar por lo menos dos semanas de margen por la inflamación o algún morado.</p>"),
    ("Tu primera armonización facial en Pereira: por dónde empezar",
     "<p>No hace falta llegar con la lista hecha. Basta con saber qué te molesta cuando te ves en una foto y qué te gusta tal como está.</p>"
     "<p>Con eso, y viéndote en persona de frente, de perfil y en movimiento, elegimos la primera etapa. Preferimos empezar por lo que más "
     "aporta a la proporción con menos producto. Lo demás, después del control.</p>"
     "<p>Lleva anotados los medicamentos y suplementos que tomas y los tratamientos que te has hecho en la cara. Si vienes desde Dosquebradas, "
     "Santa Rosa de Cabal, La Virginia o Cartago, pregunta cuántas citas tiene tu plan para organizar los viajes.</p>"),
    ("De qué depende el valor de tu armonización facial",
     "<p>No publicamos un valor fijo porque cada plan es distinto. El valor depende de:</p>"
     "<ul><li>qué zonas se trabajan;</li><li>qué tratamientos entran en el plan;</li><li>cuánto producto hace falta;</li>"
     "<li>en cuántas etapas se reparte.</li></ul>"
     "<p>La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento. En esa cita te damos el valor de cada etapa "
     "antes de empezar y, si la doctora lo considera adecuado y tú quieres, la primera etapa puede ser ese mismo día.</p>"
     "<p>Si estás comparando cotizaciones, en <a href=\"blog/cuanto-cuesta-una-armonizacion-facial-en-pereira\">cuánto cuesta una armonización "
     "facial en Pereira</a> te explicamos qué debería traer cada una. Los valores que sí publicamos, tratamiento por tratamiento, están en "
     "<a href=\"precios\">precios</a>.</p>"),
]

# 31-dic-2026 (Search Console Colombia 2 a 29-dic): "acido hialuronico pereira" en puesto 10,0 (5 apariciones) cae en esta
# página (la ficha /acido-hialuronico va en 43). Receta de _ARM (T45): title y H1 con la búsqueda, entrada que responde,
# para quién sí y para quién no, qué esperar, qué puede pasar después y cuánto cuesta. Precio: el publicado en /precios
# (PRECIOS_TRAT: "Ácido hialurónico en labios: $990.000") y la valoración ($150.000, se abona); ninguna otra cifra, ni ml.
# Datos de salud: FDA (2 páginas + aviso de 2021 sobre plumas sin aguja), ASPS y AAD, abiertas el 31-dic-2026.
# Las secciones y preguntas de ampliacion.py ("Tu primer relleno de labios…", "¿Dónde hacerme…?", "¿Cuántos ml…?")
# pasaron aquí; la de los ml, sin la cifra de la revisión (no tenía enlace). La ficha madre es /acido-hialuronico.
F_FDA_PLUMA = ("https://www.fda.gov/news-events/press-announcements/"
               "la-fda-advierte-al-publico-y-los-profesionales-de-la-salud-que-no-utilicen-dispositivos-sin-aguja")  # FDA, 8-oct-2021 (español)
F_INVIMA = "https://www.invima.gov.co/consulta-registros-sanitarios"                                       # INVIMA: consulta de registros
_LAB = next(b for b in BUSQUEDAS if b["slug"] == "relleno-de-labios")
_LAB["titulo"] = "Relleno de labios con ácido hialurónico en Pereira: $990.000"
_LAB["h1"] = "Relleno de labios con ácido hialurónico <em>en Pereira</em>"
_LAB["desc"] = ("¿Te da miedo que se note? El relleno de labios con ácido hialurónico en Pereira cuesta $990.000 y la valoración "
                "se abona. Qué esperar y qué revisar antes.")
_LAB["sub_hero"] = ("¿Quieres los labios más definidos, más hidratados o con un poco más de volumen? Se hace con ácido hialurónico, "
                    "cuesta $990.000 y antes te valora en persona la Dra. Valeria Enciso, médica estética, en la Torre Médica Oval de Pereira.")
_LAB["boton_hero"] = "Pide tu valoración por WhatsApp"
_LAB["aviso_hero"] = "Valoración presencial en la Torre Médica Oval, consultorio 904, Pereira."
_LAB["autor"] = "Texto: The Skin Haus · Actualizado el 31 de diciembre de 2026 · Fuentes consultadas el 31 de diciembre de 2026."
_LAB["fecha"] = "2026-12-31"
_LAB["about_ld"] = {"@type": "MedicalProcedure", "name": "Relleno de labios con ácido hialurónico",
                    "description": "Aplicación de ácido hialurónico en los labios para definir el contorno, hidratar o dar un volumen "
                                   "sutil, después de una valoración médica.",
                    "bodyLocation": "Labios"}
_LAB["faq"] = [
    ("¿Cuánto cobran por un relleno de labios en Pereira?", "$990.000 el ácido hialurónico en labios. Si al valorarte vemos que "
     "necesitas otra zona o más producto, te lo decimos antes de empezar, y los $150.000 de la valoración se descuentan de tu tratamiento."),
    _LAB["faq"][1],   # ¿Cuánto dura el relleno de labios?
    _LAB["faq"][2],   # ¿Se puede revertir?
    ("¿Se va a notar que me hice algo?", "La idea es que se note que te ves bien, no qué te hiciste."),
    ("¿Dónde hacerme un relleno de labios en Pereira?", "Con un médico, después de una valoración presencial y con un producto de ácido "
     "hialurónico con registro INVIMA que puedas verificar. La " + _fte(F_FDA_CONS, "FDA") + " recomienda no comprar rellenos que se venden "
     "directo al público ni inyectárselos uno mismo. En The Skin Haus te atendemos en la Torre Médica Oval de Pereira."),
    ("¿Cuántos ml de ácido hialurónico se ponen en los labios?", "No hay una cantidad fija: depende de tu boca y de si buscas hidratar, "
     "definir o dar volumen. Lo decidimos al verte. En "
     "<a href=\"blog/cuanto-rinde-1-ml-de-acido-hialuronico\">cuánto rinde 1 ml de ácido hialurónico</a> te explicamos por qué."),
    _LAB["faq"][4],   # ¿Y si lo que me preocupa es la piel alrededor de la boca? (misma pregunta: PREGUNTAS_7DIC)
    ("¿Me lo puedo hacer si estoy embarazada o lactando?", "No es el momento. La " + _fte(F_FDA_REL, "FDA") + " dice que no se conoce la "
     "seguridad de los rellenos durante el embarazo ni la lactancia. Si quieres, lo hablamos en la valoración y lo dejamos para después."),
]
_LAB["secciones"] = [
    ("Relleno de labios natural en Pereira",
     "<p>Si lo que te frena es el miedo a que se note, empecemos por ahí. Un relleno de labios no tiene que ser “más boca”. Puede ser solo "
     "perfilar el borde, corregir una asimetría leve o devolver hidratación a unos labios que se ven secos.</p>"
     "<p>Antes de poner producto miramos tu cara completa: la nariz, el mentón, cómo sonríes. La boca tiene que verse en armonía con todo lo "
     "demás. Si lo que buscas es el rostro completo, lo planeamos como una <a href=\"armonizacion-facial\">armonización facial</a>; si quieres "
     "saber qué más se hace con este producto, mira <a href=\"acido-hialuronico\">ácido hialurónico en Pereira</a>.</p>"
     "<p>Un relleno es un procedimiento médico, no un tratamiento cosmético, según la " + _fte(F_FDA_REL, "FDA") + ".</p>"),
    ("Hidratar, definir o dar volumen: qué esperar de cada uno",
     "<p>Antes de hablar de cantidad, piensa qué quieres que cambie.</p>"
     "<div class=\"tabla\"><table><thead><tr><th>Lo que buscas</th><th>Qué puedes esperar</th><th>Qué no esperar</th></tr></thead><tbody>"
     "<tr><td><strong>Hidratar</strong></td><td>Mejor textura y menos líneas finas en el labio.</td><td>Que cambie el tamaño. Si es lo único "
     "que quieres, lee <a href=\"blog/como-hidratar-los-labios-sin-agrandarlos\">cómo hidratar los labios sin agrandarlos</a>.</td></tr>"
     "<tr><td><strong>Definir</strong></td><td>Un borde más nítido, o una asimetría leve más pareja.</td><td>Una boca más grande.</td></tr>"
     "<tr><td><strong>Volumen sutil</strong></td><td>Un poco más de cuerpo, en poca cantidad.</td><td>Una boca distinta a la tuya.</td></tr>"
     "</tbody></table></div>"
     "<p>A veces es una mezcla de las tres.</p>"),
    ("Para quién sí y para quién no",
     "<ul><li><strong>Suele ser para ti</strong> si quieres un cambio pequeño y que se siga viendo como tu boca. La " + _fte(F_ASPS_CAND, "ASPS") + " "
     "(la sociedad de cirujanos plásticos de Estados Unidos) describe como buen candidato a los rellenos a quien está sano, no fuma y tiene "
     "metas realistas.</li>"
     "<li><strong>Embarazo o lactancia: se aplaza.</strong> No se conoce la seguridad de los rellenos en esas etapas (" + _fte(F_FDA_REL, "FDA") + ").</li>"
     "<li><strong>Labio inflamado o infectado: primero se maneja eso.</strong> La " + _fte(F_FDA_REL, "FDA") + " indica aplazar el relleno "
     "hasta controlar la inflamación. Si te salen fuegos (herpes labial), cuéntalo antes (" + _fte(F_AAD_REL, "AAD") + ").</li>"
     "<li><strong>Problemas de coagulación o alergias graves: dilo antes.</strong> La " + _fte(F_FDA_REL, "FDA") + " pide avisar si tienes "
     "un trastorno de la coagulación, alergias graves o has tenido una reacción alérgica fuerte (anafilaxia), y también si tienes alergia a "
     "la lidocaína.</li>"
     "<li><strong>Medicamentos y suplementos: cuéntalos todos.</strong> La " + _fte(F_AAD_REL, "AAD") + " pide mencionar también los de venta "
     "libre, como aspirina o ibuprofeno, los anticoagulantes como la warfarina y suplementos como vitamina E, ajo, jengibre o hierba de San "
     "Juan, aunque hayas dejado de tomarlos hace un tiempo.</li>"
     "<li><strong>Si buscas los labios de otra persona, no es para ti.</strong> Te decimos con franqueza qué le va a tu cara.</li></ul>"),
    ("Cómo saber si te lo aplican con seguridad",
     "<p>Antes de cualquier relleno de labios, en Pereira o donde sea, revisa estas cinco cosas:</p>"
     "<ol><li><strong>Que te valore un médico en persona.</strong> Para la " + _fte(F_FDA_CONS, "FDA") + ", lo indicado es un profesional de "
     "la salud con licencia y experiencia en rellenos.</li>"
     "<li><strong>Que el producto tenga registro INVIMA.</strong> Pide el nombre y búscalo en la " + _fte(F_INVIMA, "consulta de registros del INVIMA") + ".</li>"
     "<li><strong>Que la jeringa venga sellada y con su etiqueta.</strong> La " + _fte(F_FDA_CONS, "FDA") + " recomienda productos en "
     "jeringas prellenadas o frascos sellados y bien etiquetados.</li>"
     "<li><strong>Que sea con aguja o cánula, nunca con una «pluma» sin aguja.</strong> La " + _fte(F_FDA_PLUMA, "FDA advirtió en 2021") + " "
     "que no se usen dispositivos sin aguja para inyectar rellenos de labios, porque se han reportado lesiones graves, algunas permanentes, en la piel, los labios y los ojos.</li>"
     "<li><strong>Que no sea un relleno comprado por internet ni que te lo pongas tú.</strong> Pueden ser falsos o estar contaminados "
     "(" + _fte(F_FDA_CONS, "FDA") + ").</li></ol>"
     "<p>Puedes hacernos estas mismas preguntas en la valoración. El paso a paso para verificar al médico está en "
     "<a href=\"blog/como-elegir-medico-estetico-en-pereira\">cómo elegir médico estético en Pereira</a>.</p>"),
    ("Tu primer relleno de labios, paso a paso",
     "<p>Primero miramos tu boca en reposo, al hablar y al sonreír, porque el labio cambia mucho con el movimiento. Luego decidimos contigo "
     "qué cambiar.</p>"
     "<p>La aplicación toma de 30 a 45 minutos. Al salir, los labios pueden verse más grandes de lo que van a quedar: la inflamación leve dura "
     "de 24 a 72 horas. No los juzgues el primer día.</p>"
     "<p>Empezamos con poca cantidad. Si cuando baja la inflamación sientes que faltó un poco, se completa después. Quitar también se puede, "
     "con <a href=\"blog/que-es-la-hialuronidasa-y-para-que-sirve\">hialuronidasa</a>, pero preferimos no necesitarlo.</p>"),
    ("Lo que puede pasar después",
     "<ul><li><strong>Lo frecuente.</strong> Moretones, hinchazón, enrojecimiento, dolor o picazón donde se inyectó. Suelen aparecer pronto "
     "y muchas veces se van en días o semanas (" + _fte(F_FDA_CONS, "FDA") + "). Más detalle en "
     "<a href=\"blog/morados-e-inflamacion-despues-del-acido-hialuronico\">morados e inflamación después del ácido hialurónico</a>.</li>"
     "<li><strong>Lo serio.</strong> El riesgo más importante es que el relleno entre a un vaso sanguíneo por accidente. Puede causar muerte "
     "de la piel, un derrame cerebral o ceguera, y el daño puede ser permanente (" + _fte(F_FDA_CONS, "FDA") + ").</li>"
     "<li><strong>Cuándo no esperar.</strong> Si la piel cerca de la zona se pone blanca, gris o azulada, si el dolor es fuera de lo normal "
     "o si notas cambios en la visión, la " + _fte(F_FDA_REL, "FDA") + " pide atención médica inmediata. Llámanos o ve a "
     "urgencias en ese momento. No esperes a ver si se pasa.</li>"
     "<li><strong>No es para siempre.</strong> Según la " + _fte(F_FDA_CONS, "FDA") + ", el efecto de la mayoría de los rellenos aprobados es temporal. "
     "Cuánto te dura a ti lo explicamos en <a href=\"blog/cuanto-dura-el-relleno-de-labios\">cuánto dura el relleno de labios</a>.</li></ul>"),
    ("Antes de un evento",
     "<p>Si tienes una fecha importante, agenda con por lo menos dos semanas de margen: además de la inflamación, a veces aparece un "
     "pequeño morado. Y si es tu primera vez, dale más tiempo.</p>"),
    ("Cuánto cuesta el relleno de labios en Pereira",
     "<p>El ácido hialurónico en labios cuesta <strong>$990.000</strong>, el mismo valor de <a href=\"precios\">precios</a>, y la "
     "valoración se abona a ese valor.</p>"
     "<p>Si estás comparando, en <a href=\"blog/precio-del-relleno-de-labios-en-pereira\">precio del relleno de labios en Pereira</a> "
     "explicamos qué trae el valor y qué preguntar antes de pagar.</p>"),
]

# página de valoración
VALORACION_PASOS = [
    ("Conversamos", "Qué te gustaría mejorar, qué no quieres cambiar y qué te has hecho antes."),
    ("Te examinamos", "Miramos tu piel y tu rostro en reposo y en movimiento, o tus piernas si es vascular."),
    ("Te explicamos", "Las opciones que tienen sentido para ti, con tiempos, cuidados y costos claros."),
    ("Decides con calma", "Sin presión. En muchos casos puedes hacerte el tratamiento ese mismo día, si el médico lo considera adecuado."),
]
VALORACION_TRAER = [
    "Los medicamentos que tomas y si tienes alguna enfermedad o alergia",
    "Qué tratamientos te has hecho antes y cuándo",
    "Si estás embarazada o lactando, cuéntanoslo",
    "Tus preguntas anotadas en el celular",
]
# 7-dic-2026: valor de la valoración de medicina estética en Pereira, dictado por Laura (20, 24 y 30-nov-2026):
# $150.000 que se abonan al tratamiento. Solo Pereira: nunca poner aquí el valor ni el nombre de otra ciudad.
# Va en las páginas que venden (CON_PRECIO) y en /valoracion. PREGUNTAS_GENERALES[0] no se toca porque la usa
# /preguntas-frecuentes, congelada hasta el 20-dic-2026 (respuestas_ia.py); ese día se puede cambiar allá también.
FRASE_PRECIO_FAQ = " La valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."   # va al final de las preguntas de precio
VALORACION_PRECIO = "Tu valoración con la Dra. Valeria Enciso cuesta $150.000 y se abona a tu tratamiento."
COSTO_VALORACION = ("¿La valoración tiene costo?", "Sí. La valoración de medicina estética con la Dra. Valeria Enciso cuesta $150.000 y ese valor se abona a tu tratamiento. En la cita revisamos tu caso y definimos un plan, sin compromiso de hacerte ningún tratamiento. Si tu consulta es de medicina vascular, te confirmamos el valor al agendar.")
CON_PRECIO = ["bioestimuladores", "skinboosters", "peelings-medicos", "microagujas", "manchas-y-melasma",
              "relleno-de-labios", "tratamiento-de-ojeras", "hiperhidrosis", "cicatrices-de-acne",
              "limpieza-facial-medica",   # 23-dic-2026 (T39)
              "armonizacion-facial"]      # 25-dic-2026 (T45)
# 7-dic-2026 · Laura: "en Skin Haus son los mismos precios de noon" → los de noon (capacitacion.py PRECIOS, piezas de Laura del 1-oct-2026).
# Van en /precios y en la primera pantalla de cada página que NO está congelada (las de EN_CORTO esperan al 20-dic).
PRECIOS_TRAT = {
    "toxina-botulinica": [("Toxina botulínica", "$999.000")],
    "relleno-de-labios": [("Ácido hialurónico en labios", "$990.000")],
    "bioestimuladores": [("Sculptra", "$1.830.000"), ("Radiesse", "$1.830.000")],
    "skinboosters": [("Mesoterapia facial NCTF", "$810.000")],
    "tratamiento-de-ojeras": [("Mesoterapia de ojeras NCTF", "$540.000")],
    "microagujas": [("Nanopore", "$490.000"), ("Nanopore con ADN de salmón", "$702.000")],
    "peelings-medicos": [("Peeling Salipeel para poros abiertos", "$430.000")],
}
VALORACION_FAQ = [COSTO_VALORACION] + PREGUNTAS_GENERALES[1:] + [
    ("¿La valoración es presencial?", "Sí. Por WhatsApp te ayudamos a agendar y resolvemos dudas generales, pero el diagnóstico y el plan se hacen en persona, en la Torre Médica Oval de Pereira."),
    ("¿Cuánto dura la valoración?", "Lo suficiente para escucharte y examinarte sin afán. Si decides hacerte el tratamiento el mismo día, la cita se alarga lo que dure ese tratamiento."),
]

# Médica estética (confirmado por Laura 19-oct-2026). Mismo nombre y cargo que en noon.clinic/especialistas; no inventar títulos.
MEDICA_ESTETICA = dict(
    nombre="Dra. Valeria Enciso",
    titulo="Médica estética",
    foto="assets/equipo/valeria-enciso",   # + .webp / .jpg
    slug="dra-valeria-enciso",             # su página propia (27-oct-2026)
)

# Enlace "Escribir una reseña" de la ficha de Google Maps de The Skin Haus. PENDIENTE: la ficha aún no existe.
# Cuando exista, pegar aquí el enlace que da Google (g.page/r/…/review) y /resena redirige solo; el QR impreso no cambia.
RESENA_URL = ""


# Aliados con QR propio (plan del Comercializador, "Hoy 3", 4-nov-2026): theskinhaus.com.co/recomendada?de=<slug>
# El WhatsApp dice "vengo de parte de <nombre>" y Analytics cuenta el evento escaneo_aliado {aliado: slug}.
# Nombres revisados contra ~/Documents/Skin Haus - Ventas/Aliados en Pereira.xlsx (ahí van con el nombre largo:
# "Luminous Nails Pinares", "María Ángel Beauty Salon", "Italiss Hair Salon Studio"…; misma escritura).
# Un slug que no esté aquí se muestra con formato (guiones → espacios, mayúscula inicial).
ALIADOS = {
    "luminous-nails": "Luminous Nails",
    "figurin": "Figurín",
    "sentra-pilates": "Sentra Pilates",
    "maria-angel": "María Ángel",
    "italiss": "Italiss",
    "lashes-pereira": "Lashes Pereira",
    "clay-medina": "Clay Medina",
    "enjoy-pilates": "Enjoy Pilates",
    "yoda-yoga": "Yoda Yoga",
    "bocas-odontologia": "Bocas Odontología",
}
