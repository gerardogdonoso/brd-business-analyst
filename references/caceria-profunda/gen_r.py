# -*- coding: utf-8 -*-
"""gen_r.py - escribe encargo_R1..Rn.md desde encargo_R.md con {L} y {N} de cada paquete de paquetes_r.json."""
import io, json, os
SP = os.path.dirname(os.path.abspath(__file__))
base = io.open(os.path.join(SP, "encargo_R.md"), encoding="utf-8").read()
P = json.load(io.open(os.path.join(SP, "paquetes_r.json"), encoding="utf-8"))
for p in P["paquetes"]:
    t = base.replace("{L}", p["lente"]).replace("{N}", str(p["n"]))
    io.open(os.path.join(SP, "encargo_%s.md" % p["lente"]), "w", encoding="utf-8").write(t)
    print(p["lente"], p["n"], "entradas ->", "encargo_%s.md" % p["lente"], len(t), "caracteres; llaves sin llenar:", t.count("{L}") + t.count("{N}"))
