# Fútbol amateur con IA · de una cámara fija al mapa de calor

Por [@jota_dcc en X](https://x.com/jota_dcc) · [Código y guía de uso](#empezá-con-este-mensaje)

Usamos **[Sujar-Henry/pitch-replay](https://github.com/Sujar-Henry/pitch-replay)** para convertir una toma panorámica en una repetición 2D. Esta guía reúne las decisiones de una prueba real en una **MacBook Pro M2** y las traduce a instrucciones para tu agente de IA.

[![Ver 30 segundos del partido con seguimiento de Julio, cancha 2D, mapa de calor y métricas](media/portada.jpg)](media/Julio_X_2934_2D_v2.mp4)

**[Ver o descargar el clip original · MP4 · 30 s · 1080p · 19,7 MB](media/Julio_X_2934_2D_v2.mp4)** · [Qué se probó y cuánto confiar](docs/poc.md)

## Empezá con este mensaje

Copiá el bloque, cambiá la ruta y pegalo en una IA con acceso a tu equipo. Si tu agente no abre enlaces, descargá el repositorio y abrí la carpeta como proyecto.

```text
Quiero analizar un partido propio con https://github.com/jotadcc/poc-futbol-ia
Mi video está en <ruta local al archivo>. Leé primero AGENTS.md.
Usá https://github.com/Sujar-Henry/pitch-replay en el commit indicado.
Empezá por el diagnóstico y dos minutos con la pelota en juego.
Mostrame la calibración, IDs, pelota, cifras de cobertura, clip y costo estimado.
Frená ahí para mi revisión. Conservá todo local. No publiques ni subas mi video.
```

Para personalizar objetivos, hardware y entregables usá el [prompt completo](PROMPT.md). **Con el mensaje corto alcanza.** Un chat sin terminal puede guiarte y preparar código. Para procesar el video necesitás un entorno que pueda leerlo y ejecutar Python y FFmpeg.

## Qué vas a obtener

| Paso | Resultado revisable | Guía |
| --- | --- | --- |
| 0 · Prueba | Diagnóstico, demo offline, calibración y muestra de dos minutos | [Arranque](docs/00-prueba.md) |
| 1 · Seguimiento | Bloques reanudables, pelota y jugadores con ID persistente | [Tracking](docs/01-tracking.md) |
| 2 · Revisión | Fichas para asignar nombres y secuencias de gol para confirmar o descartar | [Revisión](docs/02-revision.md) |
| 3 · Estadísticas | Tablas, mapas, red de pases y dashboard local para celular | [Datos y dashboard](docs/03-dashboard.md) |
| 4 · Video | Repetición 2D, clip para redes y marcador | [Video](docs/04-video.md) |

Incluye herramientas de diagnóstico y revisión local, un parche opcional y contratos de datos. El agente implementa las adaptaciones de tracking, cálculo y visualización para tu cancha. Para evitar gastar tokens en cada sesión, conserva un estado breve y lee una guía por vez. No se incluye el partido completo, una base de jugadores ni un modelo entrenado con sus caras.

## Antes de grabar

- Fijá la cámara alta, con los dos arcos, el centro y las líneas visibles. Evitá moverla, hacer zoom o cambiar de lente. Probá a contraluz y en las esquinas.
- Exportá un MP4 panorámico ya encuadrado. En la prueba usamos Insta360, 4K y 29,97 fps. Mantené el original. Si podés, medí la cancha y elegí pecheras contrastantes.
- Acordá la filmación y el uso de imágenes. El análisis puede hacerse con seudónimos. Revisá [privacidad, publicación y licencias](SEGURIDAD.md).

## Créditos y uso

Base técnica de **Sujar Henry**, [pitch-replay en la revisión utilizada](https://github.com/Sujar-Henry/pitch-replay/tree/20b7ec3e065b985c10953300f9d732962dbe26c4) · [Licencia MIT original](docs/LICENSE-pitch-replay.txt).

Scripts, guías y prompts propios © 2026 jotadcc bajo [MIT](LICENSE). **El clip y la portada en `media/` quedan excluidos de MIT**. Se muestran como ejemplo. No se concede permiso para reutilizar ese material audiovisual por esta licencia.
