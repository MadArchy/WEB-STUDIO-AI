# Agente de diseño

Agente local e independiente que aprende de los prompts de `web-studio-ai`, consulta la vitrina, propone páginas nuevas a partir de una idea y crece con tendencias aprobadas.

## Iniciar

Para abrir la vitrina y el agente juntos, haz doble clic en `iniciar-todo.bat`.

La vitrina queda en http://127.0.0.1:8095/index.html y el agente en http://127.0.0.1:8096/.

Para iniciar solo el agente, haz doble clic en `iniciar.bat`, o ejecuta:

```powershell
python agente\servidor.py
```

Después abre http://127.0.0.1:8096/

La vitrina original sigue disponible en http://127.0.0.1:8095/ cuando su servidor está activo. El agente también muestra la vitrina desde http://127.0.0.1:8096/vitrina/index.html.

## Carpetas

- `instrucciones.md`: reglas del agente.
- `conocimiento/tecnicas`: fichas de técnicas aprendidas.
- `conocimiento/metodologias`: metodologías activas y propuestas nuevas.
- `conocimiento/tendencias`: tendencias pendientes, aprobadas y rechazadas, y fuentes registradas.
- `conocimiento/opiniones`: opiniones sobre propuestas.
- `propuestas`: propuestas y prompts de producción.
- `paginas`: páginas construidas después de aprobar una propuesta.
- `interfaz`: pantalla local del agente.

## Uso desde la conversación

- Escribe una idea para recibir cinco opciones de la vitrina y una propuesta nueva.
- Escribe `aprueba la propuesta` para construir la última propuesta pendiente.
- Escribe `vitrina para ...` para consultar solo la vitrina.
- Escribe `técnicas`, `metodologías`, `tendencias` o `estado`.
- Escribe `tendencia: Nombre | descripción | https://fuente` para registrar una tendencia.
- Escribe `fuente: https://...` y luego `revisar fuentes`.
- Abre **Crear con logo, colores de marca o composición cinematográfica** para subir un logo, elegir los colores de la marca o pedir la secuencia tipográfica de Michael.
- En **Páginas creadas**, cada página muestra su revisión de escritorio y móvil y permite publicarla en la vitrina después de confirmar.

El agente está dentro del repositorio, en `web-studio-ai/agente-diseno`. La carpeta `agente-diseno` que está junto al repositorio apunta a esta misma copia.
