"""Genera proyectos/*.html (casos de estudio) desde una sola plantilla.
Uso: py herramientas/casos.py   (desde la carpeta portafolio). Edita los textos en CASOS y vuelve a correrlo."""
from html import escape
from pathlib import Path

CASOS = [
  dict(id='detallitos', nombre='Detallitos A&F', etiqueta='Clienta real · en uso', lima=True,
       bajada='Catálogo de ramos hechos a mano para un emprendimiento de La Paz y El Alto, con pedido directo por WhatsApp.',
       datos=[('Clienta', 'Detallitos A&F'), ('Tipo', 'Catálogo con pedido por WhatsApp'), ('Año', '2026'), ('Estado', 'En uso')],
       foto=('detallitos.webp', 1440, 900, 'Detallitos A&F en la computadora: un ramo K-pop en un marco de arco'),
       bloques=[
         ('El problema', ['La dueña vendía solo por TikTok. Los ramos se perdían entre videos y cada pedido empezaba de cero por chat: «¿cuánto cuesta el de la foto?».'], None),
         ('Lo que hice', None, [
           'Un recorrido vertical, como historias: cada ramo en pantalla completa, dentro de un marco de arco.',
           'Colecciones con su propio color: Graduación, K-pop, Superhéroes, Para él y Rosas eternas.',
           'Una ventana de pedido con la ocasión, la frase de la banda y la fecha. El mensaje llega por WhatsApp con el link a la foto del ramo.',
           'Un tema de temporada (Navidad y graduaciones) que se activa o se quita con un solo cambio.',
           'Fotos reales de la tienda, mejoradas sin IA generativa: ningún ramo fue inventado.']),
         ('El resultado', ['La dueña aprobó la página y ya está en línea. Cada pedido llega con el ramo, la ocasión y la fecha, sin preguntas de ida y vuelta.'], None),
       ],
       galeria=[('detallitos-celular.webp', 1660, 891, 'Cuatro pantallas de celular: portada, temporada de graduaciones, un ramo K-pop y la ventana del pedido'),
                ('detallitos-colecciones.webp', 1264, 891, 'Un ramo de superhéroe, rosas azules con mariposa y el final con TikTok y WhatsApp'),
                ('detallitos-graduacion.webp', 1440, 900, 'Temporada de graduaciones en la computadora: tres ramos en abanico')],
       tecnologia='HTML · CSS · JavaScript · Python (rembg) · Netlify',
       vivo='https://detallitos-af.netlify.app/', codigo='https://github.com/Nobody2077/detallitos-af', siguiente='kola'),
  dict(id='kola', nombre='Kola', etiqueta='Demo de portafolio', lima=False,
       bajada='Página de lanzamiento para una bebida inventada: la botella en 3D gira y cambia de sabor mientras haces scroll.',
       datos=[('Marca', 'Kola (inventada)'), ('Tipo', 'Página de lanzamiento 3D'), ('Año', '2026'), ('Estado', 'Demo')],
       foto=('kola.webp', 1280, 800, 'Kola: una botellita de vidrio en 3D sobre fondo oscuro'),
       bloques=[
         ('La idea', ['Que una página se sienta como un comercial: el producto es el protagonista y el scroll cuenta la historia.'], None),
         ('Lo que hice', None, [
           'La botella está hecha con código (Three.js): vidrio, gotas de condensación y una etiqueta para cada sabor.',
           'Una sección fija de cuatro capítulos: el scroll controla el giro, el sabor y el color del fondo.',
           'Responsive según la forma de la pantalla. La probé en computadora, tablet y iPhone.',
           'Reglas de diseño propias: paleta, tipografía, espaciado y animaciones cortas.']),
       ],
       galeria=[('kola-lima.webp', 1280, 800, 'Capítulo Lima: la botella cambia de etiqueta y el fondo se vuelve verde'),
                ('kola-responsive.webp', 1827, 648, 'Kola en computadora, tablet y celular'),
                ('kola-final.webp', 1280, 800, 'El final con los tres sabores')],
       tecnologia='HTML · CSS · JavaScript · Three.js (WebGL) · GitHub Pages',
       vivo='https://nobody2077.github.io/kola-landing/', codigo='https://github.com/Nobody2077/kola-landing', siguiente='uyu'),
  dict(id='uyu', nombre='Uyu', etiqueta='Demo de portafolio', lima=False,
       bajada='Catálogo de poleras de una marca inventada: al pasar de un color a otro, la polera cambia como una cortina.',
       datos=[('Marca', 'Uyu (inventada)'), ('Tipo', 'Catálogo con pedido por WhatsApp'), ('Año', '2026'), ('Estado', 'Demo')],
       foto=('uyu.webp', 1280, 800, 'Uyu: la polera del modelo cambia de color justo en el borde entre dos láminas'),
       bloques=[
         ('La idea', ['Que elegir un color se sienta como probarse la polera.'], None),
         ('Lo que hice', None, [
           'Una sola foto, seis colores: la polera se tiñe por código y conserva sus arrugas y sombras.',
           'La cortina: cada foto se recorta justo en el borde de su lámina mientras te desplazas.',
           'Desplazamiento horizontal nativo: con el dedo, la rueda del mouse o las flechas.',
           'Pedido con precio por mayor automático, que se guarda aunque recargues y se envía por WhatsApp.']),
       ],
       galeria=[('uyu-celular.webp', 1591, 1040, 'Tres pantallas de celular: lámina negra, la cortina marino y vino, y el pedido'),
                ('uyu-pedido.webp', 1280, 800, 'Panel del pedido con dos poleras, total y botón de WhatsApp')],
       tecnologia='HTML · CSS · JavaScript · Python (rembg) · GitHub Pages',
       vivo='https://nobody2077.github.io/uyu-catalogo/', codigo='https://github.com/Nobody2077/uyu-catalogo', siguiente='detallitos'),
]

def e(s): return escape(s, quote=True)

def pagina(c):
    sig = next(x for x in CASOS if x['id'] == c['siguiente'])
    f, fw, fh, falt = c['foto']
    datos = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in c['datos'])
    bloques = ''
    for titulo, parrafos, lista in c['bloques']:
        cuerpo = ''.join(f'<p>{e(p)}</p>' for p in (parrafos or []))
        if lista: cuerpo += '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in lista) + '</ul>'
        bloques += f'\n    <div class="caso-texto"><h2>{e(titulo)}</h2><div>{cuerpo}</div></div>'
    galeria = ''.join(f'\n      <img src="../img/{g}" alt="{e(a)}" width="{w}" height="{h}" loading="lazy">' for g, w, h, a in c['galeria'])
    etiqueta_cls = 'etiqueta lima-fondo' if c['lima'] else 'etiqueta'
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['nombre'])} · Juan Yujra</title>
<meta name="description" content="{e(c['bajada'])}">
<meta name="theme-color" content="#0A0A0A">
<link rel="icon" href="../img/icono.svg" type="image/svg+xml">
<link rel="preload" href="../fonts/Archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../css/estilo.css">
<script>
  document.documentElement.classList.add('js');
  setTimeout(function () {{ if (!window.__listo) document.documentElement.classList.remove('js'); }}, 4000);
</script>
</head>
<body>
<!-- Generado por herramientas/casos.py: edita los textos allí, no aquí -->
<header class="nav">
  <a class="nav-marca" href="../index.html">Juan Yujra</a>
  <nav class="nav-links" aria-label="Secciones">
    <a href="../index.html#proyectos">Proyectos</a>
    <a href="../index.html#servicios">Servicios</a>
    <a href="../index.html#contacto">Contacto</a>
  </nav>
  <a class="boton lima nav-cta js-whatsapp" href="../index.html#contacto">Escríbeme</a>
</header>

<main>
  <section class="caso-cabeza oscuro">
    <div>
      <a class="volver" href="../index.html#proyectos"><span aria-hidden="true">←</span> Todos los proyectos</a>
      <p class="{etiqueta_cls}">{e(c['etiqueta'])}</p>
      <h1 class="js-settle"><span class="linea">{e(c['nombre'])}</span></h1>
      <p class="caso-bajada">{e(c['bajada'])}</p>
      <dl class="caso-datos">{datos}</dl>
    </div>
  </section>
  <div class="caso-portada oscuro">
    <img src="../img/{f}" alt="{e(falt)}" width="{fw}" height="{fh}" fetchpriority="high" style="view-transition-name: foto-{c['id']}">
  </div>
  <section class="claro">{bloques}
    <div class="galeria">{galeria}
    </div>
    <div class="caso-texto"><h2>Tecnología</h2><div><p>{e(c['tecnologia'])}</p>
      <div class="caso-botones">
        <a class="boton negro" href="{c['vivo']}">Ver en vivo</a>
        <a class="boton linea-negra" href="{c['codigo']}">Ver el código</a>
      </div></div></div>
  </section>
  <section class="oscuro">
    <a class="siguiente" href="{sig['id']}.html"><small>Siguiente proyecto</small><strong>{e(sig['nombre'])} <span aria-hidden="true">→</span></strong></a>
  </section>
</main>

<footer class="pie">
  <p>© 2026 Juan Yujra · Hecho a mano con HTML, CSS y GSAP</p>
  <p><a href="https://github.com/Nobody2077">github.com/Nobody2077</a></p>
</footer>

<script src="../js/vendor/gsap.min.js" defer></script>
<script src="../js/vendor/ScrollTrigger.min.js" defer></script>
<script src="../js/redes.js" defer></script>
<script src="../js/main.js" defer></script>
</body>
</html>
'''

for c in CASOS:
    Path(f"proyectos/{c['id']}.html").write_text(pagina(c), encoding='utf-8', newline='')
    print('proyectos/' + c['id'] + '.html')
