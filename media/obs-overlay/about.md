# Overlay para OBS

Plugin para FLACo! Local. Muestra en OBS el tema que suena y el resultado de la ruleta.

Versión 1.3. Windows y Linux. Requiere FLACo! 3.46 o superior.

## Instalación

1. Instalá `obs-overlay.flacpl` desde FLACo!, o descomprimilo en `plugins/obs-overlay/`.
2. Cerrá FLACo! del todo (también desde la bandeja) y abrilo de nuevo.
3. En OBS, agregá una fuente **Navegador** con la URL `http://127.0.0.1:47810`.
4. Poné un tamaño de 800 x 600. El fondo es transparente.

## Formas

|Forma|Valor|Tamaño orientativo|
|-|-|-|
|Píldora|`pildora`|800 x 220|
|Tarjeta vertical|`tarjeta`|300 x 420|
|Barra ancha abajo|`barra`|1920 x 130|
|Tapa con texto encima|`cuadrado`|340 x 340|
|Vinilo saliendo de la tapa|`sobre`|680 x 240|
|Solo el vinilo|`vinilo`|300 x 300|
|Solo texto|`minimo`|600 x 180|
|Cinta en movimiento|`cinta`|1920 x 60|

La forma elegida en **Configurar** cambia en vivo. Para fijar una forma en una fuente, o usar varias a la vez, agregá el valor a la URL: `http://127.0.0.1:47810/?forma=tarjeta`. Esa fuente ignora lo que elijas en Configurar.

## Configuración

|Opción|Por defecto|Nota|
|-|-|-|
|Puerto|47810|Si lo cambiás, reiniciá FLACo!|
|Forma|Píldora|Se aplica en vivo|
|Mostrar también en pausa|Desactivado|Si está apagado, el overlay se esconde al pausar|

## Compatibilidad con el plugin Ruleta

El overlay funciona solo, pero con **Ruleta de discos** 1.1 o superior también muestra el sorteo en el stream:

1. Mientras gira, el vinilo acelera y aparece "La ruleta está girando".
2. Al frenar, muestra lo que salió, con su tapa.
3. A los pocos segundos vuelve al tema actual.

No hay que configurar nada: alcanza con tener los dos instalados y reiniciar FLACo!. Con Ruleta 1.0, el overlay muestra la música pero no el sorteo. La forma "Solo el vinilo" muestra el giro y la tapa, sin texto.

## Seguridad

El plugin abre un servidor propio que solo acepta conexiones desde la misma PC. No sirve si OBS está en otra computadora. Cualquier programa de la PC puede leer desde ahí lo que estás escuchando.

## Archivos

* `plugin.json`: datos y opciones.
* `main.py`: servidor local.
* `ui.js`: envía el tema actual.
* `overlay.html`: lo que se ve en OBS.
* `icon.svg`: ícono.

## Solución de problemas

* **Se ve en blanco:** reproducí un tema y revisá `flaco.log`; ahí avisa si el puerto estaba ocupado.
* **No cambia la forma:** quitá `?forma=` de la URL.

