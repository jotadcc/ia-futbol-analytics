# Prompt completo para adaptar

Versión depurada del pedido original con las correcciones de la prueba. Copiá el bloque en lugar del prompt corto cuando quieras definir más detalles.

```text
Analizá mi partido amateur grabado desde una sola cámara. Trabajá en español,
sin relato. Abrí https://github.com/jotadcc/poc-futbol-ia y seguí AGENTS.md.
Video local: <ruta>. Hardware: <detectalo>. Equipos: <colores o por confirmar>.
Cancha medida: <largo y ancho o desconocidos>. Jugador destacado: <opcional>.
Entregables: <dashboard privado, CSV, mapas, clip social, marcador>.

Usá https://github.com/Sujar-Henry/pitch-replay con el commit fijado en la guía.
Leé README, pipeline y auto_pitch, corré demo offline y stats. Explicá qué
resuelve la librería, qué falta implementar y qué podés ejecutar realmente.
Guardá un registro de versiones y de la precisión observada en mi muestra.

Primero elegí dos minutos en juego. Revisá líneas curvas, estabilidad, cortes
y orientación. Probá calibración automática si hay pesos compatibles. Si falla,
calibrá por tramo estable. Conservá detalle con mosaicos y 5–10 muestras/s.
Mostrame un frame con líneas, IDs y equipos, un clip corto, cobertura real
de pelota, fallos de identidad, stats y estimación de tiempo y disco.
Esperá mi aprobación antes de procesar el resto.

Después procesá por bloques con solapamiento y progreso reanudable.
Separá los fragmentos del tracker de la identidad de una persona.
Dame una página local para agrupar, separar y nombrar jugadores. Permití
cambios de equipo y arquero. Nunca asignes un nombre por parecido facial.
Revisemos goles y posibles goles con secuencias ampliables del arco, reloj,
autor, confianza y saque del medio aparte. Quiero confirmar, corregir,
descartar y exportar mis decisiones sin perderlas al recalcular.

Generá tracking nativo, CSV, JSON y un dashboard móvil con marcador,
cronología, comparación por equipo, mi ficha frente al resto, fichas,
rankings, pases, posesión, mapas y comparador. Separá observados de
estimados. Señalá intervalos dudosos, cobertura y límites de cada métrica.
No inventes eventos, autores, asistencias ni valores físicos sin escala.

Para redes proponé tres jugadas con timestamp y motivo. Priorizá una donde
se vea la pelota. Mostrame un frame antes de exportar. Seguí la jugada
con zoom suave, abrí el plano al pase, sincronizá el 2D y diferenciá
estadísticas de la jugada y del partido. Usá nombres y fotos autorizados.
Mantené mis archivos locales. No publiques nada. Para retomar dejá el
estado en trabajo/progreso.json y un resumen de lo que sigue.
```

**Para otra sesión:** «Retomá el proyecto local. Leé AGENTS.md, trabajo/progreso.json y la guía de la etapa activa. Verificá los archivos existentes y continuá sin repetir el procesamiento aprobado».
