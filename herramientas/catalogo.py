"""EL CATÁLOGO: todos los trabajos en un solo lugar.

De aquí salen:
  - proyectos/<id>.html  (un caso de estudio por trabajo)
  - trabajos.html        (todos, con filtros por categoría)
  - la galería de la portada (index.html, entre <!-- DESTACADOS:INICIO --> y <!-- DESTACADOS:FIN -->)

Para agregar un trabajo: copia un bloque de PROYECTOS, cambia los textos y las fotos (en img/) y corre:
    py herramientas/catalogo.py

Regla de los textos: mostramos QUÉ hace y CÓMO lo usa la persona, no la receta (sin tecnologías ni código).
"""
from html import escape
from pathlib import Path
import re

CATEGORIAS = [('web', 'Páginas web'), ('apps', 'Apps'), ('juegos', 'Juegos'), ('ia', 'IA')]

# destacado=True: aparece en la galería de la portada (en este orden)
PROYECTOS = [
  dict(id='uyu', nombre='Uyu', cat=['web'], etiqueta='Demo de portafolio', destacado=True,
       resumen='Catálogo de poleras con efecto cortina.',
       bajada='Catálogo de poleras de una marca inventada: al pasar de un color a otro, la polera cambia como una cortina.',
       datos=[('Marca', 'Uyu (inventada)'), ('Tipo', 'Catálogo con pedido'), ('Año', '2026'), ('Estado', 'Demo')],
       fotos=['uyu.webp', 'uyu-pedido.webp'],
       galeria=['uyu-celular.webp', 'uyu-pedido.webp'],
       reto='Que elegir un color se sienta como probarse la polera.',
       como=['Cada color es una lámina que se pasa con el dedo, como historias.',
             'Al pasar de un color a otro, la polera del modelo cambia justo en el borde, como una cortina.',
             'Se elige la talla, se arma el pedido y el precio por mayor se calcula solo.',
             'El pedido se guarda aunque recargues la página y se envía por WhatsApp.'],
       vivo=('Ver la demo en vivo', 'https://nobody2077.github.io/uyu-catalogo/')),

  dict(id='kola', nombre='Kola', cat=['web'], etiqueta='Demo de portafolio', destacado=True,
       resumen='Página de lanzamiento con una botella en 3D.',
       bajada='Página de lanzamiento para una bebida inventada: la botella en 3D gira y cambia de sabor mientras bajas.',
       datos=[('Marca', 'Kola (inventada)'), ('Tipo', 'Lanzamiento en 3D'), ('Año', '2026'), ('Estado', 'Demo')],
       fotos=['kola.webp', 'kola-lima.webp', 'kola-final.webp'],
       galeria=['kola-lima.webp', 'kola-responsive.webp', 'kola-final.webp'],
       reto='Que una página se sienta como un comercial: el producto es el protagonista y el scroll cuenta la historia.',
       como=['La botella gira mientras bajas y cambia de sabor en cada capítulo.',
             'El fondo y la etiqueta cambian de color con cada sabor.',
             'Al final aparecen los tres sabores juntos.',
             'Se adapta a la computadora, la tablet y el celular.'],
       vivo=('Ver la demo en vivo', 'https://nobody2077.github.io/kola-landing/')),

  dict(id='nucleo', nombre='NÚCLEO', cat=['web'], etiqueta='Demo de portafolio', destacado=True,
       resumen='Una PC que se desarma pieza por pieza mientras bajas.',
       bajada='Página para un servicio inventado de PCs a medida: bajas y la torre se abre sola, pieza por pieza, hasta quedar completamente desarmada.',
       datos=[('Marca', 'NÚCLEO (inventada)'), ('Tipo', 'Lanzamiento en 3D'), ('Año', '2026'), ('Estado', 'Demo')],
       fotos=['trabajos/nucleo-1.webp', 'trabajos/nucleo-2.webp', 'trabajos/nucleo-3.webp'],
       galeria=['trabajos/nucleo-celular.webp', 'trabajos/nucleo-2.webp', 'trabajos/nucleo-3.webp'],
       reto='Que alguien que no sabe de computadoras entienda qué está comprando, sin una lista de datos técnicos.',
       como=['Al bajar, el vidrio, los ventiladores, la tarjeta gráfica y las demás piezas salen una por una. Si subes, la PC se vuelve a armar.',
             'Cada pieza se detiene un momento, una línea la señala y un texto corto explica para qué sirve.',
             'La torre es un modelo 3D propio, hecho desde cero.',
             'En el celular la torre queda arriba y el texto abajo.',
             'Todo el recorrido termina en pedir una cotización por WhatsApp.'],
       vivo=('Ver la demo en vivo', 'https://nobody2077.github.io/nucleo-pc/')),

  dict(id='altura', nombre='ALTURA', cat=['web'], etiqueta='Demo de portafolio', destacado=True,
       resumen='Lanzamiento de una bebida con una lata en 3D que se gira con el dedo.',
       bajada='Página para una bebida energética inventada con frutas bolivianas: la lata en 3D se gira con el dedo y cambia de sabor.',
       datos=[('Marca', 'ALTURA (inventada)'), ('Tipo', 'Lanzamiento en 3D'), ('Año', '2026'), ('Estado', 'Demo')],
       fotos=['trabajos/altura-1.webp', 'trabajos/altura-2.webp'],
       galeria=['trabajos/altura-celular.webp', 'trabajos/altura-2.webp'],
       reto='Que la gente pueda «agarrar» el producto antes de comprarlo: girar la lata, verla de cerca y elegir su sabor.',
       como=['Arrastras con el mouse o con el dedo y la lata gira en tus manos.',
             'Al cambiar de sabor da un giro rápido y la etiqueta cambia en pleno giro.',
             'Toda la página toma el color del sabor: achachairú, maracuyá, tumbo o pitahaya.',
             'En el celular la lata queda arriba y siempre se ve completa.'],
       vivo=('Ver la demo en vivo', 'https://nobody2077.github.io/altura-3d/')),

  dict(id='kuri', nombre='KURI', cat=['web'], etiqueta='Demo de portafolio', destacado=True,
       resumen='Página de una miel con una abeja 3D que vuela mientras bajas.',
       bajada='Página para una miel inventada de los Yungas: mientras bajas, una abeja en 3D vuela de flor en flor y se posa en cada sección.',
       datos=[('Marca', 'KURI (inventada)'), ('Tipo', 'Página animada'), ('Año', '2026'), ('Estado', 'Demo')],
       fotos=['trabajos/kuri-1.webp', 'trabajos/kuri-2.webp', 'trabajos/kuri-3.webp'],
       galeria=['trabajos/kuri-celular.webp', 'trabajos/kuri-2.webp', 'trabajos/kuri-3.webp'],
       reto='Contar de dónde viene una miel sin un muro de texto: que una abeja guíe la visita.',
       como=['La abeja vuela de una sección a otra a medida que bajas y se posa junto a una flor.',
             'En los giros se ladea y baja en picada, como un avión.',
             'En la computadora se inclina hacia el cursor.',
             'En el celular sigue otra ruta, más chica, para no tapar el texto.',
             'Basada en el diseño gratuito Honey Bee de MotionSites; la marca, los textos y la abeja son míos.'],
       vivo=('Ver la demo en vivo', 'https://nobody2077.github.io/kuri-miel/')),

  dict(id='nacar', nombre='Nácar Nail Studio', cat=['web'], etiqueta='Demo de portafolio', destacado=True,
       resumen='Salón de uñas: pruebas el color sobre una mano y reservas.',
       bajada='Página para un salón de uñas inventado de La Paz: pruebas colores sobre una mano, el color inunda la página y reservas por WhatsApp.',
       datos=[('Marca', 'Nácar (inventada)'), ('Tipo', 'Probador con reserva'), ('Año', '2026'), ('Estado', 'Demo')],
       fotos=['trabajos/nacar-1.webp', 'trabajos/nacar-2.webp', 'trabajos/nacar-3.webp'],
       galeria=['trabajos/nacar-celular.webp', 'trabajos/nacar-intro.webp', 'trabajos/nacar-2.webp'],
       reto='Que una clienta pueda ver cómo le quedaría un color antes de ir al salón, y reservar sin escribir mucho.',
       como=['La portada abre una ventana con forma de uña entre las letras del nombre.',
             'Tocas un color: las uñas se pintan mientras la mano se cierra y se abre, y el color inunda la página.',
             'Un frasco de esmalte en 3D gira y cambia de color; también se gira con el dedo.',
             'Al bajar, una manicura se pinta paso a paso, de la cutícula a la punta.',
             'Reservas por WhatsApp con el color ya escrito en el mensaje.'],
       vivo=('Ver la demo en vivo', 'https://nobody2077.github.io/nacar-nail-studio/')),

  dict(id='detallitos', nombre='Detallitos A&F', cat=['web'], etiqueta='Clienta real · en uso', lima=True, destacado=True,
       resumen='Catálogo de ramos con pedido por WhatsApp.',
       bajada='Catálogo de ramos hechos a mano para un emprendimiento de La Paz y El Alto, con pedido directo por WhatsApp.',
       datos=[('Clienta', 'Detallitos A&F'), ('Tipo', 'Catálogo con pedido'), ('Año', '2026'), ('Estado', 'En uso')],
       fotos=['detallitos.webp', 'detallitos-graduacion.webp'],
       galeria=['detallitos-celular.webp', 'detallitos-colecciones.webp', 'detallitos-graduacion.webp'],
       reto='La dueña vendía solo por TikTok. Los ramos se perdían entre videos y cada pedido empezaba de cero por chat: «¿cuánto cuesta el de la foto?».',
       como=['Las clientas recorren los ramos como historias: uno por pantalla, con su foto en grande.',
             'Cada colección tiene su color: Graduación, K-pop, Superhéroes, Para él y Rosas eternas.',
             'Al tocar «Pedir», eligen la ocasión, la frase de la banda y la fecha.',
             'El pedido llega al WhatsApp de la tienda ya armado, con el link a la foto del ramo.',
             'En temporada, la página se viste de Navidad y graduaciones.'],
       resultado='La dueña aprobó la página y ya está en línea. Cada pedido llega con el ramo, la ocasión y la fecha, sin preguntas de ida y vuelta.',
       vivo=('Ver la página en vivo', 'https://detallitos-af.netlify.app/')),

  dict(id='merengue', nombre='Nube de Merengue', cat=['web'], etiqueta='Demo de portafolio',
       resumen='Página para una pastelería, con pedido por WhatsApp.',
       bajada='Página para una pastelería inventada de Sopocachi: lo que sale del horno, pedidos por WhatsApp, horario y cómo llegar.',
       datos=[('Marca', 'Nube de Merengue (inventada)'), ('Tipo', 'Página para tu negocio'), ('Año', '2026'), ('Estado', 'Demo')],
       fotos=['trabajos/merengue-1.webp', 'trabajos/merengue-2.webp', 'trabajos/merengue-3.webp'],
       galeria=['trabajos/merengue-celular.webp', 'trabajos/merengue-2.webp', 'trabajos/merengue-3.webp'],
       reto='Una pastelería de barrio necesita que la encuentren, que vean qué hay hoy y que le escriban sin vueltas.',
       como=['Un cartel dice si está «Abierto ahora» o cuándo abre, con la hora de La Paz.',
             'Cada producto tiene su foto, su precio y un botón «Pedir» que abre WhatsApp con el mensaje listo.',
             'Los pedidos especiales llegan con la fecha, las porciones y el sabor.',
             'Horario, dirección y mapa para llegar.'],
       vivo=('Ver la demo en vivo', 'https://nobody2077.github.io/nube-de-merengue/')),

  dict(id='inventario', nombre='Inventario Tienda', cat=['apps'], etiqueta='En uso en una tienda', destacado=True,
       resumen='App de inventario para el mostrador de una tienda de ropa.',
       bajada='App para la tablet del mostrador: encuentra cualquier prenda en un segundo, con su foto, precio y stock.',
       datos=[('Para', 'Una tienda de ropa'), ('Tipo', 'App para tablet'), ('Año', '2026'), ('Estado', 'En uso')],
       fotos=['trabajos/inventario-1.webp', 'trabajos/inventario-2.webp', 'trabajos/inventario-3.webp', 'trabajos/inventario-4.webp'],
       galeria=['trabajos/inventario-2.webp', 'trabajos/inventario-3.webp', 'trabajos/inventario-5.webp'],
       reto='Un vendedor nuevo tarda semanas en memorizar precios, colores y tallas, y la clienta no puede esperar.',
       como=['Escribe «falda roja» y en un segundo ve la foto, el precio y cuántas quedan.',
             'Encuentra la prenda aunque se escriba sin tildes o en plural.',
             'Stock por talla y color, con botones de categoría grandes para el dedo.',
             'Registra cada venta y muestra lo vendido hoy, en 7 y en 30 días.',
             'Funciona sin internet.'],
       resultado='Se usa en el mostrador de la tienda: cualquier vendedor responde precio y stock al instante.'),

  dict(id='bitacora', nombre='Bitácora RPG', cat=['apps'], etiqueta='Uso diario',
       resumen='Mi vida organizada como un juego de rol.',
       bajada='App para tablet que convierte la organización personal en un juego de rol: misiones, experiencia y niveles.',
       datos=[('Para', 'Uso personal'), ('Tipo', 'App para tablet'), ('Año', '2026'), ('Estado', 'En uso')],
       fotos=['trabajos/bitacora-1.webp', 'trabajos/bitacora-3.webp', 'trabajos/bitacora-5.webp', 'trabajos/bitacora-4.webp'],
       galeria=['trabajos/bitacora-2.webp', 'trabajos/bitacora-3.webp', 'trabajos/bitacora-4.webp', 'trabajos/bitacora-6.webp'],
       reto='Organizarme sin aburrirme: que cumplir tareas se sienta como avanzar en un juego.',
       como=['Las tareas son misiones: completarlas da experiencia.',
             'Cada área de la vida (estudios, salud, hogar, proyectos y personal) sube de nivel por separado.',
             'Un libro de cuentas con ahorros y una lista de deseos conectada al saldo.',
             'Un diario con estados de ánimo y fotos.',
             'Es privada: funciona sin internet y se abre con PIN o huella.'],
       resultado='La uso todos los días en mi tablet.'),

  dict(id='saurio', nombre='SaurioNavidad', cat=['apps'], etiqueta='Regalo de Navidad',
       resumen='Un árbol de Navidad que crece con recuerdos.',
       bajada='App que hice para regalar en Navidad: un árbol que crece con cada foto, nota o audio que guardas.',
       datos=[('Para', 'Un regalo'), ('Tipo', 'App para celular'), ('Año', '2026'), ('Estado', 'En uso')],
       fotos=['trabajos/saurio-1.webp', 'trabajos/saurio-2.webp'],
       galeria=['trabajos/saurio-1.webp', 'trabajos/saurio-2.webp'],
       reto='Un regalo de Navidad que se pueda abrir un poquito cada día.',
       como=['Cada foto, nota o audio que guardas se vuelve una esfera del árbol.',
             'En diciembre, un calendario desbloquea un recuerdo por día.',
             'Un cofre de cápsulas que solo se abren en su fecha.',
             'Un dinosaurio acompaña, entre nieve y villancicos.'],
       resultado='Está instalada en el celular de quien la recibió, y cada actualización se instala sin perder los recuerdos.'),

  dict(id='bigotes', nombre='Escuadrón Bigotes', cat=['juegos'], etiqueta='Próximamente en Google Play', destacado=True,
       resumen='Combate aéreo para celular con un hámster aviador.',
       bajada='Juego de aviones para celular: un hámster aviador pilota su biplano en una guerra entre naciones de hámsters.',
       datos=[('Para', 'Celulares Android'), ('Tipo', 'Juego'), ('Año', '2026'), ('Estado', 'Terminado')],
       fotos=['trabajos/bigotes-1.webp', 'trabajos/bigotes-2.webp', 'trabajos/bigotes-4.webp'],
       galeria=['trabajos/bigotes-2.webp', 'trabajos/bigotes-3.webp', 'trabajos/bigotes-4.webp'],
       reto='Un juego original para celular, con personajes, naciones y emblemas propios, inspirado en la Primera Guerra Mundial.',
       como=['Pilotas un biplano y persigues a los ases enemigos entre las nubes.',
             'Modos misión y supervivencia por oleadas.',
             'Ocho aviones con mejoras y fichas históricas.',
             'Clima con tormentas y rayos, y progreso con bellotas y niveles.']),

  dict(id='boxing', nombre='Boxing Meca', cat=['juegos', 'ia'], etiqueta='Proyecto personal',
       resumen='Boxeo de robots que se controla con tus brazos.',
       bajada='Juego de boxeo de robots que se juega frente a la cámara: tus brazos reales mueven los brazos de tu robot.',
       datos=[('Para', 'Computadora con cámara'), ('Tipo', 'Juego'), ('Año', '2026'), ('Estado', 'Jugable')],
       fotos=['trabajos/boxing-1.webp', 'trabajos/boxing-2.webp'],
       galeria=['trabajos/boxing-1.webp', 'trabajos/boxing-2.webp', 'trabajos/boxing-3.webp'],
       reto='Que el control sea tu propio cuerpo: sin mando, solo la cámara.',
       como=['Te sientas frente a la cámara y tus brazos mueven los del robot.',
             'Reconoce recto, gancho y uppercut por el movimiento de tu mano.',
             'Te cubres con los puños e inclinas el cuerpo para esquivar.',
             'El rival se adapta a ti, con tres dificultades.',
             'Funciona en el navegador, sin internet.']),

  dict(id='yatiri', nombre='Yatiri', cat=['juegos'], etiqueta='Proyecto en equipo',
       resumen='Juego web inspirado en la cultura aymara.',
       bajada='Mini videojuego web: eres un yatiri que reúne la mesa de ofrenda y devuelve el equilibrio a la Pachamama.',
       datos=[('Para', 'Navegador'), ('Tipo', 'Juego'), ('Año', '2026'), ('Estado', 'Jugable')],
       fotos=['trabajos/yatiri-1.webp'],
       galeria=['trabajos/yatiri-1.webp'],
       reto='Llevar la cultura de La Paz y El Alto a un juego que cualquiera pueda jugar en el navegador.',
       como=['Nivel 1, el Mercado de las Brujas: recoge los ingredientes esquivando a los Anchanchus.',
             'Nivel 2, la Ceja de El Alto: enemigos que te persiguen y granizo.',
             'Nivel 3, la lectura de la coca: un juego de memoria con símbolos andinos.',
             'Puntaje y ranking de los 5 mejores.'],
       vivo=('Jugar ahora', 'https://nobody2077.github.io/-Aprendizaje-Basado-en-Retos-Videojuego/')),

  dict(id='tami', nombre='Tami', cat=['ia'], etiqueta='Feria Unifranz 2026', destacado=True,
       resumen='Orientadora vocacional con avatar 3D y voz.',
       bajada='Asistente virtual que conversa con los postulantes en un stand de feria y les ayuda a elegir carrera.',
       datos=[('Para', 'Feria Unifranz'), ('Tipo', 'Asistente con IA'), ('Año', '2026'), ('Estado', 'Presentada')],
       fotos=['trabajos/tami-1.webp', 'trabajos/tami-2.webp', 'trabajos/tami-3.webp'],
       galeria=['trabajos/tami-2.webp', 'trabajos/tami-3.webp', 'trabajos/tami-4.webp'],
       reto='Que un postulante indeciso pueda preguntar lo que quiera sobre las carreras, conversando, en un stand con mucha gente.',
       como=['Conversa por micrófono o teclado y responde con voz.',
             'Muestra la ficha de cada carrera con un código QR para llevársela en el celular.',
             'Un modo expositora explica cómo funciona por dentro.',
             'Todo corre en la misma computadora, sin internet.'],
       resultado='Presentada en la Feria Unifranz 2026, en El Alto, el 25 de noviembre.'),

  dict(id='toy', nombre='Toy Detector', cat=['ia', 'apps'], etiqueta='Proyecto académico',
       resumen='App que reconoce juguetes con la cámara.',
       bajada='App para tablet que reconoce dos juguetes en tiempo real con la cámara, sin internet.',
       datos=[('Para', 'Tablet Android'), ('Tipo', 'App con IA'), ('Año', '2026'), ('Estado', 'Terminada')],
       fotos=['trabajos/toy-1.webp', 'trabajos/toy-2.webp', 'trabajos/toy-3.webp'],
       galeria=['trabajos/toy-1.webp', 'trabajos/toy-2.webp', 'trabajos/toy-3.webp'],
       reto='Enseñarle a una app a reconocer dos juguetes concretos, con fotos tomadas por mí.',
       como=['Apuntas con la cámara y la app marca cada juguete con su nombre.',
             'Le enseñé con fotos propias, tomadas y marcadas a mano.',
             'Funciona en la tablet, sin internet.'],
       resultado='En las pruebas en el aula reconoce los dos juguetes con 90 a 96 % de seguridad.'),

  dict(id='puppet', nombre='Gesture Puppet', cat=['ia', 'juegos'], etiqueta='Proyecto personal',
       resumen='Un personaje 3D que obedece los gestos de tu mano.',
       bajada='Un personaje 3D unido a tus dedos con hilos de marioneta: obedece los gestos de tu mano frente a la cámara.',
       datos=[('Para', 'Computadora con cámara'), ('Tipo', 'Experiencia interactiva'), ('Año', '2026'), ('Estado', 'Jugable')],
       fotos=['trabajos/puppet-1.webp', 'trabajos/puppet-2.webp'],
       galeria=['trabajos/puppet-1.webp', 'trabajos/puppet-2.webp'],
       reto='Mover un personaje solo con la mano, como un titiritero.',
       como=['Palma abierta: saluda. Índice: corre hacia donde apuntas.',
             'Dos dedos: camina. Puño: golpea. Pinza: salta.',
             'Hilos de marioneta unen tus dedos con el personaje.',
             'La imagen de la cámara nunca sale de tu computadora.']),

  dict(id='daemon', nombre='Daemon', cat=['ia'], etiqueta='En desarrollo',
       resumen='Vigila tu aula virtual y te avisa por Telegram.',
       bajada='Asistente para universitarios que trabajan y estudian: vigila el aula virtual y avisa por Telegram cuando hay algo nuevo.',
       datos=[('Para', 'Universitarios'), ('Tipo', 'Asistente con IA'), ('Año', '2026'), ('Estado', 'En desarrollo')],
       fotos=[], galeria=[],
       tarjeta=('Nueva tarea en tu aula', 'Aprobar', 'Rechazar'),
       reto='Quien trabaja y estudia no puede revisar el aula virtual a cada rato, y una tarea nueva o un cambio de fecha se pasa fácil.',
       como=['Revisa tu aula virtual cada 30 minutos y te avisa por Telegram solo lo nuevo.',
             'Si ya tienes tu trabajo listo, lo entregas desde el celular.',
             'Nada se entrega sin tu aprobación: te llega la captura y decides.',
             'Funciona con la IA que elijas.']),
]

RAIZ = Path(__file__).resolve().parent.parent

def e(s): return escape(s, quote=True)


def visual(p, pre, cargar='lazy'):
    """Las fotos que se turnan en la tarjeta, o la tarjeta tipográfica si no hay fotos."""
    vt = f' style="view-transition-name: foto-{p["id"]}"'
    if not p['fotos']:
        a, b, c = p['tarjeta']
        return (f'<div class="ficha-fotos ficha-tipo"{vt} aria-hidden="true"><span class="tipo-nombre">{e(p["nombre"])}</span>'
                f'<span class="tipo-aviso">{e(a)}</span><span class="tipo-botones"><b>{e(b)}</b><i>{e(c)}</i></span></div>')
    imgs = ''.join(f'<img src="{pre}img/{f}" alt="" loading="{cargar if i == 0 else "lazy"}"{" class=activa" if i == 0 else ""}>'
                   for i, f in enumerate(p['fotos']))
    return f'<div class="ficha-fotos"{vt}>{imgs}</div>'


def ficha(p, pre=''):
    cls = 'etiqueta lima-fondo' if p.get('lima') else 'etiqueta'
    return (f'<a class="ficha" href="{pre}proyectos/{p["id"]}.html" data-cat="{" ".join(p["cat"])}">'
            f'{visual(p, pre)}'
            f'<span class="ficha-info"><span class="{cls}">{e(p["etiqueta"])}</span>'
            f'<strong>{e(p["nombre"])}</strong><span class="ficha-resumen">{e(p["resumen"])}</span></span></a>')


def cabeza(titulo, descripcion, pre):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descripcion)}">
<meta name="theme-color" content="#0A0A0A">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(descripcion)}">
<meta property="og:image" content="https://nobody2077.github.io/img/compartir.jpg">
<link rel="icon" href="{pre}img/icono.svg" type="image/svg+xml">
<link rel="preload" href="{pre}fonts/Archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}css/estilo.css">
<script>
  document.documentElement.classList.add('js');
  setTimeout(function () {{ if (!window.__listo) document.documentElement.classList.remove('js'); }}, 4000);
</script>
</head>
<body>
<!-- Generado por herramientas/catalogo.py: edita los textos allí, no aquí -->
<header class="nav">
  <a class="nav-marca" href="{pre}index.html">Juan Yujra</a>
  <nav class="nav-links" aria-label="Secciones">
    <a href="{pre}trabajos.html">Trabajos</a>
    <a href="{pre}index.html#servicios">Servicios</a>
    <a href="{pre}index.html#contacto">Contacto</a>
  </nav>
  <a class="boton lima nav-cta js-whatsapp" href="{pre}index.html#contacto">Escríbeme</a>
</header>
'''


def pie(pre):
    return f'''
<footer class="pie">
  <p>© 2026 Juan Yujra · La Paz y El Alto, Bolivia</p>
  <p><a href="https://github.com/Nobody2077">github.com/Nobody2077</a></p>
</footer>

<script src="{pre}js/vendor/gsap.min.js" defer></script>
<script src="{pre}js/vendor/ScrollTrigger.min.js" defer></script>
<script src="{pre}js/redes.js" defer></script>
<script src="{pre}js/main.js" defer></script>
</body>
</html>
'''


def caso(p, sig):
    pre = '../'
    datos = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in p['datos'])
    if p['fotos']:
        portada = f'<img src="../img/{p["fotos"][0]}" alt="{e(p["nombre"])}: {e(p["resumen"])}" fetchpriority="high" style="view-transition-name: foto-{p["id"]}">'
    else:
        portada = visual(p, pre).replace('class="ficha-fotos ficha-tipo"', 'class="ficha-fotos ficha-tipo caso-tipo"')
    bloques = f'\n    <div class="caso-texto"><h2>El reto</h2><div><p>{e(p["reto"])}</p></div></div>'
    bloques += '\n    <div class="caso-texto"><h2>Cómo funciona</h2><div><ul>' + ''.join(f'<li>{e(i)}</li>' for i in p['como']) + '</ul></div></div>'
    if p.get('resultado'):
        bloques += f'\n    <div class="caso-texto"><h2>Resultado</h2><div><p>{e(p["resultado"])}</p></div></div>'
    galeria = ''
    if p['galeria']:
        galeria = '\n    <div class="galeria">' + ''.join(f'\n      <img src="../img/{g}" alt="{e(p["nombre"])}" loading="lazy">' for g in p['galeria']) + '\n    </div>'
    vivo = ''
    if p.get('vivo'):
        vivo = f'<a class="boton linea-negra" href="{p["vivo"][1]}">{e(p["vivo"][0])}</a>'
    cls = 'etiqueta lima-fondo' if p.get('lima') else 'etiqueta'
    return cabeza(f'{p["nombre"]} · Juan Yujra', p['bajada'], pre) + f'''
<main>
  <section class="caso-cabeza oscuro">
    <div>
      <a class="volver" href="../trabajos.html"><span aria-hidden="true">←</span> Todos los trabajos</a>
      <p class="{cls}">{e(p["etiqueta"])}</p>
      <h1 class="js-settle"><span class="linea">{e(p["nombre"])}</span></h1>
      <p class="caso-bajada">{e(p["bajada"])}</p>
      <dl class="caso-datos">{datos}</dl>
    </div>
  </section>
  <div class="caso-portada oscuro">
    {portada}
  </div>
  <section class="claro">{bloques}{galeria}
    <div class="caso-cta">
      <p>¿Quieres algo así para tu negocio?</p>
      <div class="caso-botones"><a class="boton negro js-whatsapp" href="../index.html#contacto">Cotizar por WhatsApp</a>{vivo}</div>
    </div>
  </section>
  <section class="oscuro">
    <a class="siguiente" href="{sig["id"]}.html"><small>Siguiente trabajo</small><strong>{e(sig["nombre"])} <span aria-hidden="true">→</span></strong></a>
  </section>
</main>
''' + pie(pre)


def trabajos():
    filtros = '<button type="button" class="filtro" data-filtro="todos" aria-pressed="true">Todos</button>' + ''.join(
        f'<button type="button" class="filtro" data-filtro="{k}" aria-pressed="false">{e(v)} <span>{sum(k in p["cat"] for p in PROYECTOS)}</span></button>'
        for k, v in CATEGORIAS)
    fichas = '\n    '.join(ficha(p) for p in PROYECTOS)
    return cabeza('Trabajos · Juan Yujra', 'Páginas web, apps, juegos e IA hechos por Juan Yujra.', '') + f'''
<main>
  <section class="trabajos-cabeza oscuro">
    <div>
      <h1 class="titulo-seccion js-settle"><span class="linea">Trabajos</span></h1>
      <p class="caso-bajada">Páginas web, apps, juegos e IA. Toca uno para ver cómo funciona.</p>
      <div class="filtros" role="group" aria-label="Filtrar por categoría">{filtros}</div>
    </div>
  </section>
  <section class="oscuro trabajos-lista">
    <div class="rejilla">
    {fichas}
    </div>
  </section>
  <section class="claro trabajos-cta">
    <div>
      <h2 class="titulo-seccion js-settle"><span class="linea">¿Tienes una idea?</span></h2>
      <a class="boton negro grande js-whatsapp" href="index.html#contacto">Cotizar por WhatsApp</a>
    </div>
  </section>
</main>
''' + pie('')


def destacados():
    fichas = '\n      '.join(ficha(p) for p in PROYECTOS if p.get('destacado'))
    total = len(PROYECTOS)
    return f'''<!-- DESTACADOS:INICIO (generado por herramientas/catalogo.py) -->
<section class="proyectos oscuro" id="proyectos">
  <div class="proyectos-cabeza">
    <h2 class="titulo-seccion js-settle"><span class="linea">Proyectos</span></h2>
    <a class="boton linea-blanca" href="trabajos.html">Ver los {total} trabajos</a>
  </div>
  <div class="galeria-h">
    <div class="pista">
      {fichas}
      <a class="ficha ficha-todos" href="trabajos.html"><strong>Ver todos los trabajos</strong><span class="ficha-resumen">Páginas web, apps, juegos e IA</span><span class="flecha" aria-hidden="true">→</span></a>
    </div>
  </div>
</section>
<!-- DESTACADOS:FIN -->'''


if __name__ == '__main__':
    for i, p in enumerate(PROYECTOS):
        sig = PROYECTOS[(i + 1) % len(PROYECTOS)]
        (RAIZ / 'proyectos' / f'{p["id"]}.html').write_text(caso(p, sig), encoding='utf-8', newline='')
    (RAIZ / 'trabajos.html').write_text(trabajos(), encoding='utf-8', newline='')
    idx = RAIZ / 'index.html'
    t = idx.read_text(encoding='utf-8')
    t, n = re.subn(r'<!-- DESTACADOS:INICIO.*?<!-- DESTACADOS:FIN -->', lambda m: destacados(), t, flags=re.S)
    assert n == 1, 'no encontré las marcas DESTACADOS en index.html'
    idx.write_text(t, encoding='utf-8', newline='')
    print(f'{len(PROYECTOS)} casos, trabajos.html y la galería de la portada')
