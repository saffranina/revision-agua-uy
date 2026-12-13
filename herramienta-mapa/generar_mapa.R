# Arma el mapa interactivo (un solo archivo HTML que funciona sin internet).
# Solo usa R base y el paquete jsonlite.
#
# Uso desde RStudio: abrir este archivo, ajustar la sección CONFIGURACIÓN y ejecutar todo.
# Uso desde la terminal: Rscript generar_mapa.R

# ---- CONFIGURACIÓN ----------------------------------------------------------
carpeta      <- "."                                                   # carpeta mapa_agua_salud
anual_csv    <- file.path(carpeta, "datos", "anual_SIMULADO.csv")      # n por área, fecha (o año), sexo, edad, evento y registro
mensual_csv  <- file.path(carpeta, "datos", "mensual_SIMULADO.csv")    # n por área, año, mes, evento y registro ("" si no hay)
usuarios_csv <- file.path(carpeta, "datos", "usuarios_SIMULADO.csv")   # denominador: usuarios ASSE (usuarios_asse) o censo (poblacion)
eventos_csv  <- file.path(carpeta, "datos", "eventos.csv")
locs_csv     <- file.path(carpeta, "datos", "localidades.csv")
salida_html  <- file.path(carpeta, "mapa_agua_salud_SIMULADO.html")
datos_reales <- FALSE      # TRUE quita el aviso de "DATOS SIMULADOS"
fuente       <- "ASSE"
evento_inicial <- "E03"    # clave de eventos.csv que se ve al abrir
# -----------------------------------------------------------------------------

if (!requireNamespace("jsonlite", quietly = TRUE)) install.packages("jsonlite")

columnas <- list(
  anual    = c("criterio", "nivel", "area", "anio", "fecha", "sexo", "edad", "evento", "registro", "n_especifico", "n_ampliado"),
  mensual  = c("criterio", "nivel", "area", "anio", "mes", "evento", "registro", "n_especifico", "n_ampliado"),
  usuarios = c("nivel", "area", "anio", "sexo", "edad", "usuarios_asse"),
  poblacion = c("nivel", "area", "anio", "sexo", "edad", "poblacion")
)
opcionales <- c("registro", "n_ampliado", "fecha")

leer <- function(ruta) {
  txt <- readLines(ruta, encoding = "UTF-8", warn = FALSE)   # se leen los bytes tal cual (UTF-8)
  if (length(txt)) txt[1] <- sub("^\\xef\\xbb\\xbf", "", txt[1], useBytes = TRUE)   # quita la marca BOM
  txt <- txt[nzchar(trimws(txt))]
  if (any(grepl("</script", txt, ignore.case = TRUE, useBytes = TRUE))) stop("Texto no permitido en ", ruta)
  paste(txt, collapse = "\n")
}

# Lee una tabla, revisa columnas y deja solo las que usa el mapa
tabla <- function(ruta, tipo) {
  cols <- columnas[[tipo]]
  if (!nzchar(ruta)) return(paste(cols, collapse = ","))
  d <- read.csv(ruta, check.names = FALSE, colClasses = "character", encoding = "UTF-8")
  names(d)[1] <- sub("^\\xef\\xbb\\xbf", "", names(d)[1], useBytes = TRUE)   # quita la marca BOM
  names(d) <- tolower(trimws(names(d)))
  if (!"n_especifico" %in% names(d) && "n" %in% names(d)) d$n_especifico <- d$n
  if (tipo == "usuarios" && !"usuarios_asse" %in% names(d) && "poblacion" %in% names(d)) {
    tipo <- "poblacion"; cols <- columnas[[tipo]]            # población del censo como denominador
  }
  opc <- opcionales
  if (tipo == "poblacion" || (tipo == "anual" && "fecha" %in% names(d))) opc <- c(opc, "anio")
  faltan <- setdiff(cols, c(names(d), opc))
  if (length(faltan)) stop("Faltan columnas en ", ruta, ": ", paste(faltan, collapse = ", "))
  for (k in setdiff(cols, names(d))) d[[k]] <- ""
  d <- d[, cols]
  d[] <- lapply(d, function(x) gsub(",", " ", x, fixed = TRUE, useBytes = TRUE))   # sin comas dentro de los campos
  txt <- c(paste(cols, collapse = ","), do.call(paste, c(d, sep = ",")))
  if (any(grepl("</script", txt, ignore.case = TRUE, useBytes = TRUE))) stop("Texto no permitido en ", ruta)
  paste(txt, collapse = "\n")
}

# Con los datos simulados (por año) el mapa reparte los casos en días para probar el período por fecha.
meta <- jsonlite::toJSON(list(simulado = !datos_reales, dias_simulados = !datos_reales, fecha = as.character(Sys.Date()),
                              fuente = fuente, evento_inicial = evento_inicial), auto_unbox = TRUE)

plantilla <- readLines(file.path(carpeta, "plantilla", "plantilla_mapa.html"), encoding = "UTF-8", warn = FALSE)
reemplazos <- list(
  "__GEOMETRIA__"       = leer(file.path(carpeta, "plantilla", "departamentos_uy.json")),
  "__EVENTOS_CSV__"     = leer(eventos_csv),
  "__LOCALIDADES_CSV__" = leer(locs_csv),
  "__ANUAL_CSV__"       = tabla(anual_csv, "anual"),
  "__MENSUAL_CSV__"     = tabla(mensual_csv, "mensual"),
  "__USUARIOS_CSV__"    = tabla(usuarios_csv, "usuarios"),
  "__META__"            = as.character(meta)
)
for (k in names(reemplazos)) plantilla[trimws(plantilla) == k] <- reemplazos[[k]]

con <- file(salida_html, open = "wb")   # se escriben los bytes UTF-8 sin convertir
writeLines(plantilla, con, useBytes = TRUE)
close(con)
message("Listo: ", normalizePath(salida_html))
