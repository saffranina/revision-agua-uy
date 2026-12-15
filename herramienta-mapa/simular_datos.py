"""Genera datos SIMULADOS (ficticios) con la forma exacta del pedido a ASSE (Pedido_ASSE_AYS, 14/12/2026).
Nada de esto sale de datos reales. Sirve solo para mostrar qué se vería si ASSE entrega lo pedido.

Lo que se simula (una fila por registro, como en el anexo técnico del pedido):
  - consultas ambulatorias urgentes (GEO) y no urgentes (HCEA): usuario seudonimizado, fecha, edad simple,
    sexo, departamento y localidad, tipo de consulta, establecimiento, motivo y diagnóstico;
  - egresos hospitalarios: usuario, fechas de ingreso y egreso, edad, sexo, localidad, establecimiento,
    diagnóstico principal, diagnósticos secundarios y condición al egreso;
  - población usuaria de ASSE por año, mes, localidad, sexo y edad simple (denominador).
Solo las 7 localidades del pedido, por localidad. Período de prueba: 2015 a 2024
(el período del pedido todavía no está definido).
Uso: python3 simular_datos.py   (escribe en ./datos/)
"""
import csv, datetime, math, os, random

random.seed(14122026)
AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, "datos")
os.makedirs(DATOS, exist_ok=True)

ANIOS = list(range(2015, 2025))
INI, FIN = datetime.date(2015, 1, 1), datetime.date(2024, 12, 31)
DIAS = (FIN - INI).days + 1

# ---------------------------------------------------------------------------------------------
# Eventos y códigos CIE-10, tal como figuran en el pedido (principales; complementarios).
# Parámetros FICTICIOS para simular: personas nuevas por 10.000 usuarios por año, registros por
# persona, reparto entre consulta no urgente / urgente / egreso, fracción codificada solo con un
# código complementario, letalidad hospitalaria y estadía media (días).
# ---------------------------------------------------------------------------------------------
EVENTOS = [
    # clave, contaminante, nombre, fase, principales, complementarios, conteo, tasa, reg/persona, (NU, U, E), frac_comp, letalidad, estadía
    ("K52.1", "Cianotoxinas", "Gastroenteritis aguda", "Aguda", "K52.1", "A09; A08; K52.9; R10; R11", "episodios", 25, 1.2, (0.45, 0.50, 0.05), 0.75, 0.002, 2),
    ("K71", "Cianotoxinas", "Hepatitis tóxica / daño hepático", "Aguda", "K71; K72.0", "K75.9; R74.0; B19", "episodios", 1.0, 1.5, (0.40, 0.30, 0.30), 0.55, 0.04, 6),
    ("L23_CIA", "Cianotoxinas", "Dermatitis / irritación de piel y mucosas", "Aguda", "L23; L24; L25; L50", "H10; R21", "episodios", 30, 1.3, (0.60, 0.39, 0.01), 0.40, 0, 2),
    ("T65.8", "Cianotoxinas", "Efectos tóxicos de sustancias", "Aguda", "T65.8", "T62.8; T65.9", "episodios", 0.8, 1.1, (0.20, 0.65, 0.15), 0.40, 0.01, 3),
    ("C22.0", "Cianotoxinas", "Carcinoma hepatocelular", "Crónica", "C22.0", "C22.9", "personas", 0.4, 4.0, (0.55, 0.10, 0.35), 0.30, 0.15, 9),
    ("T60", "Plaguicidas", "Intoxicación aguda por plaguicidas", "Aguda", "T60", "X48; R29; G25", "episodios", 1.5, 1.2, (0.25, 0.60, 0.15), 0.45, 0.02, 3),
    ("L23_PLA", "Plaguicidas", "Dermatitis de contacto", "Aguda", "L23; L24; L25", "", "episodios", 15, 1.3, (0.70, 0.29, 0.01), 0.0, 0, 2),
    ("N18", "Plaguicidas", "Enfermedad renal crónica", "Crónica", "N18", "N19", "personas", 8, 5.0, (0.80, 0.08, 0.12), 0.20, 0.06, 8),
    ("C82-C85", "Plaguicidas", "Linfoma no Hodgkin", "Crónica", "C82-C85", "", "personas", 0.8, 4.0, (0.60, 0.05, 0.35), 0.0, 0.10, 10),
    ("C92", "Plaguicidas", "Leucemia mieloide", "Crónica", "C92", "C95", "personas", 0.5, 4.0, (0.55, 0.05, 0.40), 0.25, 0.18, 14),
    ("G20", "Plaguicidas", "Enfermedad de Parkinson", "Crónica", "G20", "G21; G25.9", "personas", 2.0, 4.0, (0.88, 0.07, 0.05), 0.25, 0.03, 7),
    ("E03", "Plaguicidas", "Hipotiroidismo", "Crónica", "E03", "", "personas", 25, 3.0, (0.95, 0.04, 0.01), 0.0, 0.0, 3),
    ("P07", "Plaguicidas", "Prematuridad / bajo peso al nacer", "Perinatal", "P07", "O60; P05", "episodios", 9, 1.0, (0.05, 0.05, 0.90), 0.35, 0.03, 12),
    ("Q00-Q99", "Plaguicidas", "Malformaciones congénitas", "Perinatal", "Q00-Q99", "", "personas", 5, 2.0, (0.60, 0.05, 0.35), 0.0, 0.02, 8),
    ("A00-A09", "Patógenos fecales", "Gastroenteritis infecciosa", "Aguda", "A00-A09", "K52.9", "episodios", 140, 1.2, (0.40, 0.55, 0.05), 0.15, 0.001, 2),
    ("D59.3", "Patógenos fecales", "Síndrome urémico hemolítico", "Aguda / complicaciones", "D59.3", "N17; M31.1", "episodios", 0.15, 1.5, (0.20, 0.20, 0.60), 0.40, 0.03, 10),
    ("B15", "Patógenos fecales", "Hepatitis A", "Aguda", "B15", "R17", "episodios", 0.6, 1.4, (0.55, 0.30, 0.15), 0.35, 0.002, 4),
    ("G61.0", "Patógenos fecales", "Síndrome de Guillain-Barré", "Complicación posinfecciosa", "G61.0", "G61.9", "episodios", 0.2, 1.5, (0.30, 0.20, 0.50), 0.30, 0.04, 15),
    ("C67", "Trihalometanos", "Cáncer de vejiga", "Crónica", "C67", "", "personas", 1.2, 4.0, (0.65, 0.05, 0.30), 0.0, 0.06, 7),
    ("C18-C20", "Trihalometanos", "Cáncer colorrectal", "Crónica", "C18-C20", "", "personas", 3.5, 4.0, (0.60, 0.05, 0.35), 0.0, 0.08, 9),
    ("C21", "Trihalometanos", "Cáncer anal (exploratorio)", "Crónica", "C21", "", "personas", 0.2, 4.0, (0.65, 0.05, 0.30), 0.0, 0.05, 7),
    ("D74.8", "Nitratos", "Metahemoglobinemia adquirida (lactantes)", "Aguda", "D74.8", "D74.9", "episodios", 0.08, 1.2, (0.30, 0.40, 0.30), 0.40, 0.01, 4),
    ("T57.0", "Arsénico", "Intoxicación por arsénico", "Aguda / crónica", "T57.0", "", "episodios", 0.05, 1.3, (0.40, 0.40, 0.20), 0.0, 0.01, 5),
    ("L85", "Arsénico", "Alteraciones de la queratinización cutánea", "Crónica", "L85", "", "personas", 4, 1.8, (0.96, 0.03, 0.01), 0.0, 0.0, 2),
    ("C44", "Arsénico", "Cáncer de piel no melanoma", "Crónica", "C44", "", "personas", 6, 2.5, (0.85, 0.02, 0.13), 0.0, 0.003, 3),
    ("T56.0", "Plomo", "Intoxicación por plomo", "Aguda / crónica", "T56.0", "", "episodios", 0.05, 1.5, (0.50, 0.30, 0.20), 0.0, 0.01, 5),
    ("I10", "Sodio", "Hipertensión arterial", "Crónica", "I10", "I11-I13", "personas", 40, 4.0, (0.90, 0.07, 0.03), 0.20, 0.01, 5),
    ("Z58.2", "Exposición al agua contaminada", "Exposición al agua contaminada", "—", "Z58.2", "", "episodios", 0.5, 1.0, (0.70, 0.29, 0.01), 0.0, 0, 1),
]

# Las 7 localidades del pedido. Población y proporción de usuarios ASSE: FICTICIAS (aproximadas).
LOCALIDADES = [
    # localidad, departamento, grupo, lat, lon, fuente_coord, alias, población, prop_ASSE, problemas_senalados (relatoría 13/11)
    ("Guichón", "Paysandú", "estudio", -32.355, -57.199, "aproximada", "", 5000, 0.62,
     "Agua potable: cianobacterias neurotóxicas y hepatotóxicas (Ao. Guayabos Chico). Agua de recreo: agrotóxicos. Fumigación. Exposición laboral."),
    ("Bella Unión", "Artigas", "estudio", -30.2596, -57.6000, "Natural Earth", "", 13000, 0.66,
     "Agua potable: cianobacterias. Cultivos de caña de azúcar y tabaco. Adolescentes que trabajan."),
    ("José Batlle y Ordóñez", "Lavalleja", "estudio", -33.4700, -55.1200, "Natural Earth", "Batlle y Ordóñez; JBO", 2200, 0.70,
     "Agua potable: cianobacterias."),
    ("Villa Serrana", "Lavalleja", "estudio", -34.317, -54.983, "aproximada", "", 300, 0.45,
     "Agua potable: contaminación fecal. No se bañan en el embalse (usan piscina)."),
    ("Lascano", "Rocha", "estudio", -33.6696, -54.2000, "Natural Earth", "", 7600, 0.64,
     "Agua potable: cianobacterias, agrotóxicos y contaminación fecal. Fumigación y molinos. Exposición laboral. Se mencionaron linfomas."),
    ("Villa 18 de Julio (San Miguel)", "Rocha", "estudio", -33.683, -53.550, "aproximada", "18 de Julio; Villa 18 de Julio; San Miguel", 1000, 0.72,
     "Agua potable: agrotóxicos (glifosato, campamento). Recreo: arroyo San Miguel. Fumigación."),
    ("Carmelo", "Colonia", "estudio", -33.9896, -58.3000, "Natural Earth", "", 18000, 0.45,
     "Agua potable y de recreo: cianobacterias. Agua de recreo: contaminación fecal."),
]

ESTACIONAL = {"K52.1", "A00-A09", "L23_CIA", "B15", "D59.3", "Z58.2"}
F_MES = [1.6, 1.6, 1.3, 1.0, 0.8, 0.6, 0.6, 0.6, 0.8, 1.0, 1.2, 1.5]
OTROS_DX = ["J18.9", "E86", "I50.9", "N39.0", "J44.1", "K80.2", "S72.0", "R50.9", "Z00.0"]   # diagnósticos ajenos (para principal de egreso / consultas)


def peso_edad(e, fase, clave):
    """Riesgo relativo por edad simple (ficticio)."""
    if fase == "Perinatal" or clave == "D74.8":
        return 1.0 if e == 0 else (0.3 if e < 2 and clave != "P07" else 0.0)
    if clave in ("K52.1", "A00-A09", "D59.3"):
        return 3.0 if e < 5 else 1.5 if e < 15 else 0.8 if e < 65 else 1.0
    if fase in ("Crónica",) or clave == "I10":
        return 0.01 if e < 15 else 0.1 + max(0, e - 30) ** 2 / 900
    return 1.0


def piramide(e):
    """Proporción de la población en cada edad simple (ficticia, forma de pirámide del interior)."""
    return max(0.2, 1.45 - e / 70) if e < 90 else 0.15


# Cada localidad tiene una estructura de edad algo distinta (ficticia): >0 = más envejecida.
VEJEZ = {"Guichón": 0.10, "Bella Unión": -0.20, "José Batlle y Ordóñez": 0.40, "Villa Serrana": 0.60,
         "Lascano": 0.25, "Villa 18 de Julio (San Miguel)": 0.30, "Carmelo": 0.15}


def piramide_loc(loc):
    p = [piramide(e) * math.exp(VEJEZ.get(loc, 0) * (e - 40) / 40) for e in range(91)]
    s = sum(p)
    return [x / s for x in p]


def poisson(lam):
    if lam <= 0:
        return 0
    if lam > 50:
        return max(0, int(round(random.gauss(lam, math.sqrt(lam)))))
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= random.random()
        if p < L:
            return k
        k += 1


# ---------------------------------------------------------------------------------------------
# Monitoreo de OSE SIMULADO: una muestra semanal (lunes) por localidad y grupo de compuestos,
# marcada «fuera de norma» con probabilidad ficticia (cianotoxinas: más en verano).
# Ventana de exposición: la semana de la muestra fuera de norma y las 2 siguientes (21 días).
# ---------------------------------------------------------------------------------------------
P_FUERA = {"Cianotoxinas": (0.03, 0.18), "Plaguicidas": (0.03, 0.03), "Patógenos fecales": (0.04, 0.06),
           "Trihalometanos": (0.05, 0.05), "Nitratos": (0.01, 0.01), "Arsénico": (0.01, 0.01),
           "Plomo": (0.005, 0.005), "Sodio": (0.02, 0.02)}   # (resto del año, diciembre a marzo)
COMPUESTO = {"Cianotoxinas": "microcistina", "Plaguicidas": "glifosato", "Patógenos fecales": "coliformes fecales",
             "Trihalometanos": "trihalometanos totales", "Nitratos": "nitratos", "Arsénico": "arsénico", "Plomo": "plomo", "Sodio": "sodio"}
EFECTO_EXPO = 1.8          # riesgo relativo FICTICIO de los eventos agudos durante la ventana de exposición
monitoreo, VENTANA = [], {}
lunes0 = INI - datetime.timedelta(days=INI.weekday())


def ventana(loc, cont):
    return VENTANA.get((loc, cont), set()) if cont != "Exposición al agua contaminada" else \
        set().union(*[v for (l, c), v in VENTANA.items() if l == loc])


def fecha_azar(anio, estacional, expo=None):
    tope = (1.6 if estacional else 1.0) * (EFECTO_EXPO if expo else 1.0)
    while True:
        d = datetime.date(anio, 1, 1) + datetime.timedelta(days=random.randrange(366 if anio % 4 == 0 else 365))
        w = (F_MES[d.month - 1] if estacional else 1.0) * (EFECTO_EXPO if expo and d in expo else 1.0)
        if random.random() < w / tope:
            return d


usuarios, consultas, egresos = [], [], []
sig_usuario = [0]


def id_nuevo():
    sig_usuario[0] += 1
    return "U%07d" % (sig_usuario[0] * 7919 % 9999991)   # seudónimo ficticio


for (loc, depto, grupo, lat, lon, fuente, alias, pob, prop, notas) in LOCALIDADES:
    for cont, (p0, p1) in P_FUERA.items():
        lun = lunes0
        while lun <= FIN:
            fuera = random.random() < (p1 if lun.month in (12, 1, 2, 3) else p0)
            monitoreo.append([lun.strftime("%d/%m/%Y"), depto, loc, cont, COMPUESTO[cont], "Fuera de norma" if fuera else "Dentro de norma"])
            if fuera:
                VENTANA.setdefault((loc, cont), set()).update(lun + datetime.timedelta(days=k) for k in range(21))
            lun += datetime.timedelta(days=7)
for (loc, depto, grupo, lat, lon, fuente, alias, pob, prop, notas) in LOCALIDADES:
    base, PIR = {}, piramide_loc(loc)
    for a in ANIOS:
        f_anio = 1 + 0.01 * (a - 2015)
        for mes in range(1, 13):
            f_mes = 1 + random.uniform(-0.01, 0.01)
            for s in ("F", "M"):
                for e in range(91):
                    u = int(round(pob * prop * 0.5 * PIR[e] * f_anio * f_mes))
                    base[(a, s, e)] = u
                    if u:
                        usuarios.append([a, mes, depto, loc, s, e, u])
    riesgo_loc = random.uniform(0.6, 1.6)
    establec = {"NU": "Policlínica " + loc.split(" (")[0], "U": "Puerta de emergencia " + loc.split(" (")[0], "E": "Hospital de " + depto}
    for (clave, cont, nombre, fase, princ, comp, conteo, tasa, kmed, rep, fcomp, letal, estad) in EVENTOS:
        cods_p = [c.strip() for c in princ.split(";")]
        cods_c = [c.strip() for c in comp.split(";") if c.strip()]
        cronica = conteo == "personas"
        expo_ev = ventana(loc, cont)
        # crónicos: también personas diagnosticadas antes del período (2010-2014) que siguen consultando
        for a in (list(range(2010, 2015)) if cronica else []) + ANIOS:
            for s in ("F", "M"):
                f_s = (1.7 if s == "F" else 0.3) if clave == "E03" else (0.9 if s == "F" else 1.0)
                for e in range(91):
                    u = base[(max(a, ANIOS[0]), s, e)]
                    lam = tasa / 10000 * u * riesgo_loc * f_s * peso_edad(e, fase, clave)
                    for _ in range(poisson(lam)):
                        uid = id_nuevo()
                        d0 = fecha_azar(a, clave in ESTACIONAL, None if cronica else expo_ev)
                        k = 1 + poisson(kmed - 1)
                        for i in range(k):
                            if cronica:
                                d = d0 if i == 0 else d0 + datetime.timedelta(days=random.randrange(5 * 365))   # seguimiento de hasta 5 años
                            else:
                                d = d0 + datetime.timedelta(days=random.randrange(0, 15) if i else 0)
                            if d > FIN or d < INI:
                                continue
                            edad = min(e + (d.year - a), 100)
                            r = random.random()
                            reg = "NU" if r < rep[0] else "U" if r < rep[0] + rep[1] else "E"
                            usar_comp = cods_c and random.random() < fcomp
                            cod = random.choice(cods_c if usar_comp else cods_p)
                            if "-" in cod:                                           # un código concreto del rango
                                x0, x1 = cod.split("-")
                                cod = x0[0] + "%02d" % random.randint(int(x0[1:3]), int(x1[1:3]))
                            if len(cod) == 3 and random.random() < 0.5:
                                cod += ".%d" % random.randrange(0, 10)               # subcategoría
                            if reg == "E":
                                ing = d - datetime.timedelta(days=max(0, int(random.expovariate(1 / estad))))
                                cond = "Fallecido" if random.random() < letal else ("Traslado" if random.random() < 0.04 else "Alta")
                                if random.random() < 0.15:                           # el evento figura solo como diagnóstico secundario
                                    dxp, sec = random.choice(OTROS_DX), cod + " " + random.choice(OTROS_DX)
                                else:
                                    dxp, sec = cod, random.choice(["", "", random.choice(OTROS_DX)])
                                egresos.append([uid, "", ing.strftime("%d/%m/%Y"), d.strftime("%d/%m/%Y"), edad, s, depto, loc, establec["E"], dxp, sec, cond])
                            else:
                                x = random.random()
                                if x < 0.04:                                         # diagnóstico a texto libre (sin código)
                                    dx, mot = "texto libre", cod
                                elif x < 0.10:                                       # el código está solo en el motivo de consulta
                                    dx, mot = random.choice(OTROS_DX), cod
                                else:
                                    dx, mot = cod, random.choice(["", "", "Z00.0", cod])
                                consultas.append([uid, "", d.strftime("%d/%m/%Y"), edad, s, depto, loc,
                                                  "Urgente" if reg == "U" else "No urgente", establec[reg], mot, dx])

random.shuffle(consultas)
random.shuffle(egresos)
for i, c in enumerate(consultas):
    c[1] = "C%06d" % (i + 1)
for i, c in enumerate(egresos):
    c[1] = "I%06d" % (i + 1)


def escribir(nombre, cab, filas):
    with open(os.path.join(DATOS, nombre), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(filas)


escribir("consultas_SIMULADO.csv", ["id_usuario", "id_consulta", "fecha_consulta", "edad", "sexo", "departamento", "localidad",
                                     "tipo_consulta", "establecimiento", "motivo_consulta", "diagnostico_principal"], consultas)
escribir("egresos_SIMULADO.csv", ["id_usuario", "id_internacion", "fecha_ingreso", "fecha_egreso", "edad", "sexo", "departamento", "localidad",
                                   "establecimiento", "diagnostico_principal", "diagnosticos_secundarios", "condicion_egreso"], egresos)
escribir("monitoreo_OSE_SIMULADO.csv", ["fecha_muestra", "departamento", "localidad", "contaminante", "compuesto", "resultado"], monitoreo)
escribir("usuarios_SIMULADO.csv", ["anio", "mes", "departamento", "localidad", "sexo", "edad", "usuarios"], usuarios)
escribir("eventos.csv", ["evento", "contaminante", "nombre", "fase", "cie10", "cie10_complementarios", "conteo_sugerido"],
         [ev[:7] for ev in EVENTOS])
escribir("localidades.csv", ["localidad", "departamento", "grupo", "lat", "lon", "fuente_coordenada", "alias", "problemas_senalados"],
         [l[:7] + (l[9],) for l in LOCALIDADES])
print(len(consultas), "consultas,", len(egresos), "egresos,", len(usuarios), "filas de usuarios")
