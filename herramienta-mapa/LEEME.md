# Mapa interactivo agua y salud humana (versión con datos SIMULADOS)

Recrea los mapas de consultas ASSE de Anahí (plenaria del 28/10/2026: mapas por departamento con la tabla por 10.000 afiliados) como un archivo interactivo, con las variables de la matriz de solicitud a ASSE (borrador 26/11) y de las minutas del grupo (5/11, 13/11, 26/11 y 11/12).

**Los datos de esta versión son ficticios.** Sirven para mostrar cómo se verá el mapa con lo que se pida a ASSE. No describen ninguna localidad real.

## Visualizador interno (sin R ni Python)
`visualizador_interno_agua_salud.html` es el mapa para uso interno del grupo. **No se publica en la web**: se comparte solo por Drive.
- Se abre con doble clic en cualquier navegador y funciona sin internet.
- Trae los datos simulados y las notas de cada localidad (relatoría del 13/11).
- **Para ver datos reales:** abrir el panel «Cargar datos de ASSE», elegir las planillas (CSV o Excel; se pueden elegir varias o arrastrarlas) y el mapa se arma con ellas. Los datos se procesan solo en esa computadora: no se suben a internet.
- Acepta planillas guardadas desde Excel en español: separador «;», encabezados con tildes («Año», «Área»), «Femenino/Masculino», «0 a 4 años», miles con punto y conteos «<5». Cada planilla se reconoce por sus columnas, no por el nombre del archivo, y un mismo Excel puede traer varias hojas (anual, usuarios, mensual).
- Hay que cargar juntos los casos por año y los usuarios ASSE. Los casos por mes son opcionales.
- «Guardar mapa con estos datos» descarga un HTML que ya los trae, para abrirlo después sin volver a cargarlos. **Ese archivo contiene los datos: guardarlo solo en lugares de acceso restringido.**
- «Descargar planilla modelo (Excel)» baja un Excel con las hojas y columnas que hay que completar.

## Qué hay en la carpeta
- `visualizador_interno_agua_salud.html`: el visualizador interno (ver arriba).
- `capturas/`: 4 imágenes PNG del mapa para usar en diapositivas.
- `mapa_agua_salud_SIMULADO.html`: el mapa. Se abre con doble clic en cualquier navegador y funciona sin internet (pesa unos 9 MB y tarda un par de segundos en abrir).
- `datos/anual_SIMULADO.csv`: casos por área, año, sexo, grupo de edad, evento y tipo de registro.
- `datos/mensual_SIMULADO.csv`: casos por área, año y mes (para ver la estacionalidad).
- `datos/usuarios_SIMULADO.csv`: denominador, usuarios ASSE por área, año, sexo y edad.
- `datos/eventos.csv`: los 24 eventos de la matriz (contaminante, CIE-10 específico y ampliados, fase, registro pedido, si se cuentan personas o registros).
- `datos/localidades.csv`: las 10 localidades de la relatoría del 13/11 (7 seleccionadas y 3 en duda), con coordenadas, contaminantes y problemas señalados.
- `generar_mapa.R`: arma el HTML desde R (solo usa R base y `jsonlite`).
- `generar_mapa.py`: lo mismo en Python.
- `simular_datos.py`: crea los datos de prueba.
- `plantilla/`: la página base y los límites departamentales (Natural Earth, dominio público).

## Qué se puede elegir en el mapa
- Evento (agrupado por contaminante, como en la matriz).
- Criterio geográfico: localidad de residencia o unidad ejecutora.
- Mostrar departamentos, localidades o ambos.
- Período (2015 a 2024 en la simulación; el período del pedido sigue abierto).
- Sexo y grupo de edad (0-4, 5-14, 15-64, 65+).
- Registro: policlínica, consultas no urgentes (HCEA); urgencia y emergencia (GeoSalud); egresos hospitalarios (base de egresos de ASSE); o todos. Solo se activan los registros que la matriz pide para ese evento.
- Códigos: solo el CIE-10 específico, o específico más los códigos ampliados y de síntomas (nota 2 de la matriz).
- Indicador:
  - n (frecuencia absoluta);
  - tasa cruda por 10.000 usuarios ASSE, con IC95% (Poisson, aproximación de Byar);
  - tasa estandarizada por edad (método directo; población estándar: usuarios ASSE de todo el país en el período; IC95% por el método de Dobson). Solo se calcula si el área tiene denominador en todos los grupos de edad;
  - razón observados / esperados (estandarización indirecta por edad y sexo con las tasas del país; mayor a 1 = más casos que los esperados; IC95% de Poisson);
  - % de los casos captado solo por los códigos ampliados y de síntomas (indicador de mala codificación del código específico).
- Incluir o no las localidades en duda, ocultar conteos menores a 5 y marcar con un anillo verde las localidades con problema de agua señalado para el contaminante del evento.
- Clic en un departamento o una localidad: muestra su evolución por año y la distribución por mes (estacionalidad).
- Botones para descargar el mapa como imagen PNG y la tabla como CSV.

## Fuentes de ASSE (según lo conversado con ASSE)
| Fuente | Qué registra | Diagnóstico |
|---|---|---|
| GeoSalud | Urgencia y emergencia (con triage) e internaciones | Se registra en SNOMED y el sistema lo empata automáticamente con CIE-10; lo que no se puede empatar queda como término propio del servidor terminológico ("consultas que quedan por fuera"). Se puede pedir también el motivo de consulta del triage. |
| HCEA | Solo policlínica: consultas no urgentes y no coordinadas | Diagnóstico al cierre de la consulta (CIE-10) y términos propios del servidor terminológico. |
| Base de egresos de ASSE | Egresos hospitalarios (hojas de egreso) | Es otra fuente, por fuera de los sistemas: un Excel aparte. CIE-10, con la misma consideración. |

En el mapa: `policlinica` = HCEA, `urgencia` = GeoSalud, `egreso` = base de egresos. El cargador también reconoce "GeoSalud", "HCEA" e "internación" en la columna `registro`.

## Cómo se calcula (igual que en la plenaria)
- Crónicos (`tipo_conteo = personas`): cada persona cuenta una vez en el período. Denominador: promedio de usuarios ASSE de los años del período.
- Agudos y perinatales (`tipo_conteo = registros`): cada registro cuenta. Denominador: usuarios ASSE sumados por año (usuarios-año).
- Valores por 10.000.

## Cómo cargar los datos reales de ASSE
Lo más simple es el visualizador interno (arriba): no requiere instalar nada. Lo que sigue es la alternativa con R o Python, que produce el mismo mapa.

1. Armar tres CSV (mayúsculas y tildes en los nombres de área no importan: ARTIGAS = Artigas):
   - Anual: `criterio, nivel, area, anio, sexo, edad, evento, registro, n_especifico, n_ampliado`
   - Mensual (opcional): `criterio, nivel, area, anio, mes, evento, registro, n_especifico, n_ampliado`
   - Usuarios: `nivel, area, anio, sexo, edad, usuarios_asse`
   Detalles:
   - `criterio`: `residencia` o `unidad_ejecutora` (puede venir uno solo).
   - `nivel`: `departamento` o `localidad`.
   - `evento`: la clave de `datos/eventos.csv` (por ejemplo `E03`, `A09`).
   - `registro`: `policlinica`, `urgencia` o `egreso`. Si viene vacío, cuenta en "todos".
   - `n_especifico`: casos con el código específico. Si solo hay una columna `n`, se usa esa.
   - `n_ampliado`: casos que se suman con los códigos ampliados y de síntomas (puede faltar).
   - Los conteos agrupados por ASSE pueden venir como `<5`.
2. Si cambian las localidades o los eventos, editar `datos/localidades.csv` o `datos/eventos.csv`.
3. En `generar_mapa.R`, cambiar las rutas de los tres archivos, poner `datos_reales <- TRUE` y ejecutar. En Python:
   `python3 generar_mapa.py --anual a.csv --mensual m.csv --usuarios u.csv --reales --salida mapa_agua_salud.html`
4. Si algún nombre no coincide con el mapa, aparece al pie de la página como "áreas que no se pudieron ubicar".

## Limitaciones
- Algunas localidades tienen el punto en una ubicación aproximada (Guichón, Villa Serrana, 18 de Julio y Dolores); lo indica el cuadro al pasar el mouse.
- Para crónicos, al sumar consultas y egresos una persona puede contarse en ambos. Lo ideal es pedir a ASSE personas únicas por período.
- La serie por mes usa solo el criterio de residencia, todas las edades y ambos sexos.
- Los límites son de Natural Earth; los mapas de Anahí usaban GADM. La forma es casi igual.
- `generar_mapa.R` se probó en R 4.3.3: con los datos simulados genera el mismo mapa que la versión Python, y se probó con un archivo de prueba con el formato que podría enviar ASSE (nombres en mayúsculas con tildes, una sola columna `n`, conteos `<5`, marca BOM, saltos de línea de Windows y sin datos mensuales). Se corrigió la lectura de archivos para que los acentos no se rompan en computadoras con configuración regional distinta de UTF-8.
- Mismas limitaciones del análisis de la plenaria: son registros con diagnóstico; las diferencias pueden reflejar acceso y calidad del registro.
