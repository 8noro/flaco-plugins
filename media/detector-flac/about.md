# Detector de FLAC falsos

**¿Ese FLAC es de verdad?** Revisá tu biblioteca y encontrá los archivos sin pérdida que parecen venir de un MP3 o AAC.

## Qué hace

- **Revisa un álbum o toda la biblioteca** y marca cada tema como auténtico, dudoso o sospechoso.
- **Indica cuán constante es el corte** a lo largo del tema, para evitar falsas alarmas.
- **Detecta 24 bits inflados** desde 16.
- **Recuerda lo ya analizado:** volver a escanear es mucho más rápido.
- **Muestra el espectrograma** de la canción completa, para que lo veas con tus propios ojos.
- **Exporta un reporte en .json** con el veredicto, la frecuencia de corte y los datos técnicos de cada tema analizado.
- **Solo lee tus archivos.** No los modifica ni los borra.

## Cómo se usa

1. Entrá a un álbum y tocá **¿FLAC real?**, o andá a la sección de artistas y tocá **Escanear todo**.
2. Mirá el resultado de cada tema.
3. Tocá un tema para abrir su espectrograma.
4. Si querés, usá **Revisar toda la biblioteca** o **Exportar JSON**. El reporte se guarda en la carpeta `Downloads`.

## Los resultados

| Color | Significado |
|---|---|
|  Verde | Parece auténtico |
|  Amarillo | Dudoso: conviene mirar el espectrograma |
|  Rojo | Probablemente viene de un archivo con pérdida |
|  Gris | No se pudo juzgar |

## Tené en cuenta

El resultado es una **pista, no una prueba**. Algunas grabaciones viejas o ciertos másters ya vienen con los agudos cortados, y algunos MP3 o AAC pueden pasar sin ser detectados.

## Requisitos

- FLACo! 3.46 o superior
- Windows o Linux
- FFmpeg y NumPy

**Autor:** [Fr4ncheMG](https://github.com/FrancheGames) · **Versión:** 1.4
