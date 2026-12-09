# Instrucciones para agentes

## Regla de sincronización con GitHub — INAMOVIBLE

- Todos los cambios deben permanecer inicialmente en la rama local activa.
- No ejecutar `git push`, publicar ramas, crear pull requests ni sincronizar
  cambios con GitHub automáticamente.
- Solo subir cambios al repositorio remoto cuando el usuario lo indique de
  forma explícita.
- Se pueden crear commits locales si ayudan a organizar el trabajo, pero se
  debe informar al usuario y no subirlos al remoto sin autorización explícita.
- Antes de cualquier subida autorizada, verificar el estado de la rama y
  mostrar qué commit o cambios serán enviados.

## Estructura obligatoria

Cada agente debe vivir en su propio directorio dentro de `src/`:

```text
src/
└── {{nombre_agente}}/
    ├── graph.py
    ├── prompts.py
    └── tools.py
```

- `graph.py`: define y compila el grafo de LangGraph.
- `prompts.py`: contiene los prompts y mensajes de sistema.
- `tools.py`: contiene las herramientas que puede utilizar el agente.

El punto de entrada para todos los agentes es `main.py` en la raíz. Deben
ejecutarse con:

```bash
python main.py {{nombre_agente}}
```

No se deben crear puntos de entrada alternativos por agente salvo que se
solicite explícitamente.

## Modelo y secretos

- Los agentes usarán una API de Google, preferentemente Gemini mediante la
  integración de LangChain correspondiente.
- La clave debe cargarse desde un archivo `.env` mediante una variable de
  entorno, por ejemplo `GOOGLE_API_KEY` o `GEMINI_API_KEY`, según la
  integración utilizada.
- Nunca incluir claves, tokens ni secretos en el código fuente, prompts,
  archivos de configuración versionados, logs o mensajes de error.
- El archivo `.env` debe estar incluido en `.gitignore`; se puede añadir un
  `.env.example` con nombres de variables vacíos.

## Observabilidad del recorrido

`main.py` debe aceptar el flag opcional `--saltos`:

```bash
python main.py {{nombre_agente}} --saltos
```

Cuando se usa, debe mostrar el recorrido realizado por LangGraph durante la
ejecución del agente, incluyendo:

- los nodos visitados, en orden;
- las herramientas invocadas, en orden;
- las transiciones o saltos relevantes entre nodos.

La instrumentación debe usar las APIs de streaming, callbacks o eventos de
LangGraph sin duplicar la ejecución del grafo. La salida de diagnóstico debe
ser legible y no debe revelar secretos ni valores sensibles.

## Diagrama Mermaid

`main.py` debe aceptar el flag opcional `--diagrama`:

```bash
python main.py {{nombre_agente}} --diagrama
```

Este flag debe imprimir exclusivamente el diagrama Mermaid generado por:

```python
graph.get_graph().draw_mermaid()
```

Al usar `--diagrama`, el grafo debe construirse o compilarse, pero no debe
ejecutarse ni llamar al modelo de Gemini, a herramientas externas o a APIs
remotas.

Si se combinan `--diagrama` y `--saltos`, debe prevalecer `--diagrama`: se
imprime el diagrama y no se ejecuta el agente.

## Convenciones de implementación

## Desarrollo multiagente

El proyecto debe desarrollarse mediante este flujo obligatorio:

```text
Agente de producto → Agente UX/UI → Agente backend + Agente frontend
→ Agente de integración → Agente de pruebas y seguridad → Agente DevOps
→ aprobación humana y publicación
```

Cada agente especializado debe dejar su entregable documentado antes de que
el siguiente comience. El agente de integración solo puede conectar contratos
aprobados por producto, backend y frontend. El agente DevOps prepara el
despliegue, pero nunca publica sin aprobación humana explícita.

Las responsabilidades completas están en `docs/ARQUITECTURA_MULTIAGENTE.md`.

- Mantener la lógica específica de cada agente dentro de
  `src/{{nombre_agente}}/`.
- Mantener `main.py` genérico para poder cargar cualquier agente por nombre.
- Validar nombres de agente y producir errores claros si el módulo o el
  grafo no existe.
- Cargar las variables de entorno antes de inicializar el modelo.
- No ejecutar efectos secundarios al importar `graph.py`, `prompts.py` o
  `tools.py`; la ejecución debe comenzar desde `main.py`.
- Actualizar `requirements.txt` cuando un agente necesite dependencias nuevas.
