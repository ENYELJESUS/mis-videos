# Cómo hacer los vídeos
Formato: vertical 1080x1920, 30 fps, **entre 45 y 58 segundos**, español, para YouTube Shorts.

## Pasos
1. `bash sistema/preparar.sh` (necesita unos minutos).
2. Elige un tema de ciencia, espacio, naturaleza o historia que no esté en `temas.md`. Evita política, salud, sucesos recientes y personas vivas.
3. Comprueba cada dato en la web, con fuentes fiables. Busca si el récord o la cifra ha cambiado hace poco. Si un dato no se confirma, no se usa.
4. Copia `/home/claude/bh` a una carpeta nueva y cambia las rutas `/home/claude/bh` por la nueva en voz/sc/eng/sc_land/ver.
5. `narr.py`: guion por escenas: (texto hablado, subtítulo). En el subtítulo `/` separa trozos, `|` salto de línea y `*...*` amarillo. `PRE`, `POST` y `GAP` son pausas. Hay una entrada de PRE y POST por escena.
6. `venv/bin/python voz.py`: crea la voz y `tl.json`, e imprime lo que entiende un transcriptor. Si una frase se entiende mal, reescríbela (los nombres extranjeros, como suenan).
7. `mus.py`: música y efectos. Adapta los índices de escena a tu guion.
8. `sc.py`: una función por escena `sN(t,l,D)` que devuelve la imagen. Dibuja escenas PROPIAS del tema; no reutilices el agujero negro. Cambia también `SC`, `CY` y los `range(11)` / `range(10)`.
9. `stills.py salida.jpg 0:0 0:1.5 1:2 ...` (escena:segundo): mira todas las escenas antes del render. Corrige textos cortados o tapados.
10. `render.py`, une las escenas con ffmpeg concat y añade el audio con `loudnorm=I=-14:TP=-1.5`. Comprueba duración (<58 s) y tamaño (<100 MB), y mira una hoja de fotogramas del resultado.

## Estilo
- Gancho hablado y visual completo antes del segundo 3, con texto desde el primer fotograma.
- Frases cortas, cambio de escena cada 4-7 s, cada dato lleva al siguiente, pregunta final y cierre que enlaza con el principio.
- Subtítulos entre y=1300 y y=1480. Nada importante por debajo de y=1550 ni pegado al borde derecho.
- Respeto en temas con víctimas. Sin personajes, logos ni música de terceros.
- `titanic/` es un ejemplo de tono serio y `agujero/` de tono rápido.

## Subir los vídeos
- El sistema vive en la rama `videos`. Los MP4 del día van en la rama `cola`, que se rehace cada vez para que el repositorio no crezca:
  `git checkout --orphan cola && git rm -rfq --cached . ` , añade SOLO los mp4 del día con nombre simple (p. ej. `2026-12-21-a.mp4`), commit y `git push -f origin cola`. Después vuelve a `videos`.
- Enlace directo: `https://raw.githubusercontent.com/ENYELJESUS/mis-videos/cola/NOMBRE.mp4` (comprueba que responde 200).
- Súbelos a YouTube en **privado**. Al acabar, añade los temas a `temas.md` y haz push en `videos`.
