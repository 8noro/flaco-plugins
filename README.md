# FLACo! Local Plugin Store
A plugin store for FLACo!

## Editar un plugin

`editar.py` cambia la versión, el icono o la metadata de un plugin y actualiza el `.flacpl`, `media/` e `index.json` a la vez.

```bash
python3 editar.py listar
python3 editar.py ver numpad
python3 editar.py numpad --version 0.3
python3 editar.py numpad --bump
python3 editar.py numpad --icon icono.svg
python3 editar.py numpad --nombre "Numpad" --autor Oron_8 --os linux,windows
python3 editar.py numpad --set 'links=[{"label":"GitHub","url":"https://github.com/oron8"}]'
python3 editar.py --help
```

## Temas y plugins nativos

Los temas van en `plugins/` igual que los plugins, con `"type": "theme"` en `plugin.json`. `build.py` copia al índice el tipo, los colores (para la vista previa) y, si traen parte nativa, los sistemas para los que hay binario. Piden FLACo! Local 3.73.
