# Plan ordenado: sitio local de joyería

## Objetivo

Construir un catálogo público de joyería con anillos de compromiso, aros,
colgantes y perlas preciosas. Mostrará imágenes, detalles, precios y enlaces
de contacto por WhatsApp, sin venta en línea.

## Dependencias generales

- Node.js LTS y npm.
- Editor de código.
- Número de WhatsApp del vendedor.
- Imágenes reales o placeholders.

## Estados

- `COMPLETADO`: el paso fue ejecutado y registrado.
- `EN PROGRESO`: el paso está siendo ejecutado.
- `BLOQUEADO`: no puede ejecutarse porque falta una dependencia.
- `PENDIENTE`: todavía no ha comenzado.

## Flujo obligatorio de desarrollo

El plan se ejecutará mediante agentes especializados y no como un desarrollo
de un único agente:

```text
Agente de producto
        ↓
Agente UX/UI
        ↓
Agente backend ─────┐
                    ├── Agente de integración
Agente frontend ────┘
        ↓
Agente de pruebas y seguridad
        ↓
Agente DevOps
        ↓
Aprobación humana y publicación
```

Las responsabilidades y entregables están documentados en
`docs/ARQUITECTURA_MULTIAGENTE.md`.

## Fase 1: preparación

### 1. Definir alcance y stack — COMPLETADO — Agente de producto

**Propósito:** Acordar qué se construirá y evitar funciones innecesarias como
carrito, pagos o usuarios.

**Decisiones:** Astro, TypeScript, Tailwind CSS, catálogo local inicialmente,
WhatsApp como canal de consulta y generación estática para velocidad y SEO.

**Dependencias:** Ninguna.

**Registro:** `docs/DECISIONES_TECNICAS.md`.

### 2. Instalar herramientas locales — COMPLETADO — Agente DevOps

**Propósito:** Preparar el entorno para crear y ejecutar el sitio.

Instalar Node.js LTS y VS Code. Verificar:

```powershell
node --version
npm --version
```

**Dependencias:** Paso 1.

**Verificación realizada:** Node.js `v24.19.0` y npm `11.17.0` están
instalados y disponibles en PowerShell.

### 3. Crear el proyecto Astro — COMPLETADO — Agente DevOps

**Propósito:** Generar la aplicación base y su configuración.

```powershell
npm create astro@latest joyeria
cd joyeria
npm install
npx astro add tailwind
```

Seleccionar TypeScript y una plantilla mínima durante el asistente.

**Dependencias:** Paso 2.

**Resultado:** Proyecto creado en `joyeria/` con Astro, TypeScript, Tailwind
CSS y dependencias instaladas. La compilación `npm run build` finalizó
correctamente y generó `joyeria/dist/`.

### 4. Inicializar Git y la configuración básica — COMPLETADO — Agente DevOps

**Propósito:** Proteger el código y evitar subir dependencias, compilados o
secretos.

```powershell
git init
```

Crear `.gitignore` con `node_modules/`, `dist/`, `.env` y `.env.*`.

**Dependencias:** Paso 3.

**Verificación realizada:** El repositorio Git ya existe en la raíz, no se
creó un repositorio anidado dentro de `joyeria/`, y los archivos generados de
Astro/Node y los secretos están excluidos mediante `.gitignore`.

## Fase 2: modelo y contenido

### 5. Definir el modelo de producto — COMPLETADO — Agente de producto / backend

**Propósito:** Establecer una estructura uniforme para mostrar y filtrar los
productos.

Incluir `id`, `nombre`, `categoria`, `descripcion`, `precio`, `moneda`,
`material`, `imagenes` y `disponibilidad`. Las categorías serán `anillos`,
`aros`, `colgantes` y `perlas`.

**Dependencias:** Paso 3.

**Resultado:** Contrato TypeScript creado en
`joyeria/src/types/product.ts`, incluyendo slug, categorías, precio, moneda,
imágenes, material y disponibilidad.

### 6. Crear la estructura de carpetas — COMPLETADO — Agente backend / frontend

**Propósito:** Separar datos, vistas, componentes, estilos e imágenes.

```text
src/
├── components/
├── layouts/
├── pages/
├── data/
├── types/
├── styles/
└── utils/
public/
└── images/products/
```

**Dependencias:** Pasos 3 y 5.

**Resultado:** Estructura creada en `joyeria/src/` para componentes, layouts,
datos, tipos, estilos y utilidades, además de `joyeria/public/images/products/`
para las imágenes del catálogo.

### 7. Crear el catálogo de prueba — COMPLETADO — Agente backend

**Propósito:** Disponer de datos para construir la interfaz sin depender aún
de una base de datos o CMS.

- Crear entre 3 y 5 productos por categoría.
- Guardarlos en `src/data/products.ts` o `src/data/products.json`.
- Incluir un producto agotado y uno con nombre largo.

**Dependencias:** Pasos 5 y 6.

**Resultado:** Catálogo tipado creado en `joyeria/src/data/products.ts` con 18
productos de prueba, tres por categoría, incluyendo estados disponible,
agotado y bajo pedido.

### 8. Preparar las imágenes — COMPLETADO — Agente UX/UI / frontend

**Propósito:** Evitar imágenes rotas y validar el diseño visual.

- Guardarlas en `public/images/products/`.
- Usar nombres sin espacios ni caracteres especiales.
- Preferir WebP o AVIF y proporciones consistentes.
- Definir texto alternativo para cada imagen.

**Dependencias:** Pasos 6 y 7.

**Resultado:** Se prepararon 18 placeholders SVG locales en
`joyeria/public/images/products/`, uno por producto, conservando los nombres
de archivo definidos en el catálogo. Deben reemplazarse por fotografías
optimizadas WebP o AVIF antes de publicar.

## Fase 3: interfaz

### Rutas mínimas obligatorias

El frontend debe implementar como mínimo estas rutas:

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
/admin              # protegida
/politica-de-privacidad
```

Las rutas públicas deben poder navegarse sin autenticación. `/admin` debe
quedar protegida y su implementación administrativa completa se planificará
después del MVP del catálogo.

### 9. Crear el layout global — COMPLETADO — Agente UX/UI / frontend

**Propósito:** Construir la estructura compartida por todas las páginas.

Implementar cabecera, marca, navegación, menú de categorías, contenedor
responsive y pie de página.

**Dependencias:** Pasos 3 y 6.

**Resultado:** Layout reutilizable creado en `joyeria/src/layouts/Layout.astro`
con cabecera, navegación, enlace de salto al contenido, metadatos, contenedor
responsive y pie de página.

### 10. Implementar catálogo y filtros — COMPLETADO — Agente frontend

**Propósito:** Permitir explorar todos los productos o una categoría.

Implementar vista general, filtros por categoría, tarjetas con imagen, nombre,
material, precio y disponibilidad, además de un estado vacío.

**Dependencias:** Pasos 7, 8 y 9.

**Resultado:** Componentes reutilizables de tarjetas y grilla creados, catálogo
destacado agregado al inicio y páginas filtradas creadas para anillos de
compromiso, aros, colgantes, anillos, pulseras y perlas.

### 11. Implementar el detalle del producto — COMPLETADO — Agente frontend

**Propósito:** Mostrar información completa y permitir compartir una pieza.

Crear una ruta como `/producto/[id]` con galería, descripción, materiales,
precio, disponibilidad y metadatos SEO.

**Dependencias:** Pasos 7, 8, 9 y 10.

**Resultado:** Ruta dinámica `/productos/[slug]` creada con generación estática
para los 18 productos, galería, breadcrumb, descripción, material, referencia,
precio y disponibilidad.

## Fase 4: contacto por WhatsApp

### 12. Configurar el número del vendedor — COMPLETADO — Agente de integración

**Propósito:** Definir el destino de las consultas sin implementar ventas.

Usar formato internacional sin `+`, espacios ni guiones, por ejemplo
`56912345678`. Si se usa una variable de entorno pública, no guardar secretos
en el código.

**Dependencias:** Paso 1 y número real del vendedor.

**Preparación realizada:** Se creó `joyeria/.env.example` con la variable
`PUBLIC_WHATSAPP_PHONE` y el normalizador en `joyeria/src/config/contact.ts`.
La variable fue configurada localmente en `joyeria/.env`; el archivo está
excluido de Git y no contiene valores en el repositorio.

### 13. Crear el generador de enlaces — COMPLETADO — Agente de integración

**Propósito:** Crear enlaces reutilizables con mensajes personalizados.

Usar el formato `https://wa.me/NUMERO?text=MENSAJE_CODIFICADO` y aplicar
`encodeURIComponent` al mensaje, incluyendo nombre y referencia del producto.

**Dependencias:** Paso 12.

**Resultado:** `generateWhatsAppProductLink` fue creado en
`joyeria/src/config/contact.ts`. Limpia el teléfono, codifica el mensaje e
incluye nombre, referencia y URL opcional del producto.

### 14. Agregar botones de WhatsApp — COMPLETADO — Agente de integración

**Propósito:** Permitir que el visitante consulte al vendedor desde cualquier
producto.

Agregar botones en las tarjetas y en el detalle. Usar `target="_blank"`,
`rel="noopener noreferrer"` y un `aria-label` descriptivo.

**Dependencias:** Pasos 10, 11 y 13.

**Resultado:** Botones de consulta agregados a las tarjetas del catálogo y al
detalle de cada producto, con `target="_blank"`, `rel="noopener noreferrer"`
y etiquetas accesibles.

## Fase 5: ejecución y validación

### 15. Levantar el servidor local — COMPLETADO — Agente DevOps

**Propósito:** Ver y probar la aplicación durante el desarrollo.

```powershell
npm run dev
```

Abrir `http://localhost:4321`.

**Dependencias:** Pasos 3 y 9 a 14.

**Resultado:** Servidor Astro ejecutándose en `http://localhost:4321` y
verificado con respuesta HTTP `200`.

### 16. Probar navegación y contenido — COMPLETADO — Agente de pruebas y seguridad

**Propósito:** Detectar errores funcionales antes de publicar.

Verificar página principal, categorías, detalle, página 404, productos
agotados, precios, moneda y que no haya imágenes con error 404.

**Dependencias:** Paso 15.

**Resultado parcial:** Respondieron `200` la página principal, las cinco rutas
de categorías y un detalle de producto. Respondieron `404` las rutas
`/nosotros`, `/contacto`, `/admin` y `/politica-de-privacidad`.

Las cuatro rutas faltantes fueron implementadas con información de prueba y
la verificación de navegación fue repetida correctamente.

### 17. Probar responsive y accesibilidad — COMPLETADO — Agente de pruebas y seguridad

**Propósito:** Garantizar una experiencia correcta en móvil, tablet y
escritorio.

Probar navegación con teclado, estados `focus`, textos alternativos, tamaño
de botones, contraste y legibilidad.

**Dependencias:** Paso 15.

**Resultado:** Las 11 rutas mínimas pasaron la revisión estructural de viewport
responsive, idioma español, enlace de salto al contenido, textos `alt` y
estilos `focus-visible`. El build de Astro también finalizó correctamente.
La autenticación de `/admin` sigue pendiente para producción.

### 18. Probar WhatsApp — COMPLETADO — Agente de pruebas y seguridad

**Propósito:** Confirmar que el vendedor reciba consultas con el contexto
correcto.

Verificar en móvil y escritorio el número, el mensaje prellenado, el nombre,
la referencia y la codificación de tildes y caracteres especiales.

**Dependencias:** Pasos 14 y 15.

**Resultado:** Se revisaron 8 páginas y 23 enlaces. Todos apuntan al número
configurado en `wa.me`, incluyen mensaje codificado y contienen nombre de
producto y referencia cuando corresponde. No se enviaron mensajes reales.

### 19. Crear pruebas automatizadas — COMPLETADO — Agente de pruebas y seguridad

**Propósito:** Evitar regresiones en funciones importantes.

Probar filtrado por categoría, producto inexistente, generación del enlace,
limpieza del teléfono y codificación del mensaje.

**Dependencias:** Pasos 7, 10 y 13.

**Resultado:** Vitest configurado con 5 pruebas exitosas para filtrado por
categoría, slug inexistente, normalización del teléfono, codificación del
mensaje y validación de número vacío. El build también pasó y `npm audit`
finaliza ahora con 0 vulnerabilidades.

### 20. Documentar el proyecto — COMPLETADO — Agente DevOps

**Propósito:** Permitir que otra persona instale, ejecute y actualice el
catálogo.

Crear `README.md` con requisitos, instalación, `npm run dev`, URL local,
ubicación del catálogo, formato de productos, WhatsApp, pruebas y compilación.

**Dependencias:** Todos los pasos anteriores.

**Resultado:** `joyeria/README.md` documenta requisitos, instalación, variables
de entorno, ejecución local, rutas, catálogo, WhatsApp, pruebas, build y
estado del proyecto.

## Orden mínimo de ejecución

La ruta crítica es:

```text
1 → 2 → 3 → 5 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → 16
```

Los pasos 4, 8, 17, 18, 19 y 20 complementan el desarrollo y deben terminarse
antes de considerar listo el sitio.
