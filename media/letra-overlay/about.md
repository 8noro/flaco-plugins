# FLACo! Letra en pantalla

Plugin para FLACo! Local. Pone la letra en karaoke encima de tus juegos y apps, en 4 estilos y sin robarte los clics.

Versión 1.0. Linux. Requiere FLACo! 3.50 o superior.

¿Estás jugando, programando o mirando otra cosa y querés cantar igual? La letra queda flotando arriba de todo y se va llenando mientras suena el tema. El mouse pasa de largo, como si no estuviera.

## Qué hace

* **Muestra** la misma letra que ves en FLACo!, con la tapa, el título y el artista.
* **Pinta** la letra al ritmo: sílaba por sílaba o palabra por palabra si la letra lo trae, y si no, línea por línea. Las voces de fondo van aparte.
* **Marca** con tres puntitos las partes sin voz de 5 segundos o más, en letras con tiempos por palabra.
* **Lee** archivos `.ttml` puestos al lado del audio.
* **Acompaña** también a los CD de audio, con un vinilo girando en lugar de la tapa.

## Estilos

|Estilo|Cómo se ve|
|-|-|
|Clásico|tarjeta horizontal con tapa, título, letra y línea siguiente|
|Compacto|tapa chica y solo la línea actual|
|Tarjeta|vertical, con la tapa grande y todo centrado|
|Cine|solo la letra, centrada y sin fondo, como un subtítulo|

## Controles

|Acción|Qué hace|
|-|-|
|Ctrl + arrastrar con la rueda apretada|mover la letra|
|Ctrl + girar la rueda|cambiar el tamaño|
|Ctrl + clic de rueda|abrir el panel|
|Modo mover (en el panel)|arrastrar con el mouse, sin Ctrl|

El panel también se abre cambiando el interruptor "Abrir el panel de FLACo!" en los ajustes del plugin.

## Ajustes

Estilo, color de acento (Violeta, Rosa, Ámbar, Verde, Celeste o Lila), posición, tamaño de letra, fondo, opacidad y adelanto de la letra. Además podés mostrar la línea siguiente, sumar una barra de progreso y ocultar todo en pausa. Con más de un monitor, elegís en cuál aparece.

## Compatibilidad

Linux, en X11 y Wayland. Usa GTK 3 con PyGObject y pycairo. En Wayland conviene tener `gtk-layer-shell`; sin eso intenta funcionar por XWayland.

En Wayland, los atajos con Ctrl necesitan que tu usuario esté en el grupo `input`:

`sudo usermod -aG input $USER`

Después volvé a iniciar sesión. **Ojo:** ese grupo deja que cualquier programa tuyo lea el teclado. El plugin solo mira las teclas Ctrl. Si preferís no hacerlo, usá "Modo mover".

## Archivos

* `plugin.json`: datos y ajustes del plugin.
* `main.py`: integración con FLACo!.
* `overlay.py`: la ventana de la letra.
* `panel.py`: el panel de configuración.
* `teclas.py`: detección de la tecla Ctrl.
* `icon.svg`: ícono.

## Solución de problemas

* **No aparece la letra:** poné un tema a sonar. En pausa se oculta, salvo que desactives esa opción.
* **Dice que no encontró letra:** ese tema no tiene ninguna. Podés poner un `.lrc` o `.ttml` al lado del audio.
* **La letra va corrida:** ajustá el adelanto.
* **No responde a Ctrl:** en Wayland, revisá el grupo `input` o usá "Modo mover".
* **No arranca:** mirá `overlay.log` en la carpeta de datos del plugin.
