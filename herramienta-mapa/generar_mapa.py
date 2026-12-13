"""Arma el mapa interactivo (un solo archivo HTML, funciona sin internet).
Uso:
  python3 generar_mapa.py                     # datos simulados de ./datos
  python3 generar_mapa.py --anual datos/anual_ASSE.csv --mensual datos/mensual_ASSE.csv \
      --usuarios datos/usuarios_ASSE.csv --reales --salida mapa_agua_salud.html
"""
import argparse, csv, datetime, io, json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQUI, "datos")
p = argparse.ArgumentParser()
p.add_argument("--anual", default=os.path.join(D, "anual_SIMULADO.csv"))
p.add_argument("--mensual", default=os.path.join(D, "mensual_SIMULADO.csv"), help="opcional: '' si no hay datos por mes")
p.add_argument("--usuarios", default=os.path.join(D, "usuarios_SIMULADO.csv"),
               help="denominador: usuarios ASSE (columna usuarios_asse) o población del censo (columna poblacion)")
p.add_argument("--eventos", default=os.path.join(D, "eventos.csv"))
p.add_argument("--localidades", default=os.path.join(D, "localidades.csv"))
p.add_argument("--salida", default=os.path.join(AQUI, "mapa_agua_salud_SIMULADO.html"))
p.add_argument("--reales", action="store_true", help="quita el aviso de datos simulados")
p.add_argument("--fuente", default="ASSE")
p.add_argument("--evento-inicial", default="E03")
a = p.parse_args()

COLS = {
    "anual": ["criterio", "nivel", "area", "anio", "fecha", "sexo", "edad", "evento", "registro", "n_especifico", "n_ampliado"],
    "mensual": ["criterio", "nivel", "area", "anio", "mes", "evento", "registro", "n_especifico", "n_ampliado"],
    "usuarios": ["nivel", "area", "anio", "sexo", "edad", "usuarios_asse"],
    "poblacion": ["nivel", "area", "anio", "sexo", "edad", "poblacion"],
}
OPCIONAL = {"n_ampliado", "registro", "fecha"}


def leer(r):
    with open(r, encoding="utf-8-sig") as f:
        t = f.read().strip()
    if "</script" in t.lower():
        raise SystemExit("El archivo " + r + " contiene texto no permitido")
    return t


def tabla(r, tipo):
    """Lee el CSV, revisa columnas y deja solo las que usa el mapa (achica el HTML)."""
    if not r:
        return ",".join(COLS[tipo])
    with open(r, encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        cab = {c.strip().lower(): c for c in lector.fieldnames}
        if "n_especifico" not in cab and "n" in cab:
            cab["n_especifico"] = cab["n"]
        if tipo == "usuarios" and "usuarios_asse" not in cab and "poblacion" in cab:
            tipo = "poblacion"   # población del censo como denominador
        opc = OPCIONAL | ({"anio"} if tipo == "poblacion" or (tipo == "anual" and "fecha" in cab) else set())
        faltan = [c for c in COLS[tipo] if c not in cab and c not in opc]
        if faltan:
            raise SystemExit("Faltan columnas en " + r + ": " + ", ".join(faltan))
        out = io.StringIO()
        w = csv.writer(out, lineterminator="\n")
        w.writerow(COLS[tipo])
        for fila in lector:
            w.writerow([fila.get(cab[c], "") if c in cab else "" for c in COLS[tipo]])
    t = out.getvalue().strip()
    if "</script" in t.lower():
        raise SystemExit("El archivo " + r + " contiene texto no permitido")
    return t


# Con los datos simulados (que vienen por año) el mapa reparte los casos en días para probar el período por fecha.
meta = {"simulado": not a.reales, "dias_simulados": not a.reales, "fecha": datetime.date.today().isoformat(),
        "fuente": a.fuente, "evento_inicial": a.evento_inicial}
lineas = []
for l in open(os.path.join(AQUI, "plantilla", "plantilla_mapa.html"), encoding="utf-8").read().split("\n"):
    s = l.strip()
    if s == "__GEOMETRIA__": l = leer(os.path.join(AQUI, "plantilla", "departamentos_uy.json"))
    elif s == "__EVENTOS_CSV__": l = leer(a.eventos)
    elif s == "__LOCALIDADES_CSV__": l = leer(a.localidades)
    elif s == "__ANUAL_CSV__": l = tabla(a.anual, "anual")
    elif s == "__MENSUAL_CSV__": l = tabla(a.mensual, "mensual")
    elif s == "__USUARIOS_CSV__": l = tabla(a.usuarios, "usuarios")
    elif s == "__META__": l = json.dumps(meta, ensure_ascii=False)
    lineas.append(l)
open(a.salida, "w", encoding="utf-8").write("\n".join(lineas))
print("Listo:", a.salida, round(os.path.getsize(a.salida) / 1e6, 1), "MB")
