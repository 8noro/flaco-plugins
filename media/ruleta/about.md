# Ruleta de discos

Plugin para FLACo! Local. Girás un vinilo y él elige qué escuchar.

Versión 1.2. Windows y Linux. Requiere FLACo! 3.46 o superior.

## Instalación

1. Instalá `ruleta.flacpl` desde FLACo!, o descomprimilo en `plugins/ruleta/`.
2. Cerrá FLACo! del todo (también desde la bandeja) y abrilo de nuevo.
3. Aparece el botón **Ruleta** en la barra lateral.

## Modos

| Modo | Resultado |
|---|---|
| Artistas | Un artista; se reproducen sus temas |
| Discos | Un álbum entero |
| Toda la biblioteca | Un tema: primero se sortea el disco y después la canción |
| Varios artistas | Un álbum de los artistas que marques |

## Uso

1. Elegí un modo.
2. Apretá **Girar**.
3. Apretá **Reproducir** o **Girar de nuevo**.

Recuerda el último modo y los artistas marcados, y evita repetir el resultado anterior.

## Detalles

- Toma hasta 5000 discos.
- En "Toda la biblioteca", un tema de un disco corto tiene más chances que uno de un disco largo.
- Si tenés instalado **Overlay para OBS**, el sorteo también se ve en el stream.

## Archivos

- `plugin.json`: datos del plugin.
- `ui.js`: toda la lógica y la interfaz.
- `icon.svg`: ícono.

## Solución de problemas

Si el botón no aparece o no suena nada, revisá `flaco.log`.
