# Espacio

Plugin para FLACo! Local: un visualizador 3D de estrellas y planetas que se mueve con la música y reacciona a la letra.

| | |
|---|---|
| Archivo | `espacio.flacpl` |
| Versión | 3.0 |
| API de plugins | 1 |
| Versión mínima de la app | FLACo! Local 3.52 |
| Sistemas | Windows y Linux |
| Autor | [Fr4ncheMG](https://github.com/FrancheGames) |
| Fecha | 27 de diciembre de 2026 |

## Instalación

1. Hacé doble clic en `espacio.flacpl`.
2. Confirmá la instalación.
3. Si FLACo! está abierto y no aparece, cerralo del todo y abrilo de nuevo.

> Un plugin puede leer y borrar archivos y usar internet. Instalá solo los que vengan de alguien en quien confíes.

## Uso

Abrí el panel de Visualizadores y elegí **Sistema solar** o **Viaje espacial**. Los botones aparecen en inglés (*Solar system*, *Space travel*) si el idioma del sistema no es español. El último modo elegido queda guardado.

Para salir del modo, elegí otro visualizador o usá las flechas arriba y abajo.

### Sistema solar

Muestra el Sol, nueve cuerpos en órbita (ocho planetas y la Luna, que aquí acompaña a la Tierra), lunas, un cinturón de asteroides, estrellas y una galaxia.

| Acción | Efecto |
|---|---|
| Arrastrar | Gira la cámara |
| Rueda del mouse | Acerca o aleja |

### Viaje espacial

Un viaje sin fin entre rocas, planetas, anillos de luz y polvo estelar. No tiene controles de cámara.

## Reacción a la música

- **Volumen:** cambia la velocidad, el brillo y la intensidad de la nebulosa.
- **Notas y golpes:** detecta cada nota o golpe nuevo, sobre todo en la melodía, aunque haya un fondo constante.
- **Graves:** agrandan el Sol y marcan los pulsos.
- **Tempo:** usa el BPM del tema; si no lo tiene, lo estima con los golpes de graves.
- **Color:** parte del color más vivo de la tapa (violeta si es en blanco y negro) y cambia cuando detecta una nueva sección del tema.

Usa el análisis de audio de la app. Si no está disponible, escucha directamente lo que se está reproduciendo, sin modificar la salida de sonido.

### Formatos de Codekk +

Si está instalado el plugin **Codekk +**, Espacio analiza con su mismo decodificador los formatos poco comunes (módulos, chiptunes, DSD y otros), y los comunes que la app no logra analizar. Sirve para todos los visualizadores de la app, no solo los de Espacio. Es opcional. La primera vez que suena un tema de estos, el visualizador puede tardar un poco en reaccionar.

## Reacción a la letra

Requiere letras **TTML sincronizadas**. Las palabras aparecen en 3D a medida que se cantan.

| Si se canta… | Pasa esto |
|---|---|
| Un color (rojo, *blue*, dorado, turquesa, etc.) | La escena se tiñe de ese color durante 3 segundos |
| Un planeta, «Sol» o «Luna» (en español o inglés) | El astro crece o se acerca y explota en bloques |
| «Planeta» o *planet* | Explota un cuerpo al azar (nunca el Sol) |
| El nombre del álbum (tres letras o más) | Aparece la tapa en 3D y explota con sus colores |

En el sistema solar, cada astro que explota vuelve a los 6 segundos. Las explosiones sacuden el panel.

## Configuración

| Opción | Clave | Por defecto | Qué hace |
|---|---|---|---|
| Modo experimental: oraciones completas | `oraciones` | Desactivado | En letras sincronizadas solo por oración, muestra la frase entera y quieta. Se aplica desde el próximo tema. |

## Accesibilidad

Si el sistema tiene activada la reducción de movimiento, los visualizadores se mueven más despacio, no sacuden el panel y las palabras aparecen con un fundido en lugar de volar.

## Detalles técnicos

```text
espacio.flacpl
├── plugin.json         Metadatos y configuración
├── main.py             Rutas y análisis de formatos de Codekk +
├── ui.js               Visualizadores, audio y letras
├── three.min.js        Biblioteca 3D incluida (funciona sin internet)
├── three-LICENSE.txt   Licencia MIT de three.js
└── icon.svg            Ícono
```

- `main.py` sirve three.js desde `/_plugins/espacio/three.js` y suma el análisis de Codekk + al de la app.
- `ui.js` detecta el panel `#viz` y le agrega sus botones, sin modificar el código de la app.
- Consulta `/_plugins/espacio/settings`, `/_local/api/viz/…`, `/api/lyrics/…` y `/api/cover/album/…`.
- El análisis de audio usa 48 bandas.
- El modo elegido se guarda en `localStorage`, con la clave `sp-viz`.

## Licencias

three.js se distribuye bajo licencia MIT. El paquete no indica una licencia para el código propio del plugin.
