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

El sitio **no** incluirá en esta etapa:

- Carrito de compras.
- Pago en línea.
- Gestión de usuarios.
- Inventario en tiempo real.
- Panel de administración.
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

Instalar Node.js LTS y npm, correspondiente al paso 2 del plan:

```powershell
node --version
npm --version
```
