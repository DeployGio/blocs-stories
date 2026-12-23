"""Legge da Buffer lo stato dei post TikTok indicati in da-caricare/stato-tiktok.json ({"post": ["id1", ...]}).
SOLO LETTURA: non crea, non cambia e non cancella niente. Stampa stato, errore e link di ogni post."""
import json

from clipping.tiktok import _gql


def campi(tipo: str) -> list[dict]:
    t = _gql('query { __type(name: %s) { fields { name type { kind name ofType { kind name ofType { kind name } } } } } }' % json.dumps(tipo))["__type"]
    return (t or {}).get("fields") or []


def base(tp: dict) -> tuple[str, str]:
    while tp.get("ofType"): tp = tp["ofType"] if tp["kind"] in ("NON_NULL", "LIST") else tp
    return tp["kind"], tp["name"]


def selezione(tipo: str, prof: int = 0) -> str:
    out = []
    for f in campi(tipo):
        k, n = base(f["type"])
        if f["name"].startswith("metrics"): continue  # serve un permesso (insights) che la chiave non ha
        if k in ("SCALAR", "ENUM"): out.append(f["name"])
        elif k == "OBJECT" and prof == 0 and f["name"] in ("error", "errors"):
            s = selezione(n, 1)
            if s: out.append(f"{f['name']} {{ {s} }}")
    return " ".join(out)


def main() -> None:
    sel = selezione("Post")
    print("campi letti:", sel)
    for pid in json.load(open("da-caricare/stato-tiktok.json"))["post"]:
        try:
            print(pid, json.dumps(_gql('query { post(input: {id: %s}) { %s } }' % (json.dumps(pid), sel)), ensure_ascii=False))
        except Exception as e:  # noqa: BLE001
            print(pid, "ERRORE lettura:", e)


if __name__ == "__main__":
    main()
