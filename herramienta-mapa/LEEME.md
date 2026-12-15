# Simulador agua y salud: qué veríamos si ASSE entrega los datos pedidos

Versión del 14/12/2026, armada sobre el pedido de información a ASSE (**Pedido_ASSE_AYS.docx**, de Anahí) y los comentarios de Alicia Alemán («¿vamos a calcular tasas por departamento? no estamos pidiendo casos por departamento»; «quizás podríamos armar los indicadores a obtener»).

**Período:** del 01/01/2015 al 31/12/2025.

**Los datos de esta versión son ficticios.** Tienen exactamente la forma de lo que se pide a ASSE, pero no describen ninguna localidad real.

## Qué cambió respecto del mapa anterior (v5)
- **Todo por localidad de la consulta o del egreso** (la localidad donde se hizo la consulta o la internación). Se quitó el departamento como unidad de análisis: el mapa muestra solo las 7 localidades del pedido. Los límites de los departamentos quedan en gris, solo como referencia.
- **Datos individuales**, como en el anexo técnico del pedido: una fila por consulta y una fila por egreso, con usuario seudonimizado, fecha, edad simple, sexo, localidad de la consulta o del egreso, tipo de consulta, motivo, diagnóstico principal, diagnósticos secundarios y condición al egreso. El simulador cuenta solo los eventos a partir de los códigos CIE-10.
- **Registros**, siempre por separado: consultas no urgentes, consultas urgentes y egresos hospitalarios. El pedido incluye las urgentes, así que volvieron.
- **Eventos y códigos** según la tabla del pedido: principales y complementarios, incluidos el cáncer anal (exploratorio), la queratinización (L85), el cáncer de piel no melanoma (C44) y Z58.2. Se aplica la regla del pedido: una categoría de 3 caracteres o un rango incluye todas sus subcategorías, y un código de 4 caracteres incluye solo esa subcategoría.
- **Denominador:** usuarios de ASSE por localidad, año, mes, sexo y edad simple. Si ASSE da cortes en vez de meses, se repite el último corte. Si da grupos de edad en vez de edad simple, también funciona.
- **Indicadores explícitos** (abajo), con una tabla de «Indicadores que se obtendrían» dentro del simulador.

## Indicadores
| Indicador | Cómo se calcula |
|---|---|
| Número de consultas o egresos | Registros con el evento en el período |
| Número de personas | Usuarios distintos con al menos un registro del evento |
| Tasa cruda x 10.000 | Registros / usuarios-año (personas: / usuarios promedio del período). IC95% de Poisson (Byar) |
| Tasa específica por sexo y edad | Ídem, dentro de cada sexo y grupo de edad (0-4, 5-14, 15-44, 45-64, 65+) |
| Tasa estandarizada por edad | Método directo. Estándar: los usuarios del conjunto de las 7 localidades. IC95% de Dobson |
| Razón observados / esperados | Estandarización indirecta por sexo y edad con las tasas del conjunto (1 = igual al conjunto). IC95% de Poisson |
| Evolución y estacionalidad | Tasa por año y registros por mes calendario |
| Razón de tasas con agua fuera de norma | Cruza los registros de ASSE con el monitoreo del agua de OSE de la misma localidad. Semanas «fuera de norma»: la semana de una muestra con el compuesto por encima del límite y las 2 siguientes. Razón = (registros en esas semanas / usuarios-año de esas semanas) ÷ (registros del resto del período / usuarios-año del resto). IC95% de Poisson: RR × exp(±1,96 × √(1/n fuera + 1/n en norma)). Ejemplo: gastroenteritis aguda en las 2 semanas siguientes a una muestra con microcistina alta, frente al resto del período |
| % captado solo por códigos complementarios | Registros que aparecen solo con los códigos complementarios |
| % captado solo por motivo de consulta o diagnóstico secundario | Registros que no tienen el evento en el diagnóstico principal |
| Letalidad hospitalaria | Egresos con condición «fallecido» / egresos × 100. IC95% de Wilson |
| Estadía media | Días entre el ingreso y el egreso |
| Calidad del dato | % sin código CIE-10 (texto libre), sin edad o sin sexo; registros de otras localidades |

Todos se pueden ver por localidad de la consulta o del egreso, sexo, grupo de edad, tipo de registro y período (día/mes/año), con solo los códigos principales o con los complementarios, buscando en el diagnóstico o también en el motivo de consulta o en los diagnósticos secundarios.

**Conjunto de referencia:** como no se piden datos de todo el país, la estandarización y la razón O/E se comparan con el conjunto de las 7 localidades. Si se suman **localidades comparadoras** (eso todavía está abierto en el pedido), se agregan en `datos/localidades.csv` con `grupo = comparadora`.

## Cómo se usa
- `simulador_agua_salud_SIMULADO.html`: se abre con doble clic y funciona sin internet.
- **Para cargar los datos reales de ASSE:** abrir el panel «Cargar los datos de ASSE» y elegir las planillas (CSV o Excel). Las columnas se reconocen por su nombre, con los mismos nombres del anexo técnico (por ejemplo «Identificador de usuario», «Fecha de consulta», «Diagnóstico principal de egreso», «Número de usuarios»). Los datos no se suben a internet, y los identificadores de usuario se reemplazan por números al cargar.
- «Guardar simulador con estos datos» descarga un HTML que ya los trae. **Ese archivo contiene datos individuales: guardarlo solo en lugares de acceso restringido.**
- «Descargar planilla modelo (Excel)» baja las tres hojas con los nombres de columna del pedido.

## Qué hay en la carpeta
- `simulador_agua_salud_SIMULADO.html`: el simulador.
- `capturas/`: 10 imágenes PNG para el grupo.
- `datos/consultas_SIMULADO.csv`, `datos/egresos_SIMULADO.csv` y `datos/usuarios_SIMULADO.csv`: datos ficticios con las variables del pedido.
- `datos/monitoreo_OSE_SIMULADO.csv`: monitoreo del agua **simulado** (una muestra semanal por localidad y grupo de compuestos, marcada dentro o fuera de norma). En la simulación, los eventos agudos son 1,8 veces más frecuentes en las semanas fuera de norma, para que el indicador muestre algo; con datos reales de OSE se carga la planilla de monitoreo en el simulador (fecha, localidad, contaminante o compuesto, y resultado o valor y límite).
- `datos/eventos.csv`: eventos y códigos CIE-10 del pedido.
- `datos/localidades.csv`: las 7 localidades, con coordenadas y notas de la relatoría del 13/11.
- `simular_datos.py`: crea los datos ficticios.
- `generar_simulador.py`: arma el HTML con los datos ficticios. Los datos reales se cargan dentro del simulador, sin R ni Python, así que ya no hace falta el `generar_mapa.R`.
- `plantilla/`: la página base y los límites departamentales (Natural Earth, dominio público).

## Verificación (14 y 15/12)
Se recalcularon los indicadores en Python, en forma independiente y desde los CSV con el formato del pedido, en 6 combinaciones distintas: eventos agudos y crónicos; consultas no urgentes, urgentes y egresos; principales y complementarios; diagnóstico y motivo o diagnóstico secundario; consultas y personas; períodos por fecha; sexo y edad. Los 808 valores (incluida la razón de tasas con agua fuera de norma) coincidieron con los del simulador, tanto con los datos incluidos como cargando un Excel con los nombres de columna del pedido. También se probó la carga con cortes trimestrales y con grupos de edad.

## Limitaciones
- Algunas localidades tienen el punto en una ubicación aproximada (Guichón, Villa Serrana y Villa 18 de Julio).
- Con muy pocos usuarios (Villa Serrana) los intervalos son muy amplios.
- «Personas» cuenta a cada usuario una vez en el período, con el sexo y la edad de su primer registro. Para eso hace falta que ASSE mantenga el mismo identificador en todo el período, como se pide.
- **Localidad de la consulta o del egreso:** al cargar, si la planilla trae una columna «Localidad de la consulta», «Localidad del egreso» (o «localidad de atención»), se usa esa; si no, la columna «Localidad». **Ojo:** el pedido a ASSE, tal como está, trae la localidad de residencia y el establecimiento, pero no la localidad de la consulta; hay que pedirla o armarla a partir del establecimiento. El denominador son los usuarios de ASSE de cada localidad, como se pide.
- La referencia (el conjunto de las 7 localidades) no es la población del país: una O/E mayor a 1 quiere decir «más que el promedio de estas localidades».
- Son registros asistenciales: las diferencias pueden reflejar acceso y calidad del registro, no solo enfermedad.
