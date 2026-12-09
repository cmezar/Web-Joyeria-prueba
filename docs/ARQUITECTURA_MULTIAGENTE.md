# Arquitectura multiagente del proyecto

El desarrollo debe ejecutarse mediante agentes especializados. Ningún agente
debe saltarse la aprobación o el entregable de la etapa anterior.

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

## Agentes y responsabilidades

### 1. Agente de producto

Define el alcance funcional, categorías, modelo de producto, reglas del
catálogo, criterios de aceptación y prioridades del MVP.

**Entrega:** requisitos funcionales, modelo de datos, backlog y criterios de
aceptación.

### 2. Agente UX/UI

Transforma los requisitos en arquitectura de información, navegación, diseño
responsive, componentes visuales, accesibilidad y flujo de consulta por
WhatsApp.

**Entrega:** mapa de páginas, wireframes o especificación visual, sistema de
diseño y criterios de accesibilidad.

### 3. Agente backend

Define e implementa la fuente de datos, contratos, validaciones, estructura
del catálogo y lógica necesaria para servir productos. En el MVP puede usar
datos locales, pero debe dejar una interfaz preparada para una futura API o
CMS.

**Entrega:** modelo y fuente de datos, contratos, validaciones y pruebas de
la lógica de datos.

### 4. Agente frontend

Implementa layouts, páginas, componentes, catálogo, filtros, detalle de
producto, responsive y accesibilidad según la especificación UX/UI.

**Entrega:** interfaz navegable conectada a datos y lista para integración.

### 5. Agente de integración

Conecta frontend y backend, integra el generador de enlaces WhatsApp, revisa
contratos, manejo de errores, configuración de entorno y compatibilidad entre
las partes.

**Entrega:** aplicación integrada y flujo completo de consulta por WhatsApp.

### 6. Agente de pruebas y seguridad

Ejecuta pruebas funcionales, unitarias, responsive, accesibilidad, enlaces,
validación de datos, manejo de errores y revisión de secretos y dependencias.

**Entrega:** informe de pruebas, incidencias y autorización técnica para
despliegue o lista de correcciones obligatorias.

### 7. Agente DevOps

Prepara build, variables de entorno, configuración de hosting, dominio,
HTTPS, observabilidad, caché, rollback y documentación de despliegue.

**Entrega:** procedimiento reproducible de despliegue y entorno listo para
publicación, sin publicar todavía.

### 8. Aprobación humana y publicación

La persona responsable revisa el resultado visual, contenido, precios,
número de WhatsApp, legalidad de las imágenes y alcance. Solo después de su
aprobación se publica el sitio.

## Reglas de coordinación

- Cada agente debe leer los entregables de los agentes anteriores.
- Cada etapa debe dejar documentación y criterios verificables.
- Un agente no debe modificar decisiones de otra etapa sin registrar el
  cambio y justificarlo.
- Las claves y secretos solo se manejan mediante variables de entorno.
- La publicación requiere aprobación humana explícita.
