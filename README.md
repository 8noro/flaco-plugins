# flaco-plugins
A plugin store for FLACo!

## Publicar o actualizar un plugin
1. Comprimí el contenido de la carpeta del plugin (con `plugin.json` en la raíz) como `plugins/<id>.flacpl`.
2. Si es una actualización, subí `version` en `plugin.json`.
3. Corré `python3 build.py`, y hacé commit y push de todo.

La app instala solo lo que está en este repo: revisá cada plugin antes de aceptarlo.
