# Juan Yujra · Portafolio

**[Ver el portafolio →](https://nobody2077.github.io/)**

Mi portafolio para clientes: páginas y apps web para negocios que venden por redes. Cada proyecto tiene su
**caso de estudio**, y al abrirlo la foto de la tarjeta crece hasta convertirse en la portada de la página nueva.

## Técnicas

| Técnica | Cómo |
|---|---|
| Títulos que se asientan | Cada línea va dentro de una máscara. Sube con `yPercent` y `skewY` hasta quedar recta (GSAP, `power4.out`) |
| Frase que se enciende | Cada palabra pasa de 16 % a 100 % de opacidad atada al scroll (`ScrollTrigger`, `scrub`) |
| Proceso fijado | `pin` + `scrub`: la barra lima se llena y los pasos aparecen en orden. Solo en pantallas grandes |
| Anillo de herramientas | Logos en un círculo 3D inclinado que gira en el sentido del scroll y acelera según la velocidad |
| Transición entre páginas | **View Transitions API**: `@view-transition { navigation: auto; }` y el mismo `view-transition-name` en la foto de las dos páginas |
| Navegación | Toma el color de la sección que tiene debajo |

**Robusta:**
- Cada animación corre dentro de `seguro()`: si una falla, las demás siguen.
- Sin JavaScript la página se ve completa.
- Con «reducir movimiento» no hay animaciones ni transiciones.
- En el celular no se fija ninguna sección, porque da tirones.

## Sistema visual

Negro `#0A0A0A`, blanco cálido `#F7F7F2` y **un solo acento**, verde lima `#C8F53C`. Una sola familia de letra,
**Archivo**, alojada aquí mismo: expandida (`font-stretch: 125%`) para los títulos y normal para el texto.

## Archivos

```
├── index.html              portada, enfoque, proyectos, servicios, proceso, herramientas y contacto
├── proyectos/*.html        casos de estudio (generados)
├── css/estilo.css
├── js/main.js              animaciones y datos de contacto (CONTACTO, arriba del todo)
├── js/redes.js             íconos de redes (Simple Icons, CC0)
├── js/vendor/              GSAP 3.15.1 + ScrollTrigger
├── herramientas/casos.py   genera los casos de estudio desde una sola plantilla
└── img/                    capturas en WebP y logos (Simple Icons, CC0)
```

Para cambiar el texto de un caso de estudio, edita `herramientas/casos.py` y corre `py herramientas/casos.py`.

## Verlo en tu PC

```bash
npx serve .
```

*Las capturas de Detallitos A&F se muestran con permiso de la dueña.*
