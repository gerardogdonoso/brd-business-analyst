# -*- coding: utf-8 -*-
"""entero.py - elemento_entero(BRD, id): lo mismo que comun.elemento, pero para una nota NT en cita en bloque suma las
lineas de continuacion que empiezan con '>' (07-10-2026: NT-001 sigue en 16 lineas y comun.elemento devuelve solo la primera)."""
import re, sys, os
sys.path.insert(0, r"C:\Users\User\Projects\agentesIA\tools")
import comun

_LINEAS = {}

def elemento_entero(BRD, eid):
    t = comun.elemento(BRD, eid)
    if not t or not eid.startswith("NT-"):
        return t
    if id(BRD) not in _LINEAS:
        _LINEAS[id(BRD)] = BRD.split("\n")
    L = _LINEAS[id(BRD)]
    for k, ln in enumerate(L):
        if re.match(r"^>\s*\[%s\]" % re.escape(eid), ln):
            extra = []
            j = k + 1
            while j < len(L) and L[j].startswith(">") and not re.match(r"^>\s*\[NT-\d{3,4}\]", L[j]):
                extra.append(L[j].rstrip("\r")); j += 1
            return t + ("\n" + "\n".join(extra) if extra else "")
    return t
