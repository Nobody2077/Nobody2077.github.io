// Juan Yujra · portafolio
// Animaciones con GSAP + ScrollTrigger. Cada bloque va dentro de seguro(): si uno falla, los demás siguen.
// Sin JavaScript (o si GSAP no carga) la página se ve completa y quieta.

// ---------- Tus datos de contacto: cámbialos SOLO aquí ----------
// Si un dato queda vacío (''), ese botón o red no aparece.
const CONTACTO = {
  whatsapp: '59168093701', // 591 + número, sin "+" ni espacios
  mensaje: 'Hola Juan, vi tu portafolio y quiero cotizar una página para mi negocio.',
  redes: [
    { red: 'github',    nombre: 'GitHub',    url: 'https://github.com/Nobody2077' },
    { red: 'tiktok',    nombre: 'TikTok',    url: '' },
    { red: 'instagram', nombre: 'Instagram', url: '' },
    { red: 'linkedin',  nombre: 'LinkedIn',  url: '' },
    { red: 'facebook',  nombre: 'Facebook',  url: '' },
    { red: 'correo',    nombre: 'Correo',    url: '' },   // 'mailto:tu@correo.com'
  ],
};

const raiz = document.documentElement;
const reducir = matchMedia('(prefers-reduced-motion: reduce)').matches;
const hayGsap = typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined';
const animar = hayGsap && !reducir;
window.__listo = true;              // la red de seguridad del <head> ya no hace falta
if (!animar) raiz.classList.remove('js');

function seguro(nombre, fn) {
  try { fn(); } catch (e) { console.warn('[' + nombre + ']', e); }
}

// ---------- WhatsApp y redes ----------
seguro('contacto', () => {
  if (CONTACTO.whatsapp) {
    const url = 'https://wa.me/' + CONTACTO.whatsapp + '?text=' + encodeURIComponent(CONTACTO.mensaje);
    document.querySelectorAll('.js-whatsapp').forEach((a) => {
      a.href = url; a.target = '_blank'; a.rel = 'noopener';
    });
  }
  const lista = document.querySelector('.js-redes');
  if (!lista) return;
  for (const r of CONTACTO.redes) {
    if (!r.url) continue;
    const li = document.createElement('li');
    const a = document.createElement('a');
    a.href = r.url;
    if (!r.url.startsWith('mailto:')) { a.target = '_blank'; a.rel = 'noopener'; }
    const d = (window.ICONOS_REDES || {})[r.red];
    if (d) a.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '"/></svg>';
    a.append(r.nombre);
    li.append(a); lista.append(li);
  }
});

// ---------- Navegación del color de la sección que tiene debajo ----------
seguro('nav', () => {
  const nav = document.querySelector('.nav');
  const secciones = document.querySelectorAll('main > section, main > div, .pie');
  const revisar = () => {
    const y = nav.offsetHeight / 2;
    for (const s of secciones) {
      const r = s.getBoundingClientRect();
      if (r.top <= y && r.bottom > y) { nav.classList.toggle('sobre-claro', s.classList.contains('claro')); break; }
    }
  };
  addEventListener('scroll', revisar, { passive: true }); revisar();
});

// ---------- Fichas: sus fotos se turnan mientras están a la vista ----------
// Así una ficha «se mueve» aunque solo tenga capturas. Con «reducir movimiento» queda la primera foto.
seguro('fichas', () => {
  if (reducir) return;
  const visibles = new Set();
  const obs = new IntersectionObserver((entradas) => {
    for (const en of entradas) en.isIntersecting ? visibles.add(en.target) : visibles.delete(en.target);
  }, { threshold: 0.4 });
  document.querySelectorAll('.ficha-fotos').forEach((f) => { if (f.querySelectorAll('img').length > 1) obs.observe(f); });
  setInterval(() => {
    if (document.hidden) return;
    visibles.forEach((f) => {
      const imgs = [...f.querySelectorAll('img')];
      const i = imgs.findIndex((im) => im.classList.contains('activa'));
      imgs[i].classList.remove('activa');
      imgs[(i + 1) % imgs.length].classList.add('activa');
    });
  }, 2800);
});

// ---------- Filtros de la página de trabajos ----------
// Con View Transitions, las fichas que quedan se acomodan con animación en vez de saltar.
seguro('filtros', () => {
  const botones = document.querySelectorAll('.filtro');
  if (!botones.length) return;
  const fichas = document.querySelectorAll('.rejilla .ficha');
  function filtrar(cat) {
    botones.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filtro === cat)));
    fichas.forEach((f) => { f.hidden = cat !== 'todos' && !f.dataset.cat.split(' ').includes(cat); });
    history.replaceState(null, '', cat === 'todos' ? location.pathname : '#' + cat);
  }
  botones.forEach((b) => b.addEventListener('click', () => {
    const cat = b.dataset.filtro;
    if (document.startViewTransition && !reducir) document.startViewTransition(() => filtrar(cat));
    else filtrar(cat);
  }));
  const inicial = location.hash.slice(1);
  if ([...botones].some((b) => b.dataset.filtro === inicial)) filtrar(inicial);
});

if (animar) {
  gsap.registerPlugin(ScrollTrigger);
  const EASE = 'expo.out';           // la misma idea que cubic-bezier(.22,1,.36,1) del CSS

  // ---------- Títulos que se «asientan» ----------
  // Cada línea va dentro de una máscara: sube desde abajo, un poco inclinada, y termina recta.
  function prepararTitulo(h) {
    const lineas = h.querySelectorAll('.linea');
    const internos = [...(lineas.length ? lineas : [h])].map((l) => {
      const m = document.createElement('span'); m.className = 'mascara';
      const i = document.createElement('span');
      while (l.firstChild) i.append(l.firstChild);
      m.append(i); l.append(m);
      return i;
    });
    gsap.set(internos, { yPercent: 115, skewY: 4, transformOrigin: '0% 100%' });
    return gsap.timeline({ paused: true }).to(internos, {
      yPercent: 0, skewY: 0, duration: 0.9, ease: 'power4.out', stagger: 0.09,
    });
  }

  seguro('titulos', () => {
    document.querySelectorAll('.js-settle').forEach((h) => {
      const tl = prepararTitulo(h);
      if (h.closest('.hero')) { gsap.delayedCall(0.15, () => tl.play()); return; }
      ScrollTrigger.create({ trigger: h, start: 'top 88%', once: true, onEnter: () => tl.play() });
    });
  });

  // ---------- Portada: los teléfonos se reparten como cartas (solo la PRIMERA visita) ----------
  // Inspirado en el arco de tarjetas de «Reelmark» (MotionSites). Reglas: corta, sin pantalla de carga,
  // se salta tocando o haciendo scroll, y una sola vez por visita (sessionStorage).
  seguro('portada', () => {
    if (!document.querySelector('.hero')) return;
    gsap.to('.hero .entra', { opacity: 1, y: 0, duration: 0.8, ease: EASE, stagger: 0.08, delay: 0.45 });
    // solo los teléfonos que se ven (en el celular 3 de 6 están ocultos)
    const tels = gsap.utils.toArray('.tel').filter((t) => t.offsetParent !== null);
    const centro = document.querySelector('.tel-2');
    let yaVista = false;
    try { yaVista = sessionStorage.getItem('intro-cartas') === '1'; sessionStorage.setItem('intro-cartas', '1'); } catch (e) { /* modo privado */ }

    // La intro NO toca el transform del CSS (que ubica cada teléfono): mueve sus propias variables
    // --ix/--iy/--ir/--is, que el CSS suma con las propiedades sueltas translate/rotate/scale.
    // Al terminar todas valen 0 (o 1), así que no queda nada que limpiar.
    if (yaVista) {   // segunda vez en la visita: una entrada discreta y ya
      gsap.from(tels, { opacity: 0, '--iy': '24px', duration: 0.6, ease: EASE, stagger: 0.04, clearProps: 'opacity' });
      return;
    }
    // ¿Cuánto le falta a cada teléfono para quedar encima del del centro? (se mide antes de mover nada)
    const c = centro.getBoundingClientRect();
    const falta = tels.map((t) => {
      const r = t.getBoundingClientRect();
      return { x: c.left + c.width / 2 - (r.left + r.width / 2), y: c.top + c.height / 2 - (r.top + r.height / 2) };
    });
    const giro = (i) => ((i % 2 ? 4 : -3) + i * 0.7) + 'deg';           // un mazo «a mano», no perfecto
    const desdeCentro = (el) => Math.abs(tels.indexOf(el) - tels.indexOf(centro)); // 0 centro, 1 vecinos...

    gsap.set(tels, {
      '--ix': (i) => falta[i].x + 'px', '--iy': (i) => falta[i].y + 120 + 'px',
      '--ir': giro, '--is': 0.92, opacity: 0,
      zIndex: (i, el) => (el === centro ? 5 : 4 - desdeCentro(el)),    // en el mazo, Uyu arriba
    });
    const tl = gsap.timeline({ delay: 0.15 });
    tl.to(tels, { '--iy': (i) => falta[i].y + 'px', opacity: 1, duration: 0.5, ease: 'power3.out' })   // 1) el mazo sube
      .to(tels, {                                                                                       // 2) y se reparte
        '--ix': '0px', '--iy': '0px', '--ir': '0deg', '--is': 1,
        duration: 0.95, ease: 'expo.out', stagger: (i, el) => desdeCentro(el) * 0.06,
      }, 0.5)
      .set(tels, { clearProps: 'opacity,zIndex' });

    // saltar: si tocan, hacen scroll o usan el teclado, termina al instante
    const eventos = ['pointerdown', 'wheel', 'touchstart', 'keydown'];
    const saltar = () => { tl.progress(1); quitar(); };
    const quitar = () => eventos.forEach((ev) => removeEventListener(ev, saltar));
    eventos.forEach((ev) => addEventListener(ev, saltar, { passive: true }));
    tl.eventCallback('onComplete', quitar);
  });

  // ---------- Entrar al teléfono: al bajar, el de Uyu crece hasta llenar la pantalla ----------
  // Inspirado en «Laptop Portfolio» (MotionSites). Solo transform/opacity: lo mueve la tarjeta gráfica.
  // El zoom usa las propiedades sueltas translate/scale (con variables CSS) para no pisar el transform
  // que ubica cada teléfono.
  seguro('entrar', () => {
    const hero = document.querySelector('.hero');
    const tel = document.querySelector('.tel-2');
    if (!hero || !tel) return;
    const otros = () => gsap.utils.toArray('.tel:not(.tel-2)');
    const textos = '.hero-texto > *';

    const mm = gsap.matchMedia();

    // PC: «pin falso» (sin pin real, para que no quede una pantalla negra muerta después del fundido).
    // La portada sube normal; el teléfono baja lo mismo (--dy, lineal) y además viaja al centro de la
    // pantalla (--dx/--cy, suave) mientras crece hasta cubrirla.
    mm.add('(min-width: 901px)', () => {
      const medir = () => {   // centro visible del teléfono en la portada (offset*: sin contar animaciones)
        const caja = tel.parentElement.getBoundingClientRect(), h = hero.getBoundingClientRect();
        return {
          dx: innerWidth / 2 - (caja.left - h.left + tel.offsetLeft),
          cy: innerHeight / 2 - (caja.top - h.top + tel.offsetTop),
          s: Math.max(innerWidth / tel.offsetWidth, innerHeight / tel.offsetHeight) * 1.25, // cubre la pantalla y sobra
        };
      };
      let m = medir();
      const tl = gsap.timeline({
        scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: 0.5,
          invalidateOnRefresh: true, onRefreshInit: () => { m = medir(); } },
      });
      tl.fromTo(tel, { '--dy': '0px' }, { '--dy': () => hero.offsetHeight + 'px', ease: 'none', duration: 1 }, 0) // lineal: si no, «flota»
        .to(textos, { opacity: 0, ease: 'power1.in', duration: 0.3, stagger: 0.02 }, 0)
        // OJO: con scale de GSAP escribiría un transform y apagaría translate/rotate/scale sueltos
        // (el teléfono quedaría congelado). Por eso se usa la variable --s.
        .fromTo(otros(), { '--s': 1 }, { opacity: 0, '--s': 0.9, ease: 'power2.in', duration: 0.3 }, 0)
        .fromTo(tel, { '--dx': '0px', '--cy': '0px', '--s': 1 }, {
          '--dx': () => m.dx + 'px', '--cy': () => m.cy + 'px', '--s': () => m.s, ease: 'power2.inOut', duration: 0.42,
        }, 0.03)   // cubre todo antes de que Proyectos alcance a asomarse por los costados
        .to(tel, { opacity: 0, ease: 'none', duration: 0.22 }, 0.78);   // la pantalla se funde y deja ver Proyectos
      return () => gsap.set([tel, ...otros(), textos], { clearProps: 'all' });
    });

    // Celular: NO se fija la sección (la barra del navegador cambia el alto y da tirones). «Pin falso»:
    // mientras la página sube, el teléfono baja EXACTAMENTE lo mismo, así parece quieto en el centro.
    mm.add('(max-width: 900px)', () => {
      const caja = tel.parentElement;
      const recorrido = () => innerHeight * 0.75;                       // cuánto scroll dura el efecto
      const centrar = () => -(tel.offsetTop + tel.offsetHeight / 2 - caja.offsetHeight / 2); // del centro de la caja al del teléfono
      const cubre = () => Math.max(innerWidth / tel.offsetWidth, innerHeight / tel.offsetHeight) * 1.2;
      // mientras el teléfono tapa la pantalla, Proyectos esperaría escondido debajo y su título pasaría
      // sin verse: se le agrega aire arriba igual a lo que dura el efecto, y llega justo al fundido
      const proyectos = document.querySelector('.proyectos');
      const espacio = () => { if (proyectos) proyectos.style.marginTop = recorrido() * 0.85 + 'px'; };
      espacio();
      const tl = gsap.timeline({
        scrollTrigger: { trigger: caja, start: 'center center', end: () => '+=' + recorrido(), scrub: 0.3,
          invalidateOnRefresh: true, onRefreshInit: espacio },
      });
      tl.fromTo(tel, { '--dy': '0px' }, { '--dy': () => recorrido() + centrar() + 'px', ease: 'none', duration: 1 }, 0) // lineal: si no, «flota»
        .fromTo(otros(), { '--s': 1 }, { opacity: 0, '--s': 0.9, ease: 'power2.in', duration: 0.3 }, 0)
        .fromTo(tel, { '--s': 1 }, { '--s': cubre, ease: 'power2.inOut', duration: 0.75 }, 0.05)
        .to(tel, { opacity: 0, ease: 'none', duration: 0.22 }, 0.78);
      return () => { gsap.set([tel, ...otros()], { clearProps: 'all' }); if (proyectos) proyectos.style.marginTop = ''; };
    });
  });

  // ---------- La frase que se enciende palabra por palabra ----------
  seguro('frase', () => {
    const p = document.querySelector('.js-frase');
    if (!p) return;
    const palabras = p.textContent.trim().split(/\s+/);
    p.textContent = '';
    palabras.forEach((w, i) => {
      const s = document.createElement('span'); s.className = 'palabra'; s.textContent = w;
      p.append(s); if (i < palabras.length - 1) p.append(' ');
    });
    p.setAttribute('aria-label', palabras.join(' '));
    gsap.to(p.querySelectorAll('.palabra'), {
      opacity: 1, ease: 'none', stagger: 0.1,
      scrollTrigger: { trigger: p, start: 'top 78%', end: 'bottom 42%', scrub: 0.4 },
    });
  });

  // ---------- Proyectos y servicios: entran al aparecer ----------
  seguro('entradas', () => {
    gsap.utils.toArray('.lista-servicios li, .servicios-pie, .caso-texto, .galeria img, .caso-cta').forEach((el) => {
      gsap.from(el, {
        y: 48, opacity: 0, duration: 0.9, ease: EASE,
        scrollTrigger: { trigger: el, start: 'top 90%', once: true },
      });
    });
  });

  // ---------- Galería de proyectos: avanza hacia el costado mientras bajas (solo PC) ----------
  seguro('galeria', () => {
    const sec = document.querySelector('.proyectos');
    const pista = sec && sec.querySelector('.pista');
    if (!pista) return;
    gsap.matchMedia().add('(min-width: 901px)', () => {
      raiz.classList.add('js-pin');
      // la última ficha termina alineada con el margen derecho
      const galeria = sec.querySelector('.galeria-h');
      const distancia = () => pista.scrollWidth - innerWidth + 2 * parseFloat(getComputedStyle(galeria).paddingLeft);
      gsap.to(pista, {
        x: () => -distancia(), ease: 'none',
        scrollTrigger: { trigger: sec, start: 'top top', end: () => '+=' + distancia(), pin: true, scrub: 0.6, invalidateOnRefresh: true, anticipatePin: 1 },
      });
      return () => raiz.classList.remove('js-pin');
    });
  });

  // ---------- Proceso: sección fijada solo en pantallas grandes ----------
  // En el celular, fijar secciones da tirones (la barra del navegador cambia el alto), así que ahí
  // cada paso solo aparece cuando llega a la vista.
  seguro('proceso', () => {
    if (!document.querySelector('.proceso')) return;
    const mm = gsap.matchMedia();
    mm.add('(min-width: 901px)', () => {
      const tl = gsap.timeline({
        scrollTrigger: { trigger: '.proceso', start: 'top top', end: '+=140%', pin: true, scrub: 0.6, anticipatePin: 1 },
      });
      tl.fromTo('.barra-llena', { scaleX: 0 }, { scaleX: 1, ease: 'none', duration: 4 }, 0);
      gsap.utils.toArray('.paso').forEach((paso, i) => {
        tl.from(paso, { y: 40, opacity: 0, duration: 0.6, ease: 'power3.out' }, i * 1.0 + 0.05);
      });
    });
    mm.add('(max-width: 900px)', () => {
      gsap.utils.toArray('.paso').forEach((paso) => {
        gsap.from(paso, { x: -24, opacity: 0, duration: 0.8, ease: EASE, scrollTrigger: { trigger: paso, start: 'top 88%', once: true } });
      });
    });
  });

  // ---------- Anillo de herramientas ----------
  // Los logos van en un círculo inclinado que gira solo, despacio, en el sentido del último scroll;
  // si bajas rápido, acelera un momento. Los de atrás se apagan para que se lea la profundidad.
  seguro('anillo', () => {
    const anillo = document.querySelector('.anillo');
    if (!anillo) return;
    const escena = anillo.parentElement;
    const items = [...anillo.children];
    const n = items.length;
    anillo.classList.add('gira');

    let angulo = 0, sentido = 1, empuje = 0, visible = false, radio = 0;
    const medir = () => { radio = Math.min(escena.clientWidth * (innerWidth < 700 ? 0.5 : 0.4), 460); };
    medir(); addEventListener('resize', medir);
    ScrollTrigger.create({
      trigger: '.herramientas', start: 'top bottom', end: 'bottom top',
      onToggle: (st) => { visible = st.isActive; },
      onUpdate: (st) => {
        sentido = st.direction;
        empuje = Math.min(Math.abs(st.getVelocity()) / 60, 40);
      },
    });
    function dibujar() {
      items.forEach((li, i) => {
        const a = ((i * 360) / n + angulo) * (Math.PI / 180);
        const x = Math.sin(a) * radio, z = Math.cos(a) * radio, y = Math.cos(a) * radio * 0.28;
        // los de adelante se acercan (z > 0) y crecen; los de atrás se alejan y se achican
        li.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, ${(z * 0.55).toFixed(1)}px)`;
        li.style.opacity = (0.15 + 0.85 * ((Math.cos(a) + 1) / 2) ** 1.5).toFixed(3);
      });
    }
    dibujar();
    gsap.ticker.add((t, dt) => {
      if (!visible) return;
      empuje *= 0.94;                                // el empujón se apaga solo
      angulo += sentido * (0.012 + empuje * 0.004) * dt;
      dibujar();
    });
  });
}
