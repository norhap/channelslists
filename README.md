# channelslists
 Channels Lists by Sorys and vuplusmania

## Fechas de las listas Sorys

Cada carpeta `Sorys-*` contiene su propia fecha de actualización. Antes de
crear el commit con nuevas listas:

1. Copia los archivos de las variantes que Sorys haya actualizado.
2. Desde esta carpeta, con Git y Python 3 disponibles en la consola, ejecuta:

   ```text
   python actualizar_fechas_sorys.py DD-MM-AAAA
   ```

   Sustituye `DD-MM-AAAA` por la fecha real publicada por Sorys. En Windows
   también puedes utilizar `py actualizar_fechas_sorys.py DD-MM-AAAA`.
   La herramienta detecta archivos nuevos, modificados y eliminados, preparados
   o no para el commit, respecto al último commit. No cambia las fechas de
   variantes sin cambios de contenido ni las de Vuplusmania. Si diferentes
   variantes tienen distintas fechas de publicación, actualízalas en commits
   separados con su fecha correspondiente.
3. Revisa con `git status` y `git diff` las listas y sus fechas. Incluye los
   archivos de fecha en el commit, incluso si ya habías ejecutado `git add`
   antes de la herramienta; después crea el commit y haz push.

La comparación es local: ejecuta la herramienta después de copiar las listas y
antes de confirmar los cambios. Revisa cualquier modificación previa de un
archivo de fecha si la herramienta muestra un error. No adivina fechas.
