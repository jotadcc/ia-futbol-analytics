# Bitácora de la prueba de concepto

## Con qué se trabajó

| Componente | En esta prueba |
| --- | --- |
| Equipo | MacBook Pro M2, Apple Silicon, macOS, sin CUDA |
| Captura | Insta360 fija, cancha techada, plano panorámico ya exportado |
| Archivo de entrada | MP4, HEVC Main, 3840×2160, 30000/1001 fps, unos 50 Mb/s, audio AAC estéreo 48 kHz |
| Duración y tamaño | 1 h 07 min 57,63 s, unos 25,6 GB |
| Entorno | Python 3.12, uv, PyTorch con MPS, RF-DETR Nano COCO, OpenCV, NumPy, SciPy, pandas y FFmpeg |
| Base | [pitch-replay de Sujar Henry](https://github.com/Sujar-Henry/pitch-replay/tree/20b7ec3e065b985c10953300f9d732962dbe26c4), demo offline, extracción inicial, contrato, stats y render |
| Adaptaciones con Astra | Mosaicos, seguimiento específico, calibración, candidatos de pelota, revisión de identidades y goles, métricas propias, dashboard y clips |
| Revisión humana | Identidad, nombres, cambios de pechera, goles, autorías y corrección de secuencias |

En la instalación inicial se registraron torch 2.15.0, rfdetr 1.7.1 y supervision 0.28.0. Usá el lock del commit y registrá las versiones efectivas en tu máquina. El modelo de lenguaje ayudó a programar y revisar. El detector y el procesamiento numérico corrieron localmente. No se midió una división porcentual del trabajo entre herramientas.

## Qué cambió después de probarlo

- **El inicio engañaba.** Se repartían pecheras. En 120 s solo 20 de 90 fragmentos tenían alguna observación aceptada. No eran 90 personas. La detección inicial tardó unos 904 s con ese diseño. Elegimos una segunda muestra en juego. El tiempo de esa primera versión no predice el del proceso final.
- **Conservar detalle importó.** La primera prueba muestreaba cada seis cuadros, con lote de dos. Para el partido se guardaron detecciones cada cinco cuadros, cerca de 6 Hz, por bloques de unos 60 s. Se combinaron siete teselas de 640 px y cuatro de 1290 px sobre franjas de la imagen, con entrada de red de 384 px. Las franjas eran propias de esa cámara. La estrategia de 5 min con 10 s de solape es una opción de consolidación.
- **La cámara fija necesitó validación.** Faltaban pesos automáticos de cancha. Se usaron corrección radial y ajuste manual, control de desplazamientos y dos cortes cerca de 28:24,5 y 57:25,4. Una unión de archivos puede omitir juego. Se pasó de 105×68 normalizado a una escala estimada de 43×20,4 m. No fue una medición física.
- **Equipo y persona son distintos.** Hubo 15 jugadores, tres cambios individuales de equipo y arqueros rotativos. Un equipo llevaba pechera naranja y el otro camisetas variadas. El ID transitorio de una jugada no servía como identificador de todo el partido.
- **La pelota se trababa.** Se combinaron candidatos, descarte de objetos fijos y selección temporal con huecos. Para la jugada social se revisó la trayectoria a mayor frecuencia. Una animación fluida puede seguir siendo incorrecta.
- **El marcador cambió.** De 9–9 provisional a 9–10 tras revisar definiciones, posibles goles y saques. Una marca de tiempo apuntaba a la reanudación. Hubo que buscar el gol anterior. Para la autoría fue decisivo saber en qué equipo jugaba la persona en ese momento.
- **Salida.** El clip de ejemplo dura 30 s a 1080p y 30 fps, sin audio. La prueba aparte de 10 minutos en 4K con marcador integrado tardó unos 5 min 21 s usando VideoToolbox. Es tiempo de exportación, no de análisis.

## Margen de error y elección de IA

En una revisión manual aproximada se consideraron correctos unos 27 de 40 pases sugeridos. Eso describe esos candidatos, no cuántos pases reales se perdieron. En otra muestra hubo unos 13 aciertos sobre 20 cambios de posesión. La pelota pudo ubicarse cerca de tres cuartas partes del tiempo. Las muestras son pequeñas y específicas. No hay un margen universal ni una garantía de repetición.

| Si cambia… | Qué verificar antes de continuar |
| --- | --- |
| Agente o modelo de lenguaje | Si puede ejecutar comandos, ver imágenes y mantener contexto. Exigí artefactos y pruebas. Un agente solo de texto necesita validación visual humana. |
| Detector, pesos o resolución | Compará el mismo tramo etiquetado, separando personas y pelota, cerca y lejos. Medí falsos positivos y omisiones. |
| Tracker o muestreo | Contá cambios de identidad, fragmentación y duración de huecos tras cruces. |
| Lente, escala o posición | Repetí calibración y revisá error lejos de la cámara. Velocidad y distancia dependen de escala, suavizado y continuidad. |
| Reglas de eventos | Medí aciertos sobre candidatos y omisiones en tramos vistos completos. Informá numerador, denominador y tiempo sin evidencia. |

Conservá las decisiones en archivos pequeños. Para comparar versiones usá el mismo conjunto de validación separado del que usaste para ajustar parámetros. Nunca traslades estas cifras a otro partido.
