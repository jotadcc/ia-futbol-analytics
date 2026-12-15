# 0 · Antes de procesar una hora

Desde la raíz, con Python 3.12, Git, uv y FFmpeg con ffprobe. Comandos para bash o zsh. En Windows adaptá rutas y variables. Para una segunda ejecución, usá la misma carpeta solo si es el mismo video. El script de diagnóstico usa la biblioteca estándar y ffprobe.

```sh
VIDEO="/ruta/absoluta/al/partido.mp4"
python3 scripts/inicio.py "$VIDEO"
```

Leé `trabajo/video.json`. Si falta una herramienta, explicá la instalación adecuada al sistema. La huella parcial ayuda a evitar mezclar proyectos al retomar. Usá una carpeta por partido y verificá también versión del modelo, configuración y calibración. El diagnóstico no analiza jugadas.

## Instalación aislada

Ejecutá el clonado una vez. Si ya existe la carpeta, comprobá origen, cambios locales y SHA antes de reutilizarla. La instalación inicial necesita red. No hace falta subir el video. Revisá las dependencias antes de ejecutarlas.

```sh
git clone https://github.com/Sujar-Henry/pitch-replay.git pitch-replay
cd pitch-replay
git switch --detach 20b7ec3e065b985c10953300f9d732962dbe26c4
git rev-parse HEAD
uv sync --locked --python 3.12 --extra extract
```

Leé el README, `docs/extract.md` y `src/pitch_replay/extract/{pipeline,auto_pitch}.py` de ese commit. Resumí los puntos de extensión. Desde `pitch-replay/`:

```sh
uv run --no-sync pitch-replay demo --offline --no-view -o ../trabajo/demo
uv run --no-sync pitch-replay stats ../trabajo/demo > ../trabajo/demo_stats.json
uv run --no-sync pitch-replay extract --help
```

El demo es sintético y verifica la instalación. No valida detecciones. Para procesar imágenes reales se necesitan dependencias y pesos. La biblioteca ofrece RF-DETR, ByteTrack, agrupación de colores, selección de pelota, proyección, estadísticas y render. Identidad global, goles, nombres y dashboard requieren trabajo adicional.

## Prueba sobre video real

1. Mirá localmente pocos frames del inicio, medio y final. Buscá cambios de cámara, lentes, huecos, dimensiones, equipos y dirección. Elegí 120 segundos continuos con juego y cruces. Si pidieron el inicio y allí se reparten pecheras, agregá una segunda prueba en juego. Para video corto usá el tramo disponible. Conservá PTS y fps reales.
2. Si las rectas se curvan, ajustá distorsión radial con líneas distribuidas y validá con otras líneas. Calibrá y detectá en el mismo espacio de píxeles. Si usás un derivado corregido, actualizá VIDEO y documentá su transformación al original.
3. La vía automática requiere pesos de cancha compatibles provistos por el usuario. Probá `--pitch-weights` si están disponibles. Si faltan, informalo. Para cámara fija, elegí un frame limpio y al menos cuatro referencias bien distribuidas sin tres colineales. Preferí seis o más y reservá puntos de control. No obligues a una cancha chica a tener áreas reglamentarias. Reutilizá la transformación solo si coincide al inicio, medio y final. Si se mueve, segmentá o usá varios anclajes. Revisá error en píxeles y desfase cerca de los arcos.
4. Ejemplo de referencia con la CLI, para una toma estable y ya corregida. Ajustá INI, FIN y DEVICE. La calibración interactiva necesita pantalla y clics. La extracción nativa puede recorrer todos los frames. Para muestreo y mosaicos implementá el adaptador de [tracking](01-tracking.md) antes de escalar.

```sh
INI=1200
FIN=1320
DEVICE=mps
uv run --no-sync pitch-replay calibrate "$VIDEO" --start "$INI" --end "$FIN" --every 120 -o ../trabajo/calibracion.json
uv run --no-sync pitch-replay extract "$VIDEO" --start "$INI" --end "$FIN" --device "$DEVICE" --detector rfdetr --model-size nano --calibration ../trabajo/calibracion.json -o ../trabajo/muestra
uv run --no-sync pitch-replay stats ../trabajo/muestra > ../trabajo/stats.json
uv run --no-sync pitch-replay render ../trabajo/muestra -o ../trabajo/prueba.mp4 --trails --no-hud
```

Si la terminal es remota y no hay pantalla, generá una imagen con referencias numeradas, pedí correspondencias faltantes y construí el archivo según el código fijado. Verificá dimensiones, fps, tiempo y sentido de ataque. Documentá las diferencias entre el adaptador y la CLI.

## Entrega y pausa

Mostrá un frame con líneas reproyectadas e IDs, 10–15 s de original y 2D, stats, fragmentos por persona, falsos positivos, cobertura observada de pelota, cruces revisados, tiempo y disco reales. Medí muestras procesadas por segundo y segundos de video por segundo de pared. ETA ≈ segundos a analizar con solapes / velocidad medida, más revisión y exportación por separado. No extrapoles desde el demo. Pedí aprobación antes de escalar.
