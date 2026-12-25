"""Disegni dei personaggi con l'IA di immagini di Google (Gemini, Gio 25/12).
Legge una richiesta JSON: {"modello": "...", "stile": "...", "immagini": [{"nome": "luffy_fronte", "testo": "...", "rif": ["percorso.png"]}]}
Salva PNG trasparenti in <cartella>/<nome>.png (sfondo verde tolto). Limite di immagini per esecuzione: MAX (default 12).
"""
import base64, json, os, sys, time, urllib.request
from pathlib import Path

API = "https://generativelanguage.googleapis.com/v1/models/{m}:generateContent"


def chiedi(modello: str, testo: str, rif: list[Path]) -> bytes:
    parts = [{"text": testo}] + [{"inline_data": {"mime_type": "image/png", "data": base64.b64encode(p.read_bytes()).decode()}} for p in rif]
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["TEXT", "IMAGE"], "responseFormat": {"image": {"aspectRatio": "9:16"}}}}
    req = urllib.request.Request(API.format(m=modello), data=json.dumps(body).encode(), method="POST",
                                 headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    for p in d.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        dat = p.get("inline_data") or p.get("inlineData")
        if dat and not p.get("thought"):
            return base64.b64decode(dat["data"])
    raise RuntimeError("nessuna immagine nella risposta: " + json.dumps(d)[:600])


def togli_verde(png: Path) -> None:
    from PIL import Image
    im = Image.open(png).convert("RGBA"); px = im.load(); w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if g > 120 and g > r * 1.35 and g > b * 1.35:  # sfondo verde puro -> trasparente
                px[x, y] = (r, g, b, 0)
            elif g > r and g > b and g - max(r, b) > 40:  # bordo verdino -> togli il verde
                px[x, y] = (r, max(r, b), b, a)
    im.save(png)


def main() -> None:
    req = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    mx = int(os.environ.get("MAX", "12")); modello = req.get("modello", "gemini-3.1-flash-image"); stile = req.get("stile", "")
    fatte = 0
    for im in req["immagini"]:
        dest = out / f"{im['nome']}.png"
        if dest.exists() and not im.get("rifai"):
            print("già fatta:", dest); continue
        if fatte >= mx:
            print(f"LIMITE di {mx} immagini raggiunto: mi fermo"); break
        testo = (stile + "\n" + im["testo"] + "\nSfondo verde pieno #00ff00 uniforme, nessuna ombra sullo sfondo.").strip()
        rif = [Path(r) if Path(r).is_absolute() else out / r for r in im.get("rif", [])]
        for tent in range(3):
            try:
                dest.write_bytes(chiedi(modello, testo, rif)); break
            except Exception as e:  # noqa: BLE001
                print("errore", im["nome"], e); time.sleep(10 * (tent + 1))
        if dest.exists():
            togli_verde(dest); fatte += 1; print("fatta:", dest)
    print("immagini generate:", fatte)


if __name__ == "__main__":
    main()
