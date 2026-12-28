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
