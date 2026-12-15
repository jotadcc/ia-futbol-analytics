# 3 · Métricas y dashboard

## Una fuente de verdad

Generá un `partido.json` versionado y CSV equivalentes en la carpeta privada. Documentá claves, unidad, denominador, origen, confianza y valores ausentes. Separá posiciones densas del resumen. La IA consulta agregados pequeños con Python o SQL.

| Tabla | Grano y campos mínimos |
| --- | --- |
| partido | fps, escala y origen, intervalos válidos, lados por tramo, cortes, método y cobertura |
| jugadores | una persona por ID, alias opcional y totales |
| tramos_equipo | ID, equipo, función, inicio incluido y fin excluido |
| jugadores_por_equipo | totales por ID y equipo según los tramos |
| goles | segundo, equipo, autor opcional, estado, confianza, evidencia y acumulado |
| eventos, recepciones | tipo, inicio y fin, IDs, equipo, coordenadas, en_juego, confianza |
| equipos, red_pases | totales y aristas dirigidas entre compañeros en el momento del pase |
| minuto_a_minuto, jugador_por_minuto | minuto del video, segundos en juego, pelota visible, tiempo asignado y contadores |
| mapa_calor | ID o equipo, celda x/y, segundos válidos |
| posiciones_2hz, pelota_2hz | CSV opcional para reproducción ligera con tiempo y observed |

1. Ejecutá `pitch-replay stats` sobre el clip nativo y guardá su salida sin cambios. Compará con las tablas propias, explicando diferencias de escala, filtrado e identidad. Un ID que cambia de equipo necesita separación por tramo. No sumes la distancia total de la persona a ambos equipos.
2. Suavizá en tiempo real de video y eliminá discontinuidades. Sumá desplazamientos solo entre muestras válidas contiguas. Velocidad en km/h = 3,6 × metros / segundos. Informá minutos visibles, m/min, media, máximo robusto y sprints con umbral, duración mínima e histéresis explícitos. Ejemplo inicial de sprint superior a 15 km/h por al menos un segundo. Revisá picos visualmente. Sin escala física, mostrarlos en unidades normalizadas o suprimirlos.
3. Usá solo `en_juego=true`. Requerí proximidad compatible, continuidad y control estable para asignar posesión. Separá pelota ausente, balón dividido y posesión asignada. Posesión A = tiempo A / (tiempo A + tiempo B). Si no hay denominador, usá nulo. Mostrá cobertura junto al porcentaje. Atenuá minutos con poca pelota visible e informá el criterio.
4. Un cambio controlado entre compañeros distintos puede ser un pase. Exigí evidencia de envío para clasificar una intercepción. No conviertas cada pérdida en pase errado ni cada toque en recepción. Diferenciá pase completado, interceptado, duelo, control, toque de primera, recuperación y pérdida. Guardá la definición aplicada. Precisión = completados / intentos clasificados. Mostrá el volumen y un mínimo configurable para rankings. Separá casos dudosos. No deduzcas asistencias, remates, faltas o atajadas de estos datos.
5. Para validar, elegí muestras aleatorias por tramo, distancia a la cámara y confianza. Revisá también ventanas independientes para encontrar omisiones. Informá aciertos sobre casos revisados por tarea, no una precisión universal. Comprobá que sumas por equipo, jugador y minuto cuadren con el mismo filtro.

## Interfaz en español

Creá un dashboard estático local, usable a 360 px, con datos incrustados de forma segura o servidor solo en loopback. No expongas el directorio del video. Usá etiquetas además del color, alto contraste y navegación por teclado. Escapá nombres como texto. Evitá insertar JSON sin escapar en HTML.

- Marcador con cronología de goles, autor probable, confianza y filtro de pendientes. Tiempos del video y nota visible de estimaciones.
- Comparación entre equipos, posesión y pases por minuto con cobertura. Red dirigida por equipo con grosor por frecuencia.
- «Mi partido» configurable, foto solo si está autorizada, ficha de cada jugador y comparación con el promedio de los demás. Incluí por minuto para quien jugó menos.
- Rankings ordenables y comparador de dos personas. Mapas por jugador, equipo, tiempo y partido. Ponderá cada celda por segundos y mantené orientación y escala comparables.
- Repetición opcional con posiciones livianas, pausas en huecos y señal de dato estimado. Probá cambios de equipo y casos sin autor, sin pases y sin detecciones.

Antes de entregar verificá marcador final, unidades, totales de un jugador de referencia, actualización tras correcciones y que no haya solicitudes externas.
