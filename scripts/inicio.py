"""Diagnóstico local sin rutas, etiquetas de cámara ni contenido audiovisual en la salida."""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess
import sys


def diagnostico(video):
    if not video.is_file():
        raise ValueError("No se encuentra el archivo de entrada.")
    if not shutil.which("ffprobe"):
        raise ValueError("Instalá FFmpeg con ffprobe.")
    proc = subprocess.run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=codec_name,width,height,avg_frame_rate,r_frame_rate:format=duration,size",
        "-of", "json", str(video.resolve())], capture_output=True, check=True)
    info = json.loads(proc.stdout)
    stream = info["streams"][0]
    duration = float(info["format"]["duration"])
    fps = float(Fraction(stream["avg_frame_rate"]))
    if not math.isfinite(duration) or duration <= 0 or fps <= 0:
        raise ValueError("Revisá la duración y la cadencia del video.")
    # Huella rápida para detectar cambios accidentales. No reemplaza un hash completo.
    digest = hashlib.sha256()
    with video.open("rb") as src:
        size = video.stat().st_size
        digest.update(str(size).encode())
        for pos in (0, size // 2, max(0, size - 1048576)):
            src.seek(pos)
            digest.update(src.read(1048576))
    return dict(huella_parcial=digest.hexdigest(), video=stream, duracion_s=duration,
                bytes=size, fps_promedio=round(fps, 6), herramientas={
                    name: bool(shutil.which(name)) for name in ("ffmpeg", "ffprobe", "git", "uv")})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", type=Path)
    ap.add_argument("--salida", type=Path, default=Path("trabajo"))
    args = ap.parse_args()
    info = diagnostico(args.video)
    out = args.salida
    out.mkdir(parents=True, exist_ok=True)
    state = out / "progreso.json"
    if state.exists():
        old = json.loads(state.read_text(encoding="utf8"))
        if old.get("huella_parcial") != info["huella_parcial"]:
            raise ValueError("Hay otro proyecto en esta carpeta. Elegí otra con --salida.")
    else:
        old = dict(etapa="00-prueba", huella_parcial=info["huella_parcial"],
                   diagnostico="video.json", configuracion={}, bloques_validos=[],
                   pendientes=[], decisiones=[], aprobaciones=[], siguiente="Validar demo y muestra")
    for file, data in [(out / "video.json", info), (state, old)]:
        if file == state and file.exists():
            continue
        tmp = file.with_suffix(".json.tmp")
        with tmp.open("x", encoding="utf8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        tmp.replace(file)
    print(json.dumps(dict(info, etapa=old["etapa"],
                          libres_GiB=round(shutil.disk_usage(out).free / 2**30, 1)), ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, IndexError, KeyError, OSError, ZeroDivisionError, subprocess.CalledProcessError) as e:
        sys.exit(str(e) if type(e) is ValueError else "No se completó el diagnóstico. Revisá entrada, estado y permisos locales.")
