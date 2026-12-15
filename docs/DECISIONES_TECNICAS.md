# Decisiones técnicas iniciales

**Estado:** Paso 1 completado  
**Proyecto:** Catálogo público de joyería

## Alcance

El sitio permitirá:

- Visualizar productos de joyería.
- Navegar por categorías:
  - Anillos de compromiso.
  - Aros.
  - Colgantes.
  - Perlas preciosas.
- Consultar imágenes, descripción, materiales, precio y disponibilidad.
- Contactar directamente al vendedor mediante WhatsApp.
- Compartir enlaces individuales de productos.
- Adaptarse a móvil, tablet y escritorio.

## Rutas mínimas obligatorias

| Ruta | Propósito | Acceso |
|---|---|---|
| `/` | Inicio y presentación del catálogo | Público |
| `/anillos-de-compromiso` | Catálogo de anillos de compromiso | Público |
| `/argollas-de-matrimonio` | Catálogo de argollas de matrimonio | Público |
| `/aros` | Catálogo de aros | Público |
| `/aros-recien-nacido` | Catálogo de aros recién nacido | Público |
| `/colgantes` | Catálogo de colgantes | Público |
| `/collares-con-perlas` | Catálogo de collares con perlas | Público |
| `/colleras` | Catálogo de colleras | Público |
| `/reparaciones` | Servicio de reparación y mantenimiento | Público |
| `/tasacion` | Servicio de reporte y tasación de joyas | Público |
| `/garantia` | Información del certificado de garantía | Público |
| `/anillos` | Catálogo general de anillos | Público |
| `/anillos-para-el` | Catálogo de anillos para él | Público |
| `/pulseras` | Catálogo de pulseras | Público |
| `/productos/[slug]` | Detalle de un producto | Público |
| `/nosotros` | Información de la joyería | Público |
| `/contacto` | Información y canales de contacto | Público |
| `/admin` | Administración del catálogo | Protegido |
| `/politica-de-privacidad` | Política de privacidad | Público |

La ruta `/admin` debe ser un área protegida. No debe exponer funciones de
edición ni datos administrativos a visitantes no autenticados.

El sitio **no** incluirá en esta etapa:

- Carrito de compras.
- Pago en línea.
- Gestión de usuarios.
- Inventario en tiempo real.
- Panel de administración completo, salvo la ruta base protegida `/admin`, que
  queda reservada para una etapa posterior.
- Base de datos o CMS.

## Stack seleccionado

- **Astro:** framework principal y generación de páginas estáticas.
- **TypeScript:** tipado del catálogo y del código.
- **Tailwind CSS:** estilos responsive y sistema visual.
- **Datos locales:** archivo TypeScript o JSON durante el MVP.
- **WhatsApp `wa.me`:** canal de contacto del vendedor.

## Criterios de la decisión

- El proyecto es principalmente informativo y de catálogo.
- La generación estática reduce complejidad y mejora el rendimiento.
- Astro evita enviar JavaScript innecesario al navegador.
- TypeScript ayuda a mantener consistente la información de cada producto.
- Tailwind permite construir rápidamente una interfaz responsive.
- El catálogo local permite validar la experiencia antes de incorporar una
  base de datos o CMS.

## Siguiente paso

El proyecto Astro ya fue creado en `joyeria/`, su compilación fue verificada y
la configuración Git ya está lista. El modelo de producto fue definido en
`joyeria/src/types/product.ts`. La estructura de carpetas, el catálogo de
prueba, placeholders locales, layout global, vistas filtradas y detalle
dinámico también fueron creados. La configuración de WhatsApp quedó preparada
mediante `joyeria/.env.example` y el número real fue configurado localmente en
`joyeria/.env`. El generador de enlaces también fue implementado en
`joyeria/src/config/contact.ts`. Los botones de WhatsApp ya fueron agregados a
las tarjetas y al detalle de producto. El servidor local ya está ejecutándose
en `http://localhost:4321`. Las cuatro rutas informativas y de prototipo
faltantes fueron creadas y las rutas mínimas responden correctamente. Las 11
rutas pasaron la revisión estructural de responsive y accesibilidad; `/admin`
aún requiere autenticación antes de producción. Los enlaces de WhatsApp fueron
verificados en 8 páginas y 23 enlaces, sin enviar mensajes reales. Se crearon
pruebas automatizadas con Vitest: 5 pruebas pasaron correctamente y el build
también fue exitoso. Vitest fue actualizado a `5.1.2` para corregir las
vulnerabilidades detectadas y `npm audit` finaliza con 0 vulnerabilidades. La
documentación del proyecto quedó disponible en `joyeria/README.md`.
