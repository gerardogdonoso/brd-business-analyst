# -*- coding: utf-8 -*-
"""anota.py LENTE 'rapido' 'media' 'no_leida' tokens llamadas ms hallazgos [nota]
Copia a informes.json lo que declara el informe de un lector (la sesion principal lo transcribe a mano).
Listas separadas por coma; '-' = vacia. Ej.: python anota.py R4 14 3,6,7,9,11,13 - 560148 116 1578714 5"""
import io, json, os, sys
SP = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(SP, "informes.json")
INF = json.load(io.open(f, encoding="utf-8")) if os.path.exists(f) else {}
def lista(s, num=True):
    if s in ("-", ""):
        return []
    return [int(x) if num else x for x in s.split(",")]
L = sys.argv[1]
INF[L] = {"rapido": lista(sys.argv[2]), "media": lista(sys.argv[3]), "no_leida": lista(sys.argv[4], num=False),
          "tokens": int(sys.argv[5]), "llamadas": int(sys.argv[6]), "ms": int(sys.argv[7]), "hallazgos": int(sys.argv[8])}
if len(sys.argv) > 9:
    INF[L]["nota"] = sys.argv[9]
json.dump(INF, io.open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
tot = sum(v["tokens"] for v in INF.values())
print("anotado %s; lentes en informes.json: %s; tokens sumados: %d" % (L, ", ".join(sorted(INF)), tot))
