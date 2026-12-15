# 2 · Triage, nombres y revisión de goles

El agente genera `trabajo/borrador.json` con el formato de [ejemplo.json](../ejemplo.json). Ese archivo de ejemplo es ficticio. Abrí [revision.html](../revision.html) **desde la copia local** y elegí el borrador y el video correspondiente. No hace falta servidor. Si el navegador no decodifica HEVC, generá un proxy local H.264 que conserve los mismos tiempos. Descargá `revision.json` antes de cerrar. Para continuar cargá la última descarga.

## Primero la persona, después el nombre

1. Agrupá fragmentos compatibles con IDs persistentes J01, J02… y guardá el mapeo fuente, intervalo, equipo y confianza. Rechazá fusiones si aparecen simultáneamente. Separá suplentes, espectadores y árbitros.
2. Prepará una hoja de contacto local con 3–5 recortes nítidos por ID. Incluí principio, mitad, final y ambos lados de oclusiones, cambios de ropa o de equipo. Usá pistas deportivas como pechera, medias y dorsal. No uses reconocimiento facial.
3. Cargá `pista` y `muestras_s` en el borrador. El usuario salta a esas muestras y asigna alias o pide unir o separar en la nota. Un nombre vacío es válido. Dos personas pueden compartir nombre. Conservá el ID como clave.
4. El agente aplica las correcciones de fragmentos después de aclarar las notas ambiguas. La página edita el JSON, no recalcula el tracking. Guardá una tabla de equivalencias versionada. Volvé a mostrar las identidades afectadas antes de recalcular métricas.

## La definición y la reanudación son evidencias distintas

- Buscá acercamientos al arco, trayectorias compatibles y reanudaciones cerca del centro. Agrupá candidatos duplicados. Revisá también saques sin gol asociado, recorriendo hacia atrás hasta la definición. Descartá inicio, entretiempo, pausas, devoluciones y cortes.
- Mostrá desde 8 s antes hasta 3 s después a velocidad original y ofrecé pausa, zoom y avance corto. La página permite mover el encuadre, ajustar `t_s` y saltar a `saque_s` aparte. Extendé la ventana si no aparece el arco. Un saque ayuda a localizar una jugada pero no prueba quién tocó la pelota.
- Registrá `estado` como posible, confirmado o descartado. Conservá la evidencia, el tiempo original y el revisado, las confianzas iniciales del gol y del autor por separado, y la fuente de la corrección. Si no se distingue el último toque dejá `autor` vacío. Para confirmar una autoría sugerida dejá constancia explícita en `nota`. No atribuyas un gol por cercanía. Revisá el equipo del jugador en ese instante.
- Incorporá goles omitidos como candidatos nuevos al borrador, sin perder decisiones previas. Tras cada revisión, ordená por segundo, verificá límites, equipo y duplicados, y calculá el acumulado desde el resultado inicial validado. Si falta el comienzo, indicá parcial. Sumá solo confirmados. Mostrá los posibles por separado.
- Exportá `goles.json` y `goles.csv`. Verificá que el último acumulado coincida con la suma por equipo, que los goles sin autor mantengan su lugar y que un mismo gol no se duplique por bloques. Regenerá dashboard, clips y marcador desde esa única tabla.
