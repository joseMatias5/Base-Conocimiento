"""Transcribe el audio de un video (enlace de Instagram, YouTube, TikTok... o archivo local) a texto.

Uso:
    python -P herramientas/transcribir-video.py <enlace-o-archivo> [--modelo small] [--idioma es]
                                             [--salida transcripcion.txt] [--cuadros 2]

Necesita (una sola vez):
    Windows: winget install yt-dlp.yt-dlp ; winget install Gyan.FFmpeg ; python -m pip install faster-whisper
    Linux:   sudo apt install ffmpeg ; python3 -m pip install --user yt-dlp faster-whisper

- Con `-P` y no `-I`: `-I` deja afuera los paquetes instalados en la carpeta del usuario (L-172).
- Todo corre en la PC: el audio no se envía a ningún servicio. La primera vez baja el modelo de voz
  (small ≈ 500 MB; medium ≈ 1,5 GB, más preciso).
- El audio se decodifica con ffmpeg y se pasa ya convertido, porque PyAV 19 rompe faster-whisper 1.2.1
  (`metadata_errors`).
- `--cuadros N` guarda un cuadro cada N segundos (para leer el texto que el video muestra en pantalla y no dice).
- Si el sitio pide iniciar sesión, agregar `--cookies-desde chrome` (usa la sesión de ese navegador).
"""
from __future__ import annotations

import argparse
import glob
import io
import os
import shutil
import subprocess
import sys
import tempfile

TASA = 16000


def buscar_programa(nombre: str) -> str:
    ruta = shutil.which(nombre)
    if ruta:
        return ruta
    # winget instala sin recargar el PATH de la terminal abierta: buscar en su carpeta de paquetes.
    base = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Packages")
    candidatos = glob.glob(os.path.join(base, "**", nombre + ".exe"), recursive=True)
    if candidatos:
        return candidatos[0]
    sys.exit(f"No encuentro «{nombre}». Instalalo (ver la ayuda de este script) o abrí una terminal nueva.")


def formato_tiempo(segundos: float) -> str:
    s = int(segundos)
    return f"{s // 60}:{s % 60:02d}"


def descargar(enlace: str, carpeta: str, cookies: str | None) -> str:
    cmd = [buscar_programa("yt-dlp"), "-q", "--no-warnings", "--no-playlist",
           "--ffmpeg-location", os.path.dirname(buscar_programa("ffmpeg")),
           "-o", os.path.join(carpeta, "video.%(ext)s"), enlace]
    if cookies:
        cmd[1:1] = ["--cookies-from-browser", cookies]
    subprocess.run(cmd, check=True)
    archivos = glob.glob(os.path.join(carpeta, "video.*"))
    if not archivos:
        sys.exit("yt-dlp terminó sin bajar el video (¿pide iniciar sesión? probá con --cookies-desde).")
    return archivos[0]


def extraer_audio(video: str, carpeta: str) -> str:
    pcm = os.path.join(carpeta, "audio.pcm")
    subprocess.run([buscar_programa("ffmpeg"), "-loglevel", "error", "-y", "-i", video,
                    "-ac", "1", "-ar", str(TASA), "-f", "s16le", pcm], check=True)
    return pcm


def extraer_cuadros(video: str, cada: float, destino: str) -> None:
    os.makedirs(destino, exist_ok=True)
    subprocess.run([buscar_programa("ffmpeg"), "-loglevel", "error", "-y", "-i", video,
                    "-vf", f"fps=1/{cada}", os.path.join(destino, "cuadro-%03d.png")], check=True)


def transcribir(pcm: str, modelo: str, idioma: str) -> list[str]:
    import numpy as np
    from faster_whisper import WhisperModel

    audio = np.fromfile(pcm, dtype=np.int16).astype(np.float32) / 32768.0
    if audio.size == 0:
        sys.exit("El video no tiene audio.")
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    segmentos, info = m.transcribe(audio, language=idioma, vad_filter=True)
    lineas = [f"duración: {formato_tiempo(info.duration)}"]
    lineas += [f"[{formato_tiempo(s.start)}] {s.text.strip()}" for s in segmentos]
    return lineas


def main() -> None:
    for flujo in (sys.stdout, sys.stderr):  # antes de argparse: la ayuda lleva «≈» y la consola no es UTF-8
        if isinstance(flujo, io.TextIOWrapper):
            flujo.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("origen", help="enlace del video o ruta de un archivo local")
    p.add_argument("--modelo", default="small", help="tiny, base, small, medium, large-v3 (default: small)")
    p.add_argument("--idioma", default="es")
    p.add_argument("--salida", help="archivo .txt donde guardar la transcripción")
    p.add_argument("--cuadros", type=float, help="guardar un cuadro cada N segundos junto a la salida")
    p.add_argument("--cookies-desde", help="navegador del que tomar la sesión (chrome, firefox, edge)")
    a = p.parse_args()

    with tempfile.TemporaryDirectory(prefix="transcribir-") as tmp:
        video = a.origen if os.path.isfile(a.origen) else descargar(a.origen, tmp, a.cookies_desde)
        lineas = transcribir(extraer_audio(video, tmp), a.modelo, a.idioma)
        if a.cuadros:
            destino = os.path.splitext(a.salida)[0] + "-cuadros" if a.salida else "cuadros"
            extraer_cuadros(video, a.cuadros, destino)
            lineas.append(f"(cuadros guardados en {os.path.abspath(destino)})")

    texto = "\n".join(lineas)
    print(texto)
    if a.salida:
        with open(a.salida, "w", encoding="utf-8") as f:
            f.write(texto + "\n")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(f"Falló {os.path.basename(str(e.cmd[0]))} (código {e.returncode}): ¿el enlace o el archivo existen?")
