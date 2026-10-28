# Cadenas de búsqueda: contaminantes del agua de consumo humano y salud humana en Uruguay

**Alcance**
- **Agua:** de consumo humano, la que sale de la canilla (red pública de OSE) u otras fuentes para beber (pozos, aljibes). **No** agua recreativa.
- **Exposición de interés principal:** cianobacterias y cianotoxinas, y agrotóxicos (plaguicidas).
- **Exposición de interés secundario:** trihalometanos (subproductos de la desinfección), sodio y cloruros (crisis hídrica de 2023), nitratos, metales pesados (arsénico, plomo) y microplásticos. Se buscan aparte (ver al final), así las búsquedas principales quedan limpias y se puede reportar cada una por separado.
- **Desenlace:** salud **humana** (no animal).
- **Lugar:** solo estudios realizados en Uruguay.

**Estrategia:** tres bloques unidos con `AND`:

1. **Agua de consumo** (español, inglés, portugués).
2. **Exposición:** cianobacterias/cianotoxinas `OR` agrotóxicos.
3. **Uruguay** (país, capital, departamentos inconfundibles y afiliación de los autores).

A propósito no se agrega un bloque de "salud humana": la literatura uruguaya es acotada y filtrar por desenlace en la búsqueda haría perder estudios. Lo animal, lo recreativo y lo solo ambiental se excluyen en el cribado (están en los criterios del protocolo y se resaltan en rojo al cribar).

Estas cadenas también están en la página, en **Búsquedas → 🔍 Cadenas de búsqueda**, con botones para copiar y abrir la búsqueda (archivo `cadenas.js`: si cambias una cadena, cámbiala en los dos lados).

Registra cada búsqueda en la página (pestaña **Búsquedas**): pega el link de los resultados y toca **Completar**.

---

## PubMed / MEDLINE

```
("Drinking Water"[Mesh] OR "Water Supply"[Mesh] OR "Water Purification"[Mesh]
 OR "drinking water"[tiab] OR "tap water"[tiab] OR "potable water"[tiab]
 OR "water supply"[tiab] OR "public water"[tiab] OR "well water"[tiab]
 OR "agua potable"[tiab] OR "agua de consumo"[tiab] OR "agua de bebida"[tiab])
AND
("Cyanobacteria"[Mesh] OR "Microcystins"[Mesh] OR "Marine Toxins"[Mesh] OR "Harmful Algal Bloom"[Mesh]
 OR cyanobacteri*[tiab] OR cyanotoxin*[tiab] OR microcystin*[tiab] OR saxitoxin*[tiab]
 OR cylindrospermopsin*[tiab] OR anatoxin*[tiab] OR "algal bloom*"[tiab]
 OR "Pesticides"[Mesh] OR "Herbicides"[Mesh] OR "Insecticides"[Mesh] OR "Agrochemicals"[Mesh]
 OR pesticide*[tiab] OR herbicide*[tiab] OR agrochemical*[tiab] OR glyphosate[tiab]
 OR atrazine[tiab] OR chlorpyrifos[tiab] OR "2,4-D"[tiab] OR endosulfan[tiab] OR imidacloprid[tiab]
 OR plaguicida*[tiab] OR agrotoxico*[tiab] OR agroquimico*[tiab])
AND
("Uruguay"[Mesh] OR urugua*[tiab] OR urugua*[ad] OR "Montevideo"[tiab] OR "Montevideo"[ad]
 OR "Canelones"[tiab] OR "Paysandu"[tiab] OR "Tacuarembo"[tiab] OR "Treinta y Tres"[tiab]
 OR "Cerro Largo"[tiab] OR "Maldonado"[tiab] OR "Lavalleja"[tiab] OR "Soriano"[tiab]
 OR "Santa Lucia"[tiab] OR "Rio Negro"[tiab] OR "Laguna del Sauce"[tiab])
```

- `[ad]` busca en la **afiliación** de los autores: aparecen los estudios de equipos uruguayos aunque el resumen no diga "Uruguay".
- Se agregan las cuencas que abastecen de agua potable (río **Santa Lucía**, **Laguna del Sauce**, río **Negro**), donde se concentran las floraciones de cianobacterias.
- En la página: con el link de PubMed, «Traer artículos de PubMed» carga todo sin archivo.

## BVS / LILACS

En https://pesquisa.bvsalud.org/portal/ (búsqueda avanzada):

```
(mh:"Agua Potable" OR mh:"Abastecimiento de Agua" OR mh:"Purificación del Agua"
 OR tw:"agua potable" OR tw:"agua de consumo" OR tw:"agua de bebida" OR tw:"agua de canilla"
 OR tw:"abastecimiento de agua" OR tw:"agua de pozo" OR tw:"drinking water" OR tw:"água potável")
AND
(mh:Cianobacterias OR mh:Microcistinas OR mh:"Floraciones de Algas Nocivas"
 OR tw:cianobacteria* OR tw:cianotoxina* OR tw:microcistina* OR tw:saxitoxina* OR tw:cyanobacteri*
 OR mh:Plaguicidas OR mh:Herbicidas OR mh:Agroquímicos
 OR tw:plaguicida* OR tw:agrotoxico* OR tw:agroquimico* OR tw:pesticida* OR tw:herbicida*
 OR tw:glifosato OR tw:atrazina OR tw:clorpirifos OR tw:agrotóxico*)
AND
(mh:Uruguay OR tw:urugua* OR tw:Montevideo OR tw:Canelones OR tw:Paysandu
 OR tw:Tacuarembo OR tw:"Santa Lucia" OR tw:"Laguna del Sauce")
```

Después aplica el filtro **Base de datos: LILACS** (y anota cuántos salen en "todas las bases"). Exporta en **RIS**.

## SciELO

En https://search.scielo.org/ (todas las colecciones):

```
("agua potable" OR "agua de consumo" OR "agua de bebida" OR "drinking water" OR "água potável")
AND (cianobacteria* OR cianotoxina* OR microcistina* OR cyanobacteri* OR plaguicida* OR agrotoxico*
 OR agroquimico* OR pesticida* OR glifosato OR atrazina)
AND (uruguay OR montevideo)
```

Segunda búsqueda: colección **SciELO Uruguay** sin el bloque de Uruguay. Exporta en **RIS**.

## Scopus (vía Timbó)

```
TITLE-ABS-KEY("drinking water" OR "tap water" OR "potable water" OR "water supply" OR "well water" OR "agua potable")
AND TITLE-ABS-KEY(cyanobacteri* OR cyanotoxin* OR microcystin* OR saxitoxin* OR cylindrospermopsin*
 OR "algal bloom*" OR pesticide* OR herbicide* OR agrochemical* OR glyphosate OR atrazine OR chlorpyrifos)
AND (TITLE-ABS-KEY(urugua* OR montevideo OR canelones OR paysandu OR tacuarembo OR "santa lucia"
 OR "laguna del sauce") OR AFFILCOUNTRY(uruguay))
```

## Web of Science (vía Timbó)

```
TS=("drinking water" OR "tap water" OR "potable water" OR "water supply" OR "well water" OR "agua potable")
AND TS=(cyanobacteri* OR cyanotoxin* OR microcystin* OR saxitoxin* OR "algal bloom*"
 OR pesticide* OR herbicide* OR agrochemical* OR glyphosate OR atrazine OR chlorpyrifos)
AND (TS=(urugua* OR montevideo OR canelones OR paysandu OR "santa lucia" OR "laguna del sauce") OR CU=Uruguay)
```

## Google Scholar (complementaria)

Cadenas cortas (revisa las primeras 200 o 300 entradas y anota cuántas):

```
"agua potable" cianobacterias Uruguay salud
"agua potable" agrotóxicos OR plaguicidas Uruguay salud
"drinking water" cyanobacteria OR pesticides Uruguay health
```

## Búsquedas de interés secundario

Mismo bloque de **agua de consumo** y mismo bloque de **Uruguay** que arriba; solo cambia el bloque de exposición. Regístralas como búsquedas separadas en la página (en notas: «interés secundario»).

**PubMed (bloque de exposición):**
```
("Trihalomethanes"[Mesh] OR "Disinfection"[Mesh] OR trihalomethane*[tiab] OR "disinfection by-product*"[tiab]
 OR "disinfection byproduct*"[tiab] OR chloroform[tiab]
 OR "Sodium"[Mesh] OR "Chlorides"[Mesh] OR sodium[tiab] OR chloride*[tiab] OR salinity[tiab] OR "water crisis"[tiab]
 OR "Nitrates"[Mesh] OR nitrate*[tiab] OR nitrite*[tiab] OR "Methemoglobinemia"[Mesh]
 OR "Metals, Heavy"[Mesh] OR "Arsenic"[Mesh] OR "Lead"[Mesh] OR arsenic[tiab] OR "lead"[tiab] OR "heavy metal*"[tiab]
 OR "Microplastics"[Mesh] OR microplastic*[tiab])
```

**BVS / LILACS (bloque de exposición):**
```
(mh:Trihalometanos OR tw:trihalometano* OR tw:"subproductos de la desinfección" OR tw:sodio OR tw:cloruro*
 OR tw:salinidad OR tw:"crisis hídrica" OR mh:Nitratos OR tw:nitrato* OR tw:metahemoglobinemia
 OR mh:Arsénico OR mh:Plomo OR tw:arsénico OR tw:plomo OR tw:"metales pesados" OR tw:microplástico*)
```

**Scopus / Web of Science (bloque de exposición):**
```
(trihalomethane* OR "disinfection by-product*" OR chloroform OR sodium OR chloride* OR salinity OR "water crisis"
 OR nitrate* OR nitrite* OR methemoglobinemia OR arsenic OR "lead" OR "heavy metal*" OR microplastic*)
```

## Foco: agua de canilla (la que se bebe en el punto de consumo)

El agua que interesa es la que efectivamente se bebe: la de la canilla, la del pozo o el aljibe de la casa, en el **punto de consumo**. Esta búsqueda usa un bloque de agua enfocado en eso y junta **todos los contaminantes** (principal y secundario). Se registra como búsqueda aparte (en notas: «foco agua de canilla»). Las cadenas de arriba se mantienen.

**Bloque de agua (PubMed):**
```
("Drinking Water"[Mesh] OR "tap water"[tiab] OR "faucet water"[tiab] OR "household water"[tiab]
 OR "household drinking water"[tiab] OR "point-of-use"[tiab] OR "point of use"[tiab] OR "point-of-consumption"[tiab]
 OR "well water"[tiab] OR "private well*"[tiab] OR "domestic well*"[tiab] OR "piped water"[tiab] OR "municipal water"[tiab]
 OR "drinking water"[tiab] OR "agua de canilla"[tiab] OR "agua del grifo"[tiab] OR "agua de la red"[tiab]
 OR "agua de pozo"[tiab] OR "agua potable"[tiab] OR "agua de consumo"[tiab] OR "água da torneira"[tiab])
```
Se combina con `AND` (bloque de exposición principal `OR` secundario) `AND` (bloque de Uruguay). Las cadenas completas para cada base (PubMed, BVS/LILACS, SciELO, Scopus, Web of Science y Google Scholar) están en la página, en **Búsquedas → 🔍 Cadenas de búsqueda → Foco: agua de canilla**, y en **Buscar (beta)** es la opción por defecto.

## Biomonitoreo: agrotóxicos y cianotoxinas en fluidos humanos

Búsqueda pedida aparte: agrotóxicos y cianotoxinas medidos en **fluidos o tejidos humanos** (leche materna, orina, sangre, suero, sangre de cordón, placenta, cabello), **por cualquier vía** de exposición. En lugar del bloque de agua va un bloque de fluidos. Se registra como búsqueda aparte (en notas: «biomonitoreo»).

**PubMed (con MeSH):** (bloque de agrotóxicos y cianotoxinas) `AND` (bloque de fluidos) `AND` (bloque de Uruguay):
```
("Milk, Human"[Mesh] OR "Biological Monitoring"[Mesh]
 OR "breast milk"[tiab] OR "human milk"[tiab] OR urin*[tiab] OR serum[tiab] OR plasma[tiab] OR blood[tiab]
 OR "cord blood"[tiab] OR placenta*[tiab] OR hair[tiab] OR biomonitor*[tiab] OR biomarker*[tiab]
 OR "leche materna"[tiab] OR orina[tiab] OR sangre[tiab])
```
Las cadenas completas para cada base están en la página, en **Búsquedas → 🔍 Cadenas de búsqueda → Biomonitoreo**, y en **Buscar (beta)** como opción «Biomonitoreo».

## Repositorios y literatura gris uruguaya (otros métodos)

- **Colibri (UdelaR)**: `cianobacterias agua potable`, `agrotóxicos agua`, `plaguicidas agua potable`, `glifosato agua` (en la página: con el link de Colibri se arma solo el hilo de resultados).
- **OSE**: informes de calidad de agua y de monitoreo de cianobacterias (Santa Lucía, Laguna del Sauce).
- **MSP**: alertas y protocolos por floraciones de cianobacterias e intoxicaciones por plaguicidas; **CIAT** (Centro de Información y Asesoramiento Toxicológico).
- **Ministerio de Ambiente / DINACEA**, **URSEA**, **INIA**, **Facultad de Ciencias (Sección Limnología)**, **Facultad de Química**.
- **Revista Médica del Uruguay**, **Anales de la Facultad de Medicina**, **Archivos de Pediatría del Uruguay**, **INNOTEC**, **Agrociencia Uruguay**: búsqueda manual si no están completas en LILACS/SciELO.
- **Rastreo de citas** de los estudios incluidos (en la página: «🔁 Rastreo de citas»).
