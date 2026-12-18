// =====================================================================
// Corriente abajo · prototipo web
// CONFIGURACIÓN DEL JUEGO: estos números se ajustan con la prueba en papel.
// Se puede editar este archivo sin tocar el resto del código.
// =====================================================================
window.CONFIG = {
  // --- Partida ---
  rondas: 10,                 // Naciente gana si llega al final de esta ronda sin que Corriente gane
  efectosParaGanar: 6,        // Corriente gana al desbloquear esta cantidad de efectos en salud distintos
  fichasPorRonda: 1,          // fichas que suelta Corriente por ronda
  rondaRefuerzo: 6,           // desde esta ronda, Corriente suelta 1 ficha más por ronda
  cartasEnMano: 4,            // Naciente completa su mano hasta esta cantidad al empezar cada ronda
  jugadasPorTurno: 2,         // cartas que puede jugar Naciente por turno (la Comisión de Cuenca no cuenta)

  // --- Movimiento ---
  velocidadRio: 2,            // casillas por ronda por los ríos
  velocidadAcuifero: 1,       // casillas por ronda por el acuífero: lento, pero no perdona
  cercaDeLaFuente: 2,         // si la ficha recorrió esta cantidad de casillas o menos, su llegada cuenta doble

  // --- Actividades de Corriente: qué pueden soltar y con qué fuerza ---
  actividades: {
    arroz:      { nombre: "Arroz",              contaminantes: ["plaguicidas", "nutrientes"], fuerza: 2 },
    soja:       { nombre: "Secano / soja",      contaminantes: ["plaguicidas", "nutrientes"], fuerza: 2 },
    forestacion:{ nombre: "Forestación",        contaminantes: ["plaguicidas"],               fuerza: 2 },
    papelera:   { nombre: "Papelera",           contaminantes: ["nutrientes"],                fuerza: 3 },
    tambo:      { nombre: "Tambo",              contaminantes: ["fecal", "nutrientes"],       fuerza: 2 },
    mineria:    { nombre: "Minería",            contaminantes: ["metales"],                   fuerza: 2 }
  },
  comodinFuerzaExtra: 2,      // Floración (una vez por partida): una ficha de nutrientes pasa a cianotoxinas con más fuerza

  // --- Efectos en salud (BORRADOR para validar con el subgrupo) ---
  // llegadas: cuántas llegadas acumuladas en una misma toma hacen falta.
  // En tomas con niñez o persona gestante, los crónicos necesitan 1 llegada menos.
  efectos: [
    { id: "diarreas",         nombre: "Diarreas",                  tipo: "agudo",   contaminantes: ["fecal"],                     llegadas: 1 },
    { id: "dermatitis",       nombre: "Dermatitis y urticarias",   tipo: "agudo",   contaminantes: ["plaguicidas", "cianotoxinas"], llegadas: 1 },
    { id: "alergias",         nombre: "Alergias",                  tipo: "agudo",   contaminantes: ["plaguicidas", "cianotoxinas"], llegadas: 1 },
    { id: "respiratorias",    nombre: "Respiratorias",             tipo: "agudo",   contaminantes: ["plaguicidas", "cianotoxinas"], llegadas: 2 },
    { id: "hepaticas",        nombre: "Hepáticas",                 tipo: "crónico", contaminantes: ["cianotoxinas"],              llegadas: 3 },
    { id: "cardiovasculares", nombre: "Cardiovasculares",          tipo: "crónico", contaminantes: ["metales"],                   llegadas: 3 },
    { id: "neoplasias",       nombre: "Neoplasias",                tipo: "crónico", contaminantes: ["plaguicidas", "metales"],    llegadas: 5 },
    { id: "malformaciones",   nombre: "Malformaciones congénitas", tipo: "crónico", contaminantes: ["plaguicidas", "metales"],    llegadas: 3, soloGestante: true }
  ],
  unEfectoPorLlegada: true,   // cada llegada desbloquea como máximo un efecto nuevo

  // --- Cartas de Naciente: peso = qué tan seguido salen al robar ---
  cartas: {
    organizacion: { peso: 46, rondas: 1 },   // frena una ficha de su cuenca (las nacionales, de cualquier cuenca)
    comision:     { peso: 10 },              // CRRH y Comisiones de Cuenca: sola no decide; duplica la siguiente carta
    humedales:    { peso: 8, fuerza: 1 },    // pone un humedal en un tramo de río: cada ficha que pasa pierde fuerza
    pastizales:   { peso: 8, fuerza: 1 },    // una ficha en el río pierde fuerza
    nacientes:    { peso: 6, rondas: 3 },    // una fuente no puede soltar fichas por varias rondas
    monte:        { peso: 6, fuerza: 1 },    // todas las fichas en los ríos de una cuenca pierden fuerza
    informacion:  { peso: 5, cartas: 2 },    // roba cartas
    monitoreo:    { peso: 6, escudo: 2 },    // una toma detecta y frena la fuerza de las próximas llegadas
    instituciones:{ peso: 3, fuerzaMax: 2 }, // elimina una ficha débil (también en el acuífero)
    agroecologia: { peso: 2, rondas: 3 }     // arroz y soja sueltan fichas con 1 de fuerza menos por varias rondas
  },

  pantallaDePase: true        // muestra «pasa el dispositivo» entre equipos
};
