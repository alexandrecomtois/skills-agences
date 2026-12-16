#!/usr/bin/env python3
"""Prépare une vidéo pour l'audit : planches d'images, plans, silences, transcription.

Usage : python3 preparer.py video.mp4 dossier-de-sortie
Demande ffmpeg. Whisper est facultatif. La vidéo n'est jamais modifiée ni envoyée ailleurs.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

PAR_PLANCHE = 12
MAX_IMAGES = 48


def lancer(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def moments(duree):
    """Serré au début et à la fin, là où se jouent l'accroche et l'appel à l'action."""
    t = {round(i * 0.5, 2) for i in range(7)}
    t |= {round(duree - 0.1 - i * 0.5, 2) for i in range(7)}
    pas = max(1.0, duree / (MAX_IMAGES - 14))
    x = 3.0
    while x < duree:
        t.add(round(x, 2))
        x += pas
    return sorted(v for v in t if 0 <= v < duree)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    video, sortie = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    if not video.is_file() or video.stat().st_size == 0:
        sys.exit(f"Vidéo introuvable ou vide : {video}")
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("ffmpeg n'est pas installé. Demande plutôt la transcription et des captures.")
    sortie.mkdir(parents=True, exist_ok=True)

    info = json.loads(lancer(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                              "-of", "json", str(video)]).stdout or "{}")
    flux = info.get("streams", [])
    image = next((s for s in flux if s.get("codec_type") == "video"), None)
    if not image:
        sys.exit("Ce fichier ne contient pas d'image.")
    a_du_son = any(s.get("codec_type") == "audio" for s in flux)
    duree = float(info["format"]["duration"])

    images = []
    for t in moments(duree):
        f = sortie / f"image-{len(images):03d}.jpg"
        lancer(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(video),
                "-frames:v", "1", "-vf", "scale=360:-2", str(f)])
        if f.exists():
            images.append((t, f))

    planches = []
    for n in range(0, len(images), PAR_PLANCHE):
        lot = images[n:n + PAR_PLANCHE]
        f = sortie / f"planche-{n // PAR_PLANCHE + 1}.jpg"
        lancer(["ffmpeg", "-y", "-v", "error", "-start_number", str(n),
                "-i", str(sortie / "image-%03d.jpg"), "-frames:v", "1",
                "-vf", f"trim=end_frame={len(lot)},tile=4x3:padding=8:color=white", str(f)])
        planches.append({"fichier": f.name,
                         "moments_s": [t for t, _ in lot],
                         "ordre": "de gauche à droite, puis de haut en bas, 4 par rangée"})
    for _, f in images:
        f.unlink()

    r = lancer(["ffmpeg", "-i", str(video), "-vf", "select='gt(scene,0.3)',showinfo",
                "-an", "-f", "null", "-"])
    plans = [round(float(x), 2) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]

    silences, transcription = [], None
    if a_du_son:
        r = lancer(["ffmpeg", "-i", str(video), "-vn", "-af", "silencedetect=noise=-35dB:d=0.7",
                    "-f", "null", "-"])
        debuts = re.findall(r"silence_start: (-?[\d.]+)", r.stderr)
        fins = re.findall(r"silence_end: ([\d.]+)", r.stderr)
        for i, d in enumerate(debuts):
            fin = float(fins[i]) if i < len(fins) else duree
            silences.append({"debut_s": round(max(0, float(d)), 2), "fin_s": round(fin, 2)})
        if shutil.which("whisper"):
            lancer(["whisper", str(video), "--model", "small", "--output_format", "json",
                    "--output_dir", str(sortie), "--fp16", "False"])
            f = sortie / f"{video.stem}.json"
            if f.exists():
                transcription = [{"debut_s": round(s["start"], 2), "fin_s": round(s["end"], 2),
                                  "texte": s["text"].strip()}
                                 for s in json.loads(f.read_text())["segments"]]
                f.unlink()

    (sortie / "mesures.json").write_text(json.dumps({
        "duree_s": round(duree, 2),
        "format": f"{image['width']}x{image['height']}",
        "son": a_du_son,
        "planches": planches,
        "changements_de_plan_s": plans,
        "silences": silences,
        "transcription": transcription or "absente : demande-la, ou dis que tu n'as pas entendu la voix",
    }, ensure_ascii=False, indent=2))
    print(f"Prêt : {len(planches)} planche(s) et mesures.json dans {sortie}")


if __name__ == "__main__":
    main()
