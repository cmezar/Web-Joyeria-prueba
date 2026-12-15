# Emporio Joyas

Catálogo público de Emporio Joyas construido con Astro, TypeScript y Tailwind CSS.
Permite consultar productos y contactar al vendedor por WhatsApp. No incluye
venta en línea, carrito ni pagos.

El diseño utiliza un enfoque mobile-first y se adapta a teléfonos, tablets y
escritorios.

## Identidad visual

La interfaz utiliza una adaptación moderna de la paleta tradicional de Emporio
Joyas:

- Marfil cálido: fondos principales.
- Burdeos profundo: marca, títulos destacados y acciones principales.
- Dorado: acentos, enlaces activos y llamados de atención.
- Oliva: detalles secundarios.
- Verde: reservado para acciones de WhatsApp.

## Requisitos

- Node.js LTS.
- npm.
- Número de WhatsApp del vendedor en formato internacional.

Verificar:

```powershell
node --version
npm --version
```

## Instalación

Desde esta carpeta (`joyeria/`):

```powershell
npm install
Copy-Item .env.example .env
```

Editar `.env` y completar:

```env
PUBLIC_WHATSAPP_PHONE=56912345678
PUBLIC_SITE_URL=https://www.emporiojoyas.cl
PUBLIC_GTM_ID=GTM-XXXXXXX
```

Usar código de país, sin `+`, espacios ni guiones. Nunca subir `.env`.

`PUBLIC_GTM_ID` es opcional durante desarrollo. Antes de publicar, reemplázalo
por el ID real de tu contenedor de Google Tag Manager.

## SEO y Google Tag Manager

El sitio incluye títulos y descripciones por página, URLs canónicas cuando se
configura `PUBLIC_SITE_URL`, etiquetas Open Graph, datos estructurados de la
joyería y de cada producto, `sitemap.xml` y `robots.txt`.

Para activar Google Tag Manager:

1. Crea un contenedor web en Google Tag Manager.
2. Copia su ID, por ejemplo `GTM-XXXXXXX`.
3. Configúralo en `.env` como `PUBLIC_GTM_ID=GTM-XXXXXXX`.
4. Define en GTM las etiquetas de Google Analytics, conversiones y eventos que
   quieras medir.

No pongas claves privadas en variables `PUBLIC_`; estas variables pueden llegar
al navegador.

## Ejecución local

```powershell
npm run dev
```

Abrir `http://localhost:4321`.

## Rutas

```text
/
/anillos-de-compromiso
/argollas-de-matrimonio
/aros
/aros-recien-nacido
/colgantes
/collares-con-perlas
/colleras
/reparaciones
/tasacion
/garantia
/anillos
/anillos-para-el
/pulseras
/productos/[slug]
/nosotros
/contacto
/admin
/politica-de-privacidad
```

`/admin` es una pantalla de prototipo. Antes de producción debe incorporar
autenticación y autorización por roles.

## Modificar el catálogo

Los productos están en:

```text
src/data/products.ts
```

El tipo está en:

```text
src/types/product.ts
```

Para agregar un producto:

1. Crear `id` y `slug` únicos.
2. Elegir una categoría válida.
3. Definir nombre, descripción, material, precio, moneda y disponibilidad.
4. Agregar al menos una imagen con `src` y `alt` descriptivo.
5. Guardar la imagen en `public/images/products/`.
6. Verificar con `npm run build`.

Los placeholders SVG deben reemplazarse por fotografías autorizadas,
preferentemente optimizadas en WebP o AVIF.

## WhatsApp

La generación de enlaces está en:

```text
src/config/contact.ts
```

El contacto se realiza mediante un botón flotante global, visible en todas las
rutas mientras el visitante navega o hace scroll. El mensaje general se abre
en WhatsApp con el número configurado.

## Información de contacto

- Correo: `emporiojoyas@emporiojoyas.cl`
- Teléfonos: `+56 9984 09273` y `222691585`
- Dirección: Pedro de Valdivia 3474, local 63 B, Caracol Ñuñoa Centro, último
  piso, ascensor.
- Atención: solo previa cita telefónica.

## Pruebas y build

```powershell
npm test
npm run build
npm run preview
npm audit
```

## Estructura

```text
src/
├── components/       # Componentes visuales
├── config/            # Configuración de contacto
├── data/              # Catálogo local
├── layouts/           # Layout global
├── pages/             # Rutas
├── styles/            # Estilos globales
└── types/             # Tipos TypeScript
public/images/         # Imágenes del catálogo
```

## Estado

El catálogo, rutas principales, WhatsApp y pruebas están implementados. Antes
de publicar deben completarse la autenticación de `/admin`, la revisión legal
de privacidad y el reemplazo de imágenes de prueba por material autorizado.
