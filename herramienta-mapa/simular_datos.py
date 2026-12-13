"""Genera datos SIMULADOS (ficticios) con la forma esperada del pedido a ASSE.
Nada de esto sale de datos reales. Sirve solo para probar el mapa.
Variables tomadas de la matriz de solicitud a ASSE (borrador 26/11) y de las
minutas del grupo (5/11, 13/11, 26/11 y 11/12):
  - localidad de residencia y departamento (y, como alternativa, unidad ejecutora)
  - año y mes (estacionalidad), período de 10 años
  - grupo de edad (0-4, 5-14, 15-64, 65+) y sexo
  - registro: consulta de policlínica (HCEA), consulta de urgencia/emergencia (GEO) y egreso
  - n con el código CIE-10 específico y n adicional con códigos ampliados y de síntomas
  - denominador: usuarios ASSE por área, año, sexo y edad
Uso: python3 simular_datos.py   (escribe en ./datos/)
"""
import csv, math, os, random

random.seed(18122026)
AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, "datos")
os.makedirs(DATOS, exist_ok=True)

# Catálogo de eventos: tomado de la matriz de solicitud a ASSE (borrador 26/11).
# tasa_base = eventos ficticios por 10.000 usuarios por año (solo para simular).
EVENTOS = [
    # clave, contaminante, evento, fase, cie10, ampliados, tipo_conteo, tasa_base, registro (columna «Registro» de la matriz)
    ("A09", "Cianotoxinas", "Gastroenteritis aguda", "Aguda", "A09", "A08; K52.1; K52.9; R10; R11; R19.7", "registros", 150, "consulta y egreso"),
    ("K71", "Cianotoxinas", "Hepatitis tóxica / daño hepático", "Aguda", "K71; K72.0", "K75.9; R74.0; B19", "registros", 0.8, "consulta y egreso"),
    ("L23_CIA", "Cianotoxinas", "Dermatitis / irritación de piel y mucosas", "Aguda", "L23–L25; L50", "L24; H10; R21", "registros", 20, "consulta"),
    ("T65.8", "Cianotoxinas", "Efectos tóxicos de sustancia", "Aguda", "T65.8", "T62.8; T65.9", "registros", 0.6, "consulta y egreso"),
    ("C22.0", "Cianotoxinas", "Carcinoma hepatocelular", "Crónica", "C22.0", "C22.9", "personas", 0.3, "egreso"),
    ("T60", "Agrotóxicos / plaguicidas", "Intoxicación aguda por plaguicidas", "Aguda", "T60.0–T60.9", "X48; R29; G25", "registros", 1.2, "consulta y egreso"),
    ("L23_AGR", "Agrotóxicos / plaguicidas", "Dermatitis de contacto", "Aguda", "L23–L25", "L24", "registros", 12, "consulta"),
    ("N18", "Agrotóxicos / plaguicidas", "Enfermedad renal crónica", "Crónica", "N18", "N18.5; N18.6; N18.9; N19", "personas", 15, "consulta y egreso"),
    ("C82-C86", "Agrotóxicos / plaguicidas", "Linfoma no Hodgkin", "Crónica", "C82–C86", "C85.9", "personas", 1.2, "egreso"),
    ("C92", "Agrotóxicos / plaguicidas", "Leucemia mieloide", "Crónica", "C92", "C92.0; C95", "personas", 0.6, "egreso"),
    ("G20", "Agrotóxicos / plaguicidas", "Enfermedad de Parkinson", "Crónica", "G20", "G21; G25.9", "personas", 3, "consulta y egreso"),
    ("E03", "Agrotóxicos / plaguicidas", "Hipotiroidismo", "Crónica", "E03", "E03.9", "personas", 40, "consulta"),
    ("P07", "Agrotóxicos / plaguicidas", "Prematuridad / bajo peso al nacer", "Perinatal", "P07", "O60; P05", "registros", 8, "egreso"),
    ("Q00-Q99", "Agrotóxicos / plaguicidas", "Malformaciones congénitas", "Perinatal", "Q00–Q99", "", "registros", 5, "egreso"),
    ("A00-A09", "Contaminación fecal / microbiológica", "Gastroenteritis infecciosa", "Aguda", "A00–A09", "R19.7; K52.9", "registros", 160, "consulta y egreso"),
    ("D59.3", "Contaminación fecal / microbiológica", "Síndrome urémico hemolítico", "Aguda / secuela", "D59.3", "N17; M31.1", "registros", 0.15, "egreso"),
    ("B15", "Contaminación fecal / microbiológica", "Hepatitis A", "Aguda", "B15", "B15.9; R17", "registros", 0.6, "consulta y egreso"),
    ("G61.0", "Contaminación fecal / microbiológica", "Síndrome de Guillain-Barré", "Secuela", "G61.0", "G61.9", "registros", 0.2, "egreso"),
    ("C67", "Trihalometanos", "Cáncer de vejiga", "Crónica", "C67", "", "personas", 1.0, "egreso"),
    ("C18-C21", "Trihalometanos", "Cáncer colorrectal", "Crónica", "C18–C21", "", "personas", 4, "egreso"),
    ("D74", "Nitratos", "Metahemoglobinemia (lactantes)", "Aguda", "D74", "D74.8; D74.9", "registros", 0.08, "consulta y egreso"),
    ("T57.0", "Arsénico", "Intoxicación / efectos tóxicos", "Aguda/crónica", "T57.0", "L85; C44", "registros", 0.05, "consulta y egreso"),
    ("T56.0", "Plomo", "Intoxicación por plomo", "Aguda/crónica", "T56.0", "Z77.0", "registros", 0.05, "consulta y egreso"),
    ("I10", "Sodio / cloruros", "Hipertensión arterial", "Crónica", "I10", "I11–I13", "personas", 120, "consulta y egreso"),
]

# Población ficticia aproximada por departamento (orden de magnitud, no oficial).
DEPTOS = {
    "Artigas": 73000, "Canelones": 600000, "Cerro Largo": 85000, "Colonia": 130000,
    "Durazno": 58000, "Flores": 26000, "Florida": 68000, "Lavalleja": 59000,
    "Maldonado": 200000, "Montevideo": 1300000, "Paysandú": 115000, "Río Negro": 56000,
    "Rivera": 105000, "Rocha": 70000, "Salto": 133000, "San José": 110000,
    "Soriano": 83000, "Tacuarembó": 92000, "Treinta y Tres": 49000,
}

# Localidades: las 10 de la relatoría del 13/11 y la planilla «Localidades con problemas».
# Estado: 7 seleccionadas y 3 en duda (correo de Anahí, 23/11).
# Coordenadas: Natural Earth (dominio público) cuando existe; si no, aproximadas.
# contaminantes: grupos de la matriz con problema señalado en la localidad (separados por «;»).
LOCALIDADES = [
    # nombre, departamento, estado, lat, lon, fuente_coord, poblacion_ficticia, contaminantes, problemas_senalados
    ("Guichón", "Paysandú", "seleccionada", -32.355, -57.199, "aproximada", 5000,
     "Cianotoxinas; Agrotóxicos / plaguicidas",
     "Agua potable: cianobacterias neurotóxicas y hepatotóxicas (Ao. Guayabos Chico). Agua de recreo: agrotóxicos. Fumigación. Exposición laboral."),
    ("Bella Unión", "Artigas", "seleccionada", -30.2596, -57.6000, "Natural Earth", 13000,
     "Cianotoxinas",
     "Agua potable: cianobacterias. Cultivos de caña de azúcar y tabaco. Adolescentes que trabajan."),
    ("José Batlle y Ordóñez", "Lavalleja", "seleccionada", -33.4700, -55.1200, "Natural Earth", 2200,
     "Cianotoxinas",
     "Agua potable: cianobacterias."),
    ("Villa Serrana", "Lavalleja", "seleccionada", -34.317, -54.983, "aproximada", 300,
     "Contaminación fecal / microbiológica",
     "Agua potable: contaminación fecal. No se bañan en el embalse (usan piscina)."),
    ("Lascano", "Rocha", "seleccionada", -33.6696, -54.2000, "Natural Earth", 7600,
     "Cianotoxinas; Agrotóxicos / plaguicidas; Contaminación fecal / microbiológica",
     "Agua potable: cianobacterias, agrotóxicos y contaminación fecal. Fumigación y molinos. Exposición laboral. Se mencionaron linfomas."),
    ("18 de Julio", "Rocha", "seleccionada", -33.683, -53.550, "aproximada", 1000,
     "Agrotóxicos / plaguicidas",
     "Agua potable: agrotóxicos (glifosato, campamento). Recreo: arroyo San Miguel. Fumigación."),
    ("Carmelo", "Colonia", "seleccionada", -33.9896, -58.3000, "Natural Earth", 18000,
     "Cianotoxinas; Contaminación fecal / microbiológica",
     "Agua potable y de recreo: cianobacterias. Agua de recreo: contaminación fecal."),
    ("Rivera", "Rivera", "en duda", -30.8996, -55.5600, "Natural Earth", 65000,
     "Cianotoxinas",
     "Agua potable: cianobacterias (Ao. Cuñapirú)."),
    ("Mercedes", "Soriano", "en duda", -33.2595, -58.0300, "Natural Earth", 42000,
     "Cianotoxinas",
     "Cianobacterias (predominio de Chroococales)."),
    ("Dolores", "Soriano", "en duda", -33.530, -58.215, "aproximada", 17000,
     "Cianotoxinas",
     "Cianobacterias (predominio de Chroococales)."),
]

ANIOS = list(range(2015, 2025))  # 10 años (minuta 5/11); el período del pedido sigue abierto
MESES = list(range(1, 13))
SEXOS = ["F", "M"]
EDADES = ["0-4", "5-14", "15-64", "65+"]
PESO_EDAD_POB = {"0-4": 0.06, "5-14": 0.13, "15-64": 0.63, "65+": 0.18}
ESTACIONALES = {"A09", "A00-A09", "B15", "D59.3", "L23_CIA"}
F_MES = {1: 1.6, 2: 1.6, 3: 1.3, 4: 1.0, 5: 0.8, 6: 0.6, 7: 0.6, 8: 0.6, 9: 0.8, 10: 1.0, 11: 1.2, 12: 1.5}


def peso_edad_evento(fase, clave):
    if fase == "Perinatal" or clave == "D74":
        return {"0-4": 1.0, "5-14": 0, "15-64": 0, "65+": 0}
    if clave in ("A09", "A00-A09", "D59.3"):
        return {"0-4": 3.0, "5-14": 1.5, "15-64": 0.8, "65+": 1.0}
    if fase == "Crónica":
        return {"0-4": 0.02, "5-14": 0.05, "15-64": 0.8, "65+": 4.0}
    return {"0-4": 1.0, "5-14": 1.0, "15-64": 1.0, "65+": 1.0}


def reparto_registro(ev):
    """Fracción de los casos por tipo de registro (ficticio)."""
    fase, reg = ev[3], ev[8]
    cronica = fase == "Crónica"
    out = {}
    if "consulta" in reg:
        out["policlinica"] = 0.85 if cronica else 0.40
        out["urgencia"] = 0.10 if cronica else 0.55
    if "egreso" in reg:
        out["egreso"] = 0.25 if "consulta" in reg else 1.0
        if "consulta" in reg and not cronica:
            out["egreso"] = 0.06
    return out


def frac_ampliado(ev):
    return 0.0 if not ev[5] else random.uniform(0.15, 0.45)


def poisson(lam):
    if lam <= 0:
        return 0
    if lam > 50:
        return max(0, int(round(random.gauss(lam, math.sqrt(lam)))))
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= random.random()
        if p <= L:
            return k
        k += 1


def repartir_meses(n, estacional):
    if n == 0:
        return {}
    pesos = [F_MES[m] if estacional else 1.0 for m in MESES]
    tot = sum(pesos)
    out = {}
    for _ in range(n):
        r, acc = random.random() * tot, 0
        for m, p in zip(MESES, pesos):
            acc += p
            if r <= acc:
                out[m] = out.get(m, 0) + 1
                break
    return out


def usuarios_area(pob, prop):
    out = {}
    base = pob * prop
    for a in ANIOS:
        f_anio = 1 + 0.01 * (a - 2020) + random.uniform(-0.01, 0.01)
        for s in SEXOS:
            for e in EDADES:
                out[(a, s, e)] = max(1, int(round(base * f_anio * 0.5 * PESO_EDAD_POB[e])))
    return out


anual, mensual, usuarios = [], {}, []
areas = [("departamento", d, d, pob, random.uniform(0.30, 0.50)) for d, pob in DEPTOS.items()]
areas += [("localidad", l[0], l[1], l[6], random.uniform(0.50, 0.75)) for l in LOCALIDADES]

for nivel, area, depto, pob, prop in areas:
    usu = usuarios_area(pob, prop)
    for (a, s, e), u in sorted(usu.items()):
        usuarios.append([nivel, area, depto, a, s, e, u])
    riesgo_area = random.uniform(0.6, 1.5)  # variación aleatoria, sin patrón buscado
    for ev in EVENTOS:
        clave, fase, tasa = ev[0], ev[3], ev[7]
        pe = peso_edad_evento(fase, clave)
        norm = sum(PESO_EDAD_POB[e] * pe[e] for e in EDADES)
        fa = frac_ampliado(ev)
        for registro, fr in reparto_registro(ev).items():
            for a in ANIOS:
                for s in SEXOS:
                    f_sexo = 0.9 if s == "F" else 1.0
                    if clave == "E03":
                        f_sexo = 1.7 if s == "F" else 0.3
                    for e in EDADES:
                        u = usu[(a, s, e)]
                        lam = tasa / 10000 * u * riesgo_area * f_sexo * pe[e] / norm * fr
                        if nivel == "localidad":
                            f_ue = random.uniform(0.55, 1.0)
                        elif area == "Montevideo":
                            f_ue = 1.15
                        else:
                            f_ue = random.uniform(0.85, 1.05)
                        for crit, f in (("residencia", 1.0), ("unidad_ejecutora", f_ue)):
                            n_esp = poisson(lam * f)
                            n_amp = poisson(lam * f * fa)
                            if n_esp or n_amp:
                                anual.append([crit, nivel, area, depto, a, s, e, clave, registro, n_esp, n_amp])
                            if crit == "residencia":
                                for m, k in repartir_meses(n_esp, clave in ESTACIONALES).items():
                                    key = (nivel, area, depto, a, m, clave, registro)
                                    mensual.setdefault(key, [0, 0])[0] += k
                                for m, k in repartir_meses(n_amp, clave in ESTACIONALES).items():
                                    key = (nivel, area, depto, a, m, clave, registro)
                                    mensual.setdefault(key, [0, 0])[1] += k


def escribir(nombre, cab, filas):
    with open(os.path.join(DATOS, nombre), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(filas)

escribir("anual_SIMULADO.csv",
         ["criterio", "nivel", "area", "departamento", "anio", "sexo", "edad", "evento", "registro", "n_especifico", "n_ampliado"], anual)
escribir("mensual_SIMULADO.csv",
         ["criterio", "nivel", "area", "departamento", "anio", "mes", "evento", "registro", "n_especifico", "n_ampliado"],
         [["residencia", k[0], k[1], k[2], k[3], k[4], k[5], k[6], v[0], v[1]] for k, v in sorted(mensual.items())])
escribir("usuarios_SIMULADO.csv", ["nivel", "area", "departamento", "anio", "sexo", "edad", "usuarios_asse"], usuarios)
escribir("eventos.csv", ["evento", "contaminante", "nombre", "fase", "cie10", "cie10_ampliados", "tipo_conteo", "registro"],
         [ev[:7] + (ev[8],) for ev in EVENTOS])
escribir("localidades.csv", ["localidad", "departamento", "estado", "lat", "lon", "fuente_coordenada", "contaminantes", "problemas_senalados"],
         [l[:6] + l[7:] for l in LOCALIDADES])

print(len(anual), "filas anuales,", len(mensual), "filas mensuales,", len(usuarios), "filas de usuarios")
