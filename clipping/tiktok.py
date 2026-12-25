"""TikTok via Buffer (Gio 20/12): ogni video di blox che esce su YouTube esce anche su TikTok, in automatico.

TikTok non approva app "per uso personale", quindi si passa da Buffer (piano gratis: 3 canali, API inclusa).
- la lista e "Chiedi un video a blox", dopo YouTube, chiamano `python -m clipping.tiktok --file ... --titolo ...`: il video va su
  Buffer e viene pubblicato sul canale TikTok scritto in config.yaml (`tiktok_buffer_canale`), subito oppure
  alla stessa ora di YouTube se c'è --ora;
Serve il secret BUFFER_API_KEY. Se TikTok non va, YouTube non ne risente (il passo non blocca il workflow).
"""
from __future__ import annotations

import argparse
import base64
import json
import re
import os
import time
from pathlib import Path
from zoneinfo import ZoneInfo

import subprocess

import requests

from .config import load_config

API = "https://api.buffer.com"
UPLOAD = "https://uploads.buffer.com/uploads"


def canale_scelto(cfg: dict) -> str:
    """Nome (o id) del canale TikTok su Buffer. Vuoto = TikTok spento."""
    return str(cfg.get("tiktok_buffer_canale") or "").strip()


MAX_HASHTAG = 5  # regola di Gio 23/12: su TikTok al massimo 5 hashtag per video (contando anche quelli nel titolo)


def didascalia(titolo: str, tag: list[str]) -> str:
    # #shorts serve solo a YouTube: su TikTok si toglie dal titolo
    titolo = re.sub(r"\s*#shorts\b", "", titolo, flags=re.I).strip()
    nel_titolo = re.findall(r"#\w+", titolo)
    if len(nel_titolo) > MAX_HASHTAG:  # troppi già nel titolo: si tengono i primi 5
        for h in nel_titolo[MAX_HASHTAG:]:
            titolo = titolo.replace(h, "", 1)
        titolo = re.sub(r"\s{2,}", " ", titolo).strip(); nel_titolo = nel_titolo[:MAX_HASHTAG]
    visti = {h.lower() for h in nel_titolo}; extra = []
    for t in tag:
        h = "#" + t.replace(" ", "").replace("#", "")
        if t.strip().lower() == "shorts" or h.lower() in visti or len(h) < 2: continue
        if len(nel_titolo) + len(extra) >= MAX_HASHTAG: break
        visti.add(h.lower()); extra.append(h)
    return f"{titolo} {' '.join(extra)}".strip()[:2200]


def _key() -> str:
    return os.environ["BUFFER_API_KEY"].strip()


def _gql(query: str) -> dict:
    r = requests.post(API, timeout=60, json={"query": query},
                      headers={"Authorization": f"Bearer {_key()}", "Content-Type": "application/json"})
    try:
        j = r.json()
    except ValueError:
        raise RuntimeError(f"Buffer: HTTP {r.status_code} {r.text[:300]}") from None
    if j.get("errors"):
        raise RuntimeError(f"Buffer: {j['errors']}"[:400])
    return j["data"]


def organizzazione() -> str:
    return _gql("query { account { organizations { id } } }")["account"]["organizations"][0]["id"]


def canali(org: str) -> list[dict]:
    q = "query { channels(input: {organizationId: %s}) { id name displayName service } }" % json.dumps(org)
    return _gql(q)["channels"]


def trova_canale(org: str, voluto: str) -> str:
    # confronto tollerante: maiuscole, spazi, @ e punteggiatura non contano ("Story blocks channel" = "@storyblockschannel")
    norm = lambda x: re.sub(r"[^a-z0-9]", "", (x or "").lower())
    v = norm(voluto); trovati = []
    for c in canali(org):
        if (c.get("service") or "").lower() != "tiktok":
            continue
        trovati.append(c.get("displayName") or c.get("name") or c["id"])
        if v in (norm(c["id"]), norm(c.get("name")), norm(c.get("displayName"))):
            return c["id"]
    raise RuntimeError(f"canale TikTok '{voluto}' non trovato su Buffer. Canali TikTok trovati: {trovati}")


def carica_video(org: str, video: Path) -> str:
    meta = ",".join(f"{k} {base64.b64encode(v.encode()).decode()}" for k, v in
                    (("filename", video.name), ("organizationId", org)))
    data = video.read_bytes()
    r = requests.post(UPLOAD, data=data, timeout=900, headers={
        "Authorization": f"Bearer {_key()}", "Tus-Resumable": "1.0.0", "Content-Type": "application/offset+octet-stream",
        "Upload-Length": str(len(data)), "Upload-Metadata": meta})
    if r.status_code != 201:
        raise RuntimeError(f"Buffer upload: HTTP {r.status_code} {r.text[:300]}")
    asset = r.json()["id"]
    attesa = 5
    for _ in range(10):  # aspetta che Buffer abbia elaborato il video
        q = "query { assets(input: {organizationId: %s, ids: [%s]}) { edges { node { id status } } } }" % (
            json.dumps(org), json.dumps(asset))
        stato = _gql(q)["assets"]["edges"][0]["node"]["status"]
        if stato == "ready":
            return asset
        if stato == "failed":
            raise RuntimeError("Buffer non è riuscito a elaborare il video")
        time.sleep(attesa)
        attesa = min(attesa * 2, 60)
    return asset


def con_copertina(video: Path, copertina: Path) -> tuple[Path, int]:
    """TikTok via Buffer non accetta un'immagine di copertina, solo un istante del video (thumbnailOffset).
    Si aggiunge la copertina in fondo per 0,6 s (come Mappamondo e clipping) e si punta lì."""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                               capture_output=True, text=True, check=True).stdout.strip())
    out = video.with_name(video.stem + "_tiktok.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(video), "-loop", "1", "-t", "0.6", "-i", str(copertina),
                    "-f", "lavfi", "-t", "0.6", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex",
                    "[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[v];[1:v]scale=1080:1920:force_original_aspect_ratio=increase,"
                    "crop=1080:1920,setsar=1,fps=30,format=yuv420p[c];[0:a]aresample=48000,aformat=channel_layouts=stereo[a];"
                    "[v][a][c][2:a]concat=n=2:v=1:a=1[ov][oa]", "-map", "[ov]", "-map", "[oa]", "-c:v", "libx264", "-crf", "18",
                    "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    return out, int((dur + 0.3) * 1000)


def pubblica(canale: str, asset: str, testo: str, quando: str | None = None, offset: int = 1500, notifica: bool = False) -> str:
    modo = f"mode: customScheduled, dueAt: {json.dumps(quando)}" if quando else "mode: shareNow"
    # notifica = Buffer NON pubblica: manda una notifica sul telefono e Gio finisce il post nell'app TikTok (es. per aggiungere la canzone)
    tipo = "notification" if notifica else "automatic"
    m = ("mutation { createPost(input: {text: %s, channelId: %s, schedulingType: " + tipo + ", %s, "
         "assets: [{video: {id: %s, metadata: {thumbnailOffset: %d}}}]}) { ... on PostActionSuccess { post { id } } "
         "... on MutationError { message } } }") % (json.dumps(testo), json.dumps(canale), modo, json.dumps(asset), offset)
    d = _gql(m)["createPost"]
    if d.get("message"):
        raise RuntimeError(f"Buffer createPost: {d['message']}")
    return d["post"]["id"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="")
    ap.add_argument("--titolo", default="")
    ap.add_argument("--tag", default="")
    ap.add_argument("--ora", default="")
    ap.add_argument("--copertina", default="", help="immagine di copertina (facoltativa)")
    ap.add_argument("--notifica", action="store_true", help="niente pubblicazione automatica: notifica Buffer e post finito a mano nell'app")
    a = ap.parse_args()
    video = Path(a.file)
    if not video.is_file():
        raise SystemExit(f"Video non trovato: {a.file}")
    cfg = load_config()
    from .carica import _quando
    when = _quando(a.ora, ZoneInfo(cfg["video"].get("fuso_orario", "Europe/Zurich"))) if a.ora.strip() else None
    manda(video, a.titolo, a.tag, when, Path(a.copertina) if a.copertina.strip() else None, a.notifica)


def manda(video: Path, titolo: str, tag: str = "", when=None, copertina: Path | None = None, notifica: bool = False) -> None:
    """Manda il video al canale TikTok su Buffer, subito o all'ora `when` (stessa di YouTube)."""
    voluto = canale_scelto(load_config())
    if not voluto:
        print("TikTok spento: manca tiktok_buffer_canale in config.yaml.")
        return
    if not os.environ.get("BUFFER_API_KEY"):
        print("TikTok spento: manca il secret BUFFER_API_KEY.")
        return
    tags = [t.strip() for t in tag.split(",") if t.strip()]
    offset = 1500
    if copertina and copertina.is_file():
        try:
            video, offset = con_copertina(video, copertina)
        except (OSError, subprocess.CalledProcessError) as e:  # senza ffmpeg si manda il video com'è
            print(f"Copertina TikTok non aggiunta ({e}): uso il fotogramma a 1,5 s")
    org = organizzazione()
    post = pubblica(trova_canale(org, voluto), carica_video(org, video), didascalia(titolo.strip(), tags),
                    when.isoformat() if when else None, offset, notifica)
    print(f"TikTok: '{titolo}' mandato a Buffer (post {post}), " + ("NOTIFICA da finire nell'app" if notifica else (f"esce {when.isoformat()}" if when else "esce subito")))

if __name__ == "__main__":
    main()
