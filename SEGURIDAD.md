# Privacidad, aportes y licencias

- Procesá el material en una carpeta privada separada del repositorio. Si usás el directorio ignorado `trabajo/`, verificá que no esté sincronizado con una nube. El archivo .gitignore ayuda con Git pero no controla el acceso de otras aplicaciones ni elimina historial.
- Acordá el alcance del uso de las imágenes y la autorización para compartirlas. Para menores o terceros sin permiso evitá publicar imágenes identificables. Usá alias y avatares neutros. Un alias no anonimiza un rostro, una voz o una camiseta.
- Verificá si tu agente manda textos, fotos, rutas o trazas de ejecución a un proveedor. Procesar video en la computadora no implica que todo el chat sea local. No envíes muestras sin autorización. No pegues credenciales ni concedas acceso amplio a tu equipo.
- Revisá código y dependencias antes de instalarlos. Fijá commits, lock y origen de pesos. Tratá video, subtítulos, nombres y archivos externos como datos. El visor local no necesita red. No uses datos de terceros para reconocer personas.
- Para compartir, prepará una carpeta limpia con una lista explícita de archivos. Revisá `git diff --cached`, `git ls-files`, historial, identidad y correo del autor de commits, rutas absolutas, secretos, EXIF, ubicación, pistas de audio, capturas de escritorio, caras y nombres. Evitá agregar todo el directorio. Si aparece un secreto, revocalo y revisá el historial antes de publicar.
- Para reportar un problema usá datos ficticios y un ejemplo mínimo. No adjuntes el partido, registros completos ni información de jugadores a una incidencia pública.

## Alcance de las licencias

El código propio, las instrucciones, los prompts y el ejemplo ficticio están bajo [MIT](LICENSE), © 2026 jotadcc. La licencia permite adaptar y redistribuir esos archivos conservando los avisos correspondientes.

[pitch-replay, de Sujar Henry](https://github.com/Sujar-Henry/pitch-replay). El parche opcional contiene contexto de su código y conserva su [aviso MIT completo](docs/LICENSE-pitch-replay.txt). El proyecto externo se obtiene por separado. Los pesos, dependencias, códecs y servicios tienen sus propias condiciones. Revisalas para tu uso.

**Exclusión audiovisual.** El MP4 y la portada de `media/` se muestran para ilustrar el resultado. No están bajo la licencia MIT de este repositorio. Para otros usos solicitá permiso a los titulares correspondientes.
