"""Arma el simulador (un solo archivo HTML que funciona sin internet) con los datos SIMULADOS de ./datos.

Uso:  python3 generar_simulador.py [--salida archivo.html] [--localidades datos/localidades.csv] [--evento-inicial K52.1]

Los datos reales de ASSE NO se cargan con este script: se cargan dentro del propio simulador
(panel «Cargar los datos de ASSE»), que los procesa en la computadora sin subirlos a internet.
"""
import argparse, csv, datetime, io, json, os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQUI, "datos")
p = argparse.ArgumentParser()
p.add_argument("--salida", default=os.path.join(AQUI, "simulador_agua_salud_SIMULADO.html"))
p.add_argument("--localidades", default=os.path.join(D, "localidades.csv"))
p.add_argument("--evento-inicial", default="K52.1")
a = p.parse_args()

COD = re.compile(r"\b([A-Za-z])(\d{2})(?:\.?([0-9A-Za-z]))?\b")


def cod(v):
    v = (v or "").strip()
    if not v:
        return ""
    m = COD.search(v)
    return (m.group(1) + m.group(2) + (m.group(3) or "")).upper() if m else "?"


def cods(v):
    return " ".join((m.group(1) + m.group(2) + (m.group(3) or "")).upper() for m in COD.finditer(v or ""))


def iso(v):
    v = (v or "").strip()
    if not v:
        return ""
    d, m, y = v.split("/")
    return "%s-%s-%s" % (y, m.zfill(2), d.zfill(2))


ids = {}


def uid(v):
    if not v:
        return ""
    ids.setdefault(v, len(ids) + 1)
    return ids[v]


def leer(r):
    with open(r, encoding="utf-8-sig") as f:
        t = f.read().strip()
    if "</script" in t.lower():
        raise SystemExit("Texto no permitido en " + r)
    return t


def texto(cab, filas):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(cab)
    w.writerows(filas)
    return out.getvalue().strip()


cons = [[uid(r["id_usuario"]), iso(r["fecha_consulta"]), r["edad"], r["sexo"], r["localidad"],
         "U" if r["tipo_consulta"].lower().startswith("urg") else "NU", cod(r["motivo_consulta"]), cod(r["diagnostico_principal"])]
        for r in csv.DictReader(open(os.path.join(D, "consultas_SIMULADO.csv"), encoding="utf-8"))]
egr = [[uid(r["id_usuario"]), iso(r["fecha_ingreso"]), iso(r["fecha_egreso"]), r["edad"], r["sexo"], r["localidad"],
        cod(r["diagnostico_principal"]), cods(r["diagnosticos_secundarios"]), r["condicion_egreso"].strip().lower()]
       for r in csv.DictReader(open(os.path.join(D, "egresos_SIMULADO.csv"), encoding="utf-8"))]
usu = {}
for r in csv.DictReader(open(os.path.join(D, "usuarios_SIMULADO.csv"), encoding="utf-8")):
    usu.setdefault((r["localidad"], r["anio"], r["sexo"], r["edad"]), [0] * 12)[int(r["mes"]) - 1] = int(r["usuarios"])
mon = [[r["localidad"], iso(r["fecha_muestra"]), r["contaminante"], 1 if r["resultado"].lower().startswith("fuera") else 0]
       for r in csv.DictReader(open(os.path.join(D, "monitoreo_OSE_SIMULADO.csv"), encoding="utf-8"))]
usu_filas = [[k[0], k[1], k[2], k[3], " ".join(map(str, v))] for k, v in usu.items()]

meta = {"simulado": True, "fecha": datetime.date.today().isoformat(), "fuente": "simulación", "evento_inicial": a.evento_inicial}
reemplazos = {
    "__GEOMETRIA__": leer(os.path.join(AQUI, "plantilla", "departamentos_uy.json")),
    "__EVENTOS_CSV__": leer(os.path.join(D, "eventos.csv")),
    "__LOCALIDADES_CSV__": leer(a.localidades),
    "__CONSULTAS_CSV__": texto(["u", "fecha", "edad", "sexo", "localidad", "tipo", "motivo", "dx"], cons),
    "__EGRESOS_CSV__": texto(["u", "ingreso", "egreso", "edad", "sexo", "localidad", "dx", "sec", "cond"], egr),
    "__MONITOREO_CSV__": texto(["localidad", "fecha", "contaminante", "fuera"], mon),
    "__USUARIOS_CSV__": texto(["localidad", "anio", "sexo", "edad", "usuarios"], usu_filas),
    "__META__": json.dumps(meta, ensure_ascii=False),
}
lineas = []
for l in open(os.path.join(AQUI, "plantilla", "plantilla_simulador.html"), encoding="utf-8").read().split("\n"):
    lineas.append(reemplazos.get(l.strip(), l))
open(a.salida, "w", encoding="utf-8").write("\n".join(lineas))
print("Listo:", a.salida, round(os.path.getsize(a.salida) / 1e6, 1), "MB")
