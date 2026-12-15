# 4 · Del tracking a un clip

Todos los paneles consultan el mismo reloj. Para el cuadro i de un clip a 30 fps usá `t_video = inicio + i/30` y buscá por PTS. No trates 29,97 como 30 durante una hora. Si hay cortes o cadencia variable guardá el mapeo al original. Alineá audio y video con el mismo origen.

## Repetición y mapas

Desde el clon instalado, con un clip válido en `trabajo/muestra`:

```sh
uv run --no-sync pitch-replay render ../trabajo/muestra -o ../trabajo/replay.mp4 --trails --no-hud
uv run --no-sync pitch-replay render ../trabajo/muestra -o ../trabajo/calor.mp4 --heatmap home --no-hud --no-labels
ffmpeg -v error -sseof -1 -i ../trabajo/calor.mp4 -update 1 ../trabajo/calor.png
```

Repetí para away y para subconjuntos por tiempo. Verificá qué intervalo acumula el render. Para mapas en segundos por celda, calculá también las grillas propias a partir de posiciones válidas. Si la plantilla reglamentaria deforma tu cancha, adaptá el dibujo y validá con los mismos puntos de control del video.

## Guion visual sin relato

- Seleccioná tres ventanas de 30 s con buena cobertura y una interacción clara. Mostrá timestamps y un motivo por opción. Preferí una jugada legible a una donde la pelota desaparece. Reprocesá a frecuencia original el tramo elegido y corregí con fotogramas clave documentados cuando haga falta.
- Presentá un frame para aprobación. Salida social MP4 H.264 1920×1080, yuv420p, 30 fps, 900 cuadros, faststart, menos de 512 MB. Verificá audio autorizado, tamaño, sincronía y legibilidad en celular.
- Arriba, título editable, cuenta autorizada y marcador de la jugada. Original limpio en dos tercios del ancho. Recorte suave con margen para el receptor y apertura al soltar el pase. A la derecha cancha 2D con colores, anillo del destacado y pelota amarilla con estela breve, debajo su mapa. Usá puntos interpolados solo entre observaciones cercanas. No suavices a través de cortes.
- Abajo, línea temporal con eventos y velocidad, 4–6 tarjetas personales y totales por equipo. Rotulá qué corresponde al clip y qué corresponde al partido. Si no hay escala, omití km/h y metros.
- Alternativa para goles: original panorámico arriba y, abajo, reloj, marcador, 2D y leyenda. Tomá 20–30 s previos y unos segundos posteriores. Un resumen de 3–5 min puede cerrar con mapas por equipo.

## Marcador para el partido completo

Generá un ASS desde los goles confirmados. Mostrá el tiempo del video. Construí una línea autocontenida por segundo y cortala en el instante exacto de cada gol y al terminar su aviso. Evitá capas simultáneas largas. Revisá inicio, búsqueda hacia adelante, antes y después de cada cambio, y final. Corregí el momento de cada gol sobre el arco. Nunca desplaces todos los goles por un único ejemplo.

Para reproducción local probá el ASS externo con el MP4 en VLC. El MKV permite incluir la pista sin recomprimir, a costa de otra copia de tamaño similar. Para conservar el aspecto del marcador al compartir, integralo en la imagen de una copia. Probá diez minutos antes de exportar todo. Ejemplo con FFmpeg compilado con libass, desde una carpeta de prueba con inicio en el segundo cero:

```sh
time ffmpeg -n -i original.mp4 -i marcador.ass -map 0:v:0 -map '0:a?' -map 1:s:0 -c copy -disposition:s:0 default local.mkv
time ffmpeg -n -i original.mp4 -t 600 -vf "ass=marcador.ass" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -movflags +faststart prueba.mp4
```

En Apple Silicon probá `-c:v h264_videotoolbox -b:v 42M` en lugar de libx264 y CRF para 4K. Verificá rango de color, soporte del encoder y espacio libre. El ejemplo con ASS integrado recodifica video. Para empezar en otro minuto hay que desplazar los tiempos del ASS o restaurar PTS originales antes del filtro. No publiques automáticamente.
