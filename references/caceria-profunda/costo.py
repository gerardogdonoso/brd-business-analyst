# -*- coding: utf-8 -*-
"""costo.py - escribe costo.json para el compone_<bloque>.py de la corrida: tokens por agente (los L, R, X salen de informes.json; los V se pasan
como argumentos V1=... V2=...), y los dos limites al cierre. Uso:
    python costo.py V1=331000 V2=... V3=... V4=... limite5=25%% semanal=33%%"""
import io, json, os, sys
SP = os.path.dirname(os.path.abspath(__file__))
INF = json.load(io.open(os.path.join(SP, "informes.json"), encoding="utf-8"))
tok = {k: v["tokens"] for k, v in INF.items()}
args = dict(a.split("=", 1) for a in sys.argv[1:])
for k, v in args.items():
    if k.startswith("V"):
        tok[k] = int(v)
costo = {"tokens": tok, "limite5_fin": args.get("limite5", "?"), "semanal_fin": args.get("semanal", "?"),
         "comparacion_0310": "336 de 1.748 (19,2%) en lotes rápidos y 448 (25,6%) a media atención"}
json.dump(costo, io.open(os.path.join(SP, "costo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("tokens:", sum(tok.values()), "| agentes:", sorted(tok))
