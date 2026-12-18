// Corriente abajo · prototipo web (dos equipos en el mismo dispositivo)
(function () {
  "use strict";
  var C = window.CONFIG, $ = function (id) { return document.getElementById(id); };
  var SVGNS = "http://www.w3.org/2000/svg";

  // ------------------------------------------------------------------
  // Tablero esquemático propio (no es el mapa de Iconoclasistas)
  // ------------------------------------------------------------------
  var CUENCAS = {
    U: { nombre: "Río Uruguay", orgs: [1, 6] },
    N: { nombre: "Río Negro", orgs: [7, 12] },
    M: { nombre: "Laguna Merín", orgs: [13, 18] },
    P: { nombre: "Río de la Plata y Océano Atlántico", orgs: [19, 63] }
  };
  // tipo: fuente (donde se suelta), rio, acuifero, toma
  var NODOS = {
    bu: { t: "fuente", c: "U", x: 105, y: 62, n: "Bella Unión", act: ["arroz", "soja"] },
    py: { t: "fuente", c: "U", x: 120, y: 228, n: "Paysandú", act: ["soja", "tambo"] },
    fb: { t: "fuente", c: "U", x: 100, y: 300, n: "Fray Bentos", act: ["papelera"], ld: [-4, -14] },
    u1: { t: "rio", c: "U", x: 90, y: 120 }, u2: { t: "rio", c: "U", x: 82, y: 200 },
    u3: { t: "rio", c: "U", x: 72, y: 275 }, u4: { t: "rio", c: "U", x: 64, y: 345 },
    carmelo: { t: "toma", c: "U", x: 70, y: 410, n: "Carmelo" },

    rv: { t: "fuente", c: "N", x: 348, y: 108, n: "Rivera", act: ["forestacion", "mineria"] },
    tb: { t: "fuente", c: "N", x: 262, y: 160, n: "Tacuarembó", act: ["forestacion", "soja"] },
    pt: { t: "fuente", c: "N", x: 228, y: 232, n: "Paso de los Toros", act: ["papelera"] },
    n1: { t: "rio", c: "N", x: 305, y: 150 }, n2: { t: "rio", c: "N", x: 250, y: 205 },
    n3: { t: "rio", c: "N", x: 200, y: 262 }, n4: { t: "rio", c: "N", x: 178, y: 312 },
    mercedes: { t: "toma", c: "N", x: 140, y: 345, n: "Mercedes" },
    g1: { t: "acuifero", c: "N", x: 338, y: 158 }, g2: { t: "acuifero", c: "N", x: 285, y: 190 },
    pozotb: { t: "toma", c: "N", x: 318, y: 205, n: "Pozos Tacuarembó", vul: "niñez" },

    tt: { t: "fuente", c: "M", x: 378, y: 248, n: "Treinta y Tres", act: ["arroz"] },
    jb: { t: "fuente", c: "M", x: 300, y: 300, n: "J. Batlle y Ordóñez", act: ["forestacion", "soja"], ld: [-60, 22] },
    ls: { t: "fuente", c: "M", x: 470, y: 300, n: "Lascano arroz", act: ["arroz"] },
    m1: { t: "rio", c: "M", x: 360, y: 300 }, m2: { t: "rio", c: "M", x: 395, y: 330 }, m3: { t: "rio", c: "M", x: 452, y: 330 },
    lascano: { t: "toma", c: "M", x: 425, y: 350, n: "Lascano", vul: "niñez" },

    fl: { t: "fuente", c: "P", x: 232, y: 352, n: "Florida", act: ["tambo", "soja"] },
    mi: { t: "fuente", c: "P", x: 335, y: 392, n: "Minas", act: ["mineria", "tambo"] },
    sj: { t: "fuente", c: "P", x: 160, y: 405, n: "San José", act: ["soja", "tambo"] },
    p1: { t: "rio", c: "P", x: 250, y: 398 }, p2: { t: "rio", c: "P", x: 292, y: 410 }, p3: { t: "rio", c: "P", x: 190, y: 432 },
    ac: { t: "toma", c: "P", x: 228, y: 440, n: "Aguas Corrientes", vul: "gestante" },
    r1: { t: "acuifero", c: "P", x: 150, y: 440 },
    raigon: { t: "toma", c: "P", x: 168, y: 470, n: "Pozos Raigón" }
  };
  // rutas desde cada fuente hasta su toma
  var RUTAS = {
    bu: { rio: ["u1", "u2", "u3", "u4", "carmelo"] },
    py: { rio: ["u2", "u3", "u4", "carmelo"] },
    fb: { rio: ["u4", "carmelo"] },
    rv: { rio: ["n1", "n2", "n3", "n4", "mercedes"], acuifero: ["g1", "pozotb"] },
    tb: { rio: ["n2", "n3", "n4", "mercedes"], acuifero: ["g2", "pozotb"] },
    pt: { rio: ["n3", "n4", "mercedes"] },
    tt: { rio: ["m1", "m2", "lascano"] },
    jb: { rio: ["m1", "m2", "lascano"] },
    ls: { rio: ["m3", "lascano"] },
    fl: { rio: ["p1", "ac"] },
    mi: { rio: ["p2", "p1", "ac"] },
    sj: { rio: ["p3", "ac"], acuifero: ["r1", "raigon"] }
  };
  var CONT = {
    plaguicidas: { nombre: "Plaguicidas", color: "#d4553b" },
    nutrientes: { nombre: "Nutrientes", color: "#e8a33d" },
    fecal: { nombre: "Contaminación fecal", color: "#a0764a" },
    metales: { nombre: "Metales", color: "#b07ad8" },
    cianotoxinas: { nombre: "Cianotoxinas (floración)", color: "#7fd04f" }
  };
  var VUL = { "niñez": "Niñez cerca (escuela)", gestante: "Persona gestante" };
  var TOMAS = Object.keys(NODOS).filter(function (k) { return NODOS[k].t === "toma"; });

  // ------------------------------------------------------------------
  // Cartas de Naciente
  // ------------------------------------------------------------------
  var TIPOS_CARTA = {
    organizacion: { tipo: "Organización", objetivo: "ficha", texto: function (c) { return "Frena una ficha" + (c.cuenca ? " de la cuenca " + CUENCAS[c.cuenca].nombre : " de cualquier cuenca") + " en el río (no se mueve en la próxima ronda)."; } },
    comision: { tipo: "CRRH / Comisión de Cuenca", objetivo: null, texto: function () { return "Asesora y propone, pero no decide: sola no hace nada. La próxima carta que juegues este turno vale doble. No ocupa jugada."; } },
    humedales: { tipo: "Acción", nombre: "Defender humedales", objetivo: "tramo", texto: function () { return "Pon un humedal en un tramo de río: cada ficha que pase por ahí pierde " + C.cartas.humedales.fuerza + " de fuerza."; } },
    pastizales: { tipo: "Acción", nombre: "Cuidar pastizales", objetivo: "ficha", texto: function () { return "Una ficha en el río pierde " + C.cartas.pastizales.fuerza + " de fuerza."; } },
    nacientes: { tipo: "Acción", nombre: "Proteger nacientes", objetivo: "fuente", texto: function () { return "Una fuente no puede soltar fichas durante " + C.cartas.nacientes.rondas + " rondas."; } },
    monte: { tipo: "Acción", nombre: "Conservar monte nativo", objetivo: "cuenca", texto: function () { return "Todas las fichas en los ríos de una cuenca pierden " + C.cartas.monte.fuerza + " de fuerza."; } },
    informacion: { tipo: "Acción", nombre: "Democratizar la información", objetivo: null, texto: function () { return "Roba " + C.cartas.informacion.cartas + " cartas."; } },
    monitoreo: { tipo: "Acción", nombre: "Monitoreos participativos", objetivo: "toma", texto: function () { return "Una toma detecta a tiempo: frena " + C.cartas.monitoreo.escudo + " de fuerza de las próximas llegadas."; } },
    instituciones: { tipo: "Institución", nombre: "Resguardar el agua desde las instituciones públicas", objetivo: "fichaDebil", texto: function () { return "Elimina una ficha con fuerza " + C.cartas.instituciones.fuerzaMax + " o menos, también en el acuífero."; } },
    agroecologia: { tipo: "Institución", nombre: "Plan Nacional de Agroecología", objetivo: null, texto: function () { return "Durante " + C.cartas.agroecologia.rondas + " rondas, arroz y soja sueltan fichas con 1 de fuerza menos."; } }
  };
  function nombreCarta(c) {
    if (c.clase === "organizacion") return "Organización n.º " + c.num;
    if (c.clase === "comision") return "Comisión de Cuenca";
    return TIPOS_CARTA[c.clase].nombre;
  }
  var sigCarta = 1;
  function robarCarta() {
    var clases = Object.keys(C.cartas), total = 0;
    clases.forEach(function (k) { total += C.cartas[k].peso; });
    var r = Math.random() * total, clase = clases[0];
    for (var i = 0; i < clases.length; i++) { r -= C.cartas[clases[i]].peso; if (r < 0) { clase = clases[i]; break; } }
    var c = { id: sigCarta++, clase: clase };
    if (clase === "organizacion") {
      c.num = 1 + Math.floor(Math.random() * 82);
      c.cuenca = null;
      Object.keys(CUENCAS).forEach(function (k) { var o = CUENCAS[k].orgs; if (c.num >= o[0] && c.num <= o[1]) c.cuenca = k; });
    }
    return c;
  }

  // ------------------------------------------------------------------
  // Estado
  // ------------------------------------------------------------------
  var S, sel, sigFicha;
  function nuevaPartida() {
    sigFicha = 1;
    S = { ronda: 1, fase: "corriente", fichas: [], humedales: {}, bloqueos: {}, escudos: {}, carga: {}, efectos: {}, mano: [],
      jugadas: 0, bonus: false, agroecologia: 0, comodinUsado: false, soltadas: 0, log: [], fin: null };
    TOMAS.forEach(function (t) { S.carga[t] = {}; S.escudos[t] = 0; });
    while (S.mano.length < C.cartasEnMano) S.mano.push(robarCarta());
    sel = {};
    registrar("Empieza la partida. Corriente suelta su primera ficha.", "sis");
    pase("corriente");
  }
  function fichasEstaRonda() { return C.fichasPorRonda + (S.ronda >= C.rondaRefuerzo ? 1 : 0); }
  function registrar(t, cls) { S.log.unshift({ t: "R" + S.ronda + " · " + t, cls: cls || "" }); }

  // ------------------------------------------------------------------
  // Corriente
  // ------------------------------------------------------------------
  function fuentesPara(act) {
    return Object.keys(NODOS).filter(function (k) { var n = NODOS[k]; return n.t === "fuente" && n.act.indexOf(act) >= 0 && !(S.bloqueos[k] > 0); });
  }
  function soltar() {
    var a = C.actividades[sel.act], fz = a.fuerza;
    if ((sel.act === "arroz" || sel.act === "soja") && S.agroecologia > 0) fz -= 1;
    fz = Math.max(1, fz);
    var ruta = RUTAS[sel.fuente][sel.via];
    S.fichas.push({ id: sigFicha++, cont: sel.cont, fuerza: fz, ruta: ruta, pos: -1, via: sel.via, frenada: 0, origen: sel.fuente, act: sel.act });
    registrar(a.nombre + " en " + NODOS[sel.fuente].n + " suelta " + CONT[sel.cont].nombre.toLowerCase() + " (fuerza " + fz + ") por " + (sel.via === "rio" ? "el río" : "el acuífero") + ".", "c");
    S.soltadas++; sel = {};
    render();
  }
  function comodin(f) {
    f.cont = "cianotoxinas"; f.fuerza += C.comodinFuerzaExtra; S.comodinUsado = true; sel = {};
    registrar("Comodín: floración de cianobacterias. La ficha pasa a cianotoxinas con " + f.fuerza + " de fuerza.", "c");
    render();
  }

  // ------------------------------------------------------------------
  // Naciente
  // ------------------------------------------------------------------
  function multi() { return S.bonus ? 2 : 1; }
  function usarCarta(c, objetivo) {
    var m = multi(), nombre = nombreCarta(c);
    switch (c.clase) {
      case "comision":
        S.bonus = true; registrar(nombre + ": la próxima carta de este turno vale doble.", "n"); break;
      case "organizacion":
        objetivo.frenada += C.cartas.organizacion.rondas * m;
        registrar(nombre + " frena la ficha de " + CONT[objetivo.cont].nombre.toLowerCase() + (m > 1 ? " por 2 rondas." : "."), "n"); break;
      case "humedales":
        S.humedales[objetivo] = (S.humedales[objetivo] || 0) + C.cartas.humedales.fuerza * m;
        registrar("Humedal defendido en la cuenca " + CUENCAS[NODOS[objetivo].c].nombre + ".", "n"); break;
      case "pastizales":
        golpear(objetivo, C.cartas.pastizales.fuerza * m, nombre); break;
      case "nacientes":
        S.bloqueos[objetivo] = (S.bloqueos[objetivo] || 0) + C.cartas.nacientes.rondas * m;
        registrar("Nacientes protegidas: " + NODOS[objetivo].n + " no puede soltar fichas por " + S.bloqueos[objetivo] + " rondas.", "n"); break;
      case "monte":
        var afectadas = S.fichas.filter(function (f) { return f.via === "rio" && f.pos >= 0 && NODOS[f.ruta[f.pos]].c === objetivo; });
        registrar("Monte nativo conservado en " + CUENCAS[objetivo].nombre + ": " + afectadas.length + " ficha(s) pierden fuerza.", "n");
        afectadas.forEach(function (f) { golpear(f, C.cartas.monte.fuerza * m, null); }); break;
      case "informacion":
        for (var i = 0; i < C.cartas.informacion.cartas * m; i++) S.mano.push(robarCarta());
        registrar("Información democratizada: Naciente roba cartas.", "n"); break;
      case "monitoreo":
        S.escudos[objetivo] += C.cartas.monitoreo.escudo * m;
        registrar("Monitoreo participativo en " + NODOS[objetivo].n + ".", "n"); break;
      case "instituciones":
        S.fichas.splice(S.fichas.indexOf(objetivo), 1);
        registrar("Las instituciones públicas retiran una ficha de " + CONT[objetivo.cont].nombre.toLowerCase() + ".", "n"); break;
      case "agroecologia":
        S.agroecologia += C.cartas.agroecologia.rondas * m;
        registrar("Plan Nacional de Agroecología: arroz y soja sueltan fichas más débiles por " + S.agroecologia + " rondas.", "n"); break;
    }
    if (c.clase !== "comision") { S.jugadas++; S.bonus = false; }
    S.mano.splice(S.mano.indexOf(c), 1);
    sel = {};
    render();
  }
  function golpear(f, d, nombre) {
    f.fuerza -= d;
    if (nombre) registrar(nombre + ": la ficha pierde " + d + " de fuerza.", "n");
    if (f.fuerza <= 0) { S.fichas.splice(S.fichas.indexOf(f), 1); registrar("Una ficha de " + CONT[f.cont].nombre.toLowerCase() + " quedó neutralizada.", "n"); }
  }
  function objetivosDe(c) {
    var o = TIPOS_CARTA[c.clase].objetivo;
    if (o === "ficha") return S.fichas.filter(function (f) { return f.via === "rio" && (c.clase !== "organizacion" || !c.cuenca || NODOS[nodoDe(f)].c === c.cuenca); });
    if (o === "fichaDebil") return S.fichas.filter(function (f) { return f.fuerza <= C.cartas.instituciones.fuerzaMax * multi(); });
    if (o === "tramo") return Object.keys(NODOS).filter(function (k) { return NODOS[k].t === "rio"; });
    if (o === "fuente") return Object.keys(NODOS).filter(function (k) { return NODOS[k].t === "fuente"; });
    if (o === "toma") return TOMAS.slice();
    if (o === "cuenca") return Object.keys(CUENCAS);
    return null;
  }
  function nodoDe(f) { return f.pos < 0 ? f.origen : f.ruta[f.pos]; }

  // ------------------------------------------------------------------
  // Movimiento y llegadas
  // ------------------------------------------------------------------
  function resolverRonda() {
    registrar("Las fichas bajan por la cuenca.", "sis");
    S.fichas.slice().forEach(function (f) {
      if (S.fichas.indexOf(f) < 0) return;
      if (f.frenada > 0) { f.frenada--; return; }
      var pasos = f.via === "rio" ? C.velocidadRio : C.velocidadAcuifero;
      for (var i = 0; i < pasos; i++) {
        f.pos++;
        var n = f.ruta[f.pos];
        if (f.via === "rio" && S.humedales[n]) {
          f.fuerza -= S.humedales[n];
          if (f.fuerza <= 0) { S.fichas.splice(S.fichas.indexOf(f), 1); registrar("Un humedal frenó una ficha de " + CONT[f.cont].nombre.toLowerCase() + ".", "n"); return; }
        }
        if (NODOS[n].t === "toma") { llegada(f, n); return; }
      }
    });
    Object.keys(S.bloqueos).forEach(function (k) { if (S.bloqueos[k] > 0) S.bloqueos[k]--; });
    if (S.agroecologia > 0) S.agroecologia--;
    if (Object.keys(S.efectos).length >= C.efectosParaGanar) return terminar("corriente");
    if (S.ronda >= C.rondas) return terminar("naciente");
    S.ronda++; S.soltadas = 0; S.jugadas = 0; S.bonus = false;
    while (S.mano.length < C.cartasEnMano) S.mano.push(robarCarta());
    pase("corriente");
  }
  function llegada(f, toma) {
    S.fichas.splice(S.fichas.indexOf(f), 1);
    if (S.escudos[toma] > 0) {
      var q = Math.min(S.escudos[toma], f.fuerza); S.escudos[toma] -= q; f.fuerza -= q;
      if (f.fuerza <= 0) { registrar("El monitoreo en " + NODOS[toma].n + " detectó a tiempo una ficha de " + CONT[f.cont].nombre.toLowerCase() + ".", "n"); return; }
    }
    var cont = f.cont === "nutrientes" ? "cianotoxinas" : f.cont, peso = f.ruta.length <= C.cercaDeLaFuente ? 2 : 1;
    if (f.cont === "nutrientes") registrar("Los nutrientes llegan a " + NODOS[toma].n + " y provocan una floración de cianobacterias.", "c");
    S.carga[toma][cont] = (S.carga[toma][cont] || 0) + peso;
    registrar("Llegan " + CONT[cont].nombre.toLowerCase() + " a la toma de " + NODOS[toma].n + (peso > 1 ? " (cerca de la fuente: cuenta doble)" : "") + ".", "c");
    var nuevos = 0;
    C.efectos.forEach(function (e) {
      if (S.efectos[e.id] || (C.unEfectoPorLlegada && nuevos)) return;
      if (e.soloGestante && NODOS[toma].vul !== "gestante") return;
      var umbral = e.llegadas - (e.tipo === "crónico" && NODOS[toma].vul ? 1 : 0), carga = 0;
      e.contaminantes.forEach(function (c) { carga += S.carga[toma][c] || 0; });
      if (e.contaminantes.indexOf(cont) >= 0 && carga >= Math.max(1, umbral)) {
        S.efectos[e.id] = { toma: toma, ronda: S.ronda }; nuevos++;
        registrar("Efecto desbloqueado: " + e.nombre + " (" + e.tipo + ") en " + NODOS[toma].n + ".", "efecto");
      }
    });
  }
  function terminar(ganador) {
    S.fin = ganador; S.fase = "fin";
    registrar(ganador === "corriente" ? "Gana Corriente: desbloqueó " + C.efectosParaGanar + " efectos en salud." : "Gana Naciente: mantuvo a raya los efectos durante " + C.rondas + " rondas.", "sis");
    render();
  }

  // ------------------------------------------------------------------
  // Pantalla de pase
  // ------------------------------------------------------------------
  function pase(fase) {
    S.fase = fase; sel = {};
    if (!C.pantallaDePase) { render(); return; }
    var o = $("pase");
    o.querySelector("h2").textContent = fase === "corriente" ? "Turno de Corriente" : "Turno de Naciente";
    o.querySelector("h2").className = fase;
    o.querySelector("p").textContent = (fase === "corriente" ? "Ronda " + S.ronda + " de " + C.rondas + ". " : "") + "Pasa el dispositivo al equipo " + (fase === "corriente" ? "Corriente" : "Naciente") + ".";
    o.hidden = false; render();
  }
  $("pase-listo").addEventListener("click", function () { $("pase").hidden = true; });

  // ------------------------------------------------------------------
  // Dibujo
  // ------------------------------------------------------------------
  function el(tag, at, padre) { var e = document.createElementNS(SVGNS, tag); for (var k in at) e.setAttribute(k, at[k]); if (padre) padre.appendChild(e); return e; }
  var svg = $("tablero"), capaFija = el("g", {}, svg), capa = el("g", {}, svg);
  (function dibujarFijo() {
    // contorno esquemático
    el("path", { d: "M100 30 L160 42 L235 58 L300 92 L362 88 L410 160 L470 222 L520 292 L548 372 L505 435 L440 476 L380 494 L318 494 L258 488 L200 476 L132 468 L72 440 L52 380 L56 300 L66 220 L74 140 L82 72 Z", fill: "#111a1d", stroke: "#2c3a3f", "stroke-width": 2 }, capaFija);
    // acuíferos
    el("path", { d: "M300 110 Q360 130 350 190 Q330 225 290 215 Q262 200 270 165 Q280 120 300 110 Z", fill: "#17343a", stroke: "#2b6f78", "stroke-dasharray": "4 4" }, capaFija);
    el("path", { d: "M135 420 Q170 410 190 445 Q195 480 165 485 Q130 478 128 450 Z", fill: "#17343a", stroke: "#2b6f78", "stroke-dasharray": "4 4" }, capaFija);
    texto(capaFija, "Acuífero Guaraní", 225, 100, "#4fb3bf", 10);
    texto(capaFija, "Acuífero Raigón", 112, 500, "#4fb3bf", 10);
    // ríos
    Object.keys(RUTAS).forEach(function (k) {
      ["rio", "acuifero"].forEach(function (v) {
        var r = RUTAS[k][v]; if (!r) return;
        var pts = [k].concat(r).map(function (id) { return NODOS[id].x + "," + NODOS[id].y; }).join(" ");
        el("polyline", { points: pts, fill: "none", stroke: v === "rio" ? "#2b6f78" : "#2b6f78", "stroke-width": v === "rio" ? 5 : 2, "stroke-dasharray": v === "rio" ? "" : "3 5", "stroke-linecap": "round", "stroke-linejoin": "round", opacity: v === "rio" ? 0.9 : 0.8 }, capaFija);
      });
    });
    texto(capaFija, "RÍO URUGUAY", 20, 190, "#6f7d7b", 10, -90);
    texto(capaFija, "RÍO NEGRO", 200, 205, "#6f7d7b", 10, -45);
    texto(capaFija, "LAGUNA MERÍN", 455, 385, "#6f7d7b", 10);
    texto(capaFija, "RÍO DE LA PLATA", 210, 515, "#6f7d7b", 10);
  })();
  function texto(padre, t, x, y, color, size, rot) {
    var e = el("text", { x: x, y: y, fill: color, "font-size": size || 11, "font-family": "ui-monospace, Menlo, Consolas, monospace" }, padre);
    if (rot) e.setAttribute("transform", "rotate(" + rot + " " + x + " " + y + ")");
    e.textContent = t; return e;
  }

  function render() {
    while (capa.firstChild) capa.removeChild(capa.firstChild);
    var obj = objetivoActual();
    // humedales
    Object.keys(S.humedales).forEach(function (k) {
      var n = NODOS[k]; el("ellipse", { cx: n.x, cy: n.y, rx: 16, ry: 9, fill: "rgba(127,176,105,.25)", stroke: "#7fb069", "stroke-width": 2 }, capa);
    });
    // nodos
    Object.keys(NODOS).forEach(function (k) {
      var n = NODOS[k], elegible = obj && obj.tipo === "nodo" && obj.lista.indexOf(k) >= 0, g = el("g", { "class": "nodo" + (elegible ? " elegible" : "") }, capa);
      if (n.t === "fuente") {
        var bloq = S.bloqueos[k] > 0;
        el("rect", { x: n.x - 9, y: n.y - 9, width: 18, height: 18, fill: bloq ? "#1d2a1a" : "#1a2428", stroke: bloq ? "#7fb069" : "#d4553b", "stroke-width": 2 }, g);
        if (bloq) texto(g, "×" + S.bloqueos[k], n.x - 6, n.y + 4, "#7fb069", 10);
        var ld = n.ld || [12, 4]; texto(g, n.n, n.x + ld[0], n.y + ld[1], "#c9c3b4", 10);
      } else if (n.t === "toma") {
        el("rect", { x: n.x - 11, y: n.y - 11, width: 22, height: 22, fill: "#0d1214", stroke: "#4fb3bf", "stroke-width": 2.5 }, g);
        el("path", { d: "M" + (n.x - 5) + " " + (n.y - 5) + "h10l-2 11h-6z", fill: "#4fb3bf" }, g);
        var tot = 0; Object.keys(S.carga[k]).forEach(function (c) { tot += S.carga[k][c]; });
        texto(g, n.n + (tot ? " · carga " + tot : "") + (S.escudos[k] ? " · 🛡" + S.escudos[k] : ""), n.x + 14, n.y + 4, tot ? "#f0a090" : "#4fb3bf", 10);
        if (n.vul) texto(g, n.vul === "gestante" ? "gestante" : "niñez", n.x + 14, n.y + 15, "#e8a33d", 9);
      } else {
        el("circle", { cx: n.x, cy: n.y, r: n.t === "rio" ? 5 : 4, fill: n.t === "rio" ? "#4fb3bf" : "#2b6f78" }, g);
      }
      if (elegible) {
        el("circle", { cx: n.x, cy: n.y, r: 17, fill: "rgba(232,163,61,.12)", stroke: "#e8a33d", "stroke-width": 2, "class": "pulso" }, g);
        g.addEventListener("click", function () { obj.elegir(k); });
      }
    });
    // fichas (agrupadas por nodo)
    var porNodo = {};
    S.fichas.forEach(function (f) { var k = nodoDe(f); (porNodo[k] = porNodo[k] || []).push(f); });
    Object.keys(porNodo).forEach(function (k) {
      porNodo[k].forEach(function (f, i) {
        var n = NODOS[k], x = n.x + (i - (porNodo[k].length - 1) / 2) * 15, y = n.y - 16;
        var elegible = obj && obj.tipo === "ficha" && obj.lista.indexOf(f) >= 0;
        var g = el("g", { "class": "ficha" + (elegible ? " elegible" : "") }, capa);
        if (elegible) { el("circle", { cx: x, cy: y, r: 12, fill: "none", stroke: "#e8a33d", "stroke-width": 2, "class": "pulso" }, g); g.addEventListener("click", function () { obj.elegir(f); }); }
        el("circle", { cx: x, cy: y, r: 8, fill: CONT[f.cont].color, stroke: f.via === "acuifero" ? "#4fb3bf" : "#0d1214", "stroke-width": f.via === "acuifero" ? 2.5 : 1.5 }, g);
        var t = texto(g, String(f.fuerza), x - 3, y + 3.5, "#0d1214", 10); t.setAttribute("font-weight", "bold");
        if (f.frenada) texto(g, "⏸", x + 6, y - 6, "#7fb069", 10);
      });
    });
    hud(); panel(); efectosPanel(); bitacora();
  }

  function hud() {
    $("h-ronda").textContent = S.ronda + "/" + C.rondas;
    $("h-turno").textContent = S.fase === "corriente" ? "Corriente" : S.fase === "naciente" ? "Naciente" : "Fin";
    $("h-turno").className = S.fase;
    var protegidas = TOMAS.filter(function (t) { return !Object.keys(S.carga[t]).length; }).length;
    $("h-tomas").textContent = protegidas + "/" + TOMAS.length;
    $("h-efectos").textContent = Object.keys(S.efectos).length + "/" + C.efectosParaGanar;
  }

  // qué se puede elegir en el tablero ahora
  function objetivoActual() {
    if (S.fase === "corriente" && sel.act && !sel.fuente) return { tipo: "nodo", lista: fuentesPara(sel.act), elegir: function (k) { sel.fuente = k; elegirAuto(); render(); } };
    if (S.fase === "corriente" && sel.comodin) return { tipo: "ficha", lista: S.fichas.filter(function (f) { return f.cont === "nutrientes"; }), elegir: comodin };
    if (S.fase === "naciente" && sel.carta) {
      var o = TIPOS_CARTA[sel.carta.clase].objetivo, lista = objetivosDe(sel.carta);
      if (o === "ficha" || o === "fichaDebil") return { tipo: "ficha", lista: lista, elegir: function (f) { usarCarta(sel.carta, f); } };
      if (o === "tramo" || o === "fuente" || o === "toma") return { tipo: "nodo", lista: lista, elegir: function (k) { usarCarta(sel.carta, k); } };
    }
    return null;
  }
  function elegirAuto() {
    var a = C.actividades[sel.act];
    if (a.contaminantes.length === 1) sel.cont = a.contaminantes[0];
    if (sel.fuente && !RUTAS[sel.fuente].acuifero) sel.via = "rio";
  }

  function boton(txt, fn, cls, dis) { var b = document.createElement("button"); b.type = "button"; b.innerHTML = txt; if (cls) b.className = cls; if (dis) b.disabled = true; b.addEventListener("click", fn); return b; }
  function panel() {
    var p = $("panel"); p.innerHTML = "";
    var h = document.createElement("div"); h.className = "instruccion"; p.appendChild(h);
    if (S.fase === "fin") {
      h.innerHTML = "<b class='" + S.fin + "'>" + (S.fin === "corriente" ? "Gana Corriente" : "Gana Naciente") + "</b><br>" +
        (S.fin === "corriente" ? "Los contaminantes llegaron a las tomas y desbloquearon " + Object.keys(S.efectos).length + " efectos en salud." : "Las organizaciones, acciones e instituciones mantuvieron a raya los efectos en salud.") +
        "<br><span class='suave'>Para conversar: ¿qué actividad y qué cuenca pesaron más? ¿Qué cartas funcionaron mejor? El juego habla de riesgo poblacional, no de causalidad individual.</span>";
      p.appendChild(boton("Jugar de nuevo", nuevaPartida, "principal"));
      return;
    }
    if (S.fase === "corriente") {
      var faltan = fichasEstaRonda() - S.soltadas;
      if (sel.comodin) { h.innerHTML = "<b class='corriente'>Comodín</b>: toca en el tablero una ficha de nutrientes."; p.appendChild(boton("Cancelar", function () { sel = {}; render(); })); return; }
      if (faltan <= 0) {
        h.innerHTML = "<b class='corriente'>Corriente</b> ya soltó sus fichas de esta ronda.";
        p.appendChild(boton("Pasar a Naciente", function () { pase("naciente"); }, "principal"));
        return;
      }
      if (!sel.act) {
        h.innerHTML = "<b class='corriente'>Corriente</b> · ronda " + S.ronda + ": elige una actividad (" + faltan + " ficha" + (faltan > 1 ? "s" : "") + " por soltar).";
        var g = document.createElement("div"); g.className = "opciones";
        Object.keys(C.actividades).forEach(function (k) {
          var a = C.actividades[k], n = fuentesPara(k).length;
          g.appendChild(boton(a.nombre + "<small>" + a.contaminantes.map(function (c) { return CONT[c].nombre.toLowerCase(); }).join(" o ") + " · fuerza " + a.fuerza + "</small>", function () { sel = { act: k }; elegirAuto(); render(); }, "act", !n));
        });
        p.appendChild(g);
        if (!S.comodinUsado && S.fichas.some(function (f) { return f.cont === "nutrientes"; }))
          p.appendChild(boton("Comodín: floración de cianobacterias (una vez por partida)", function () { sel = { comodin: true }; render(); }, "comodin"));
        return;
      }
      if (!sel.fuente) {
        h.innerHTML = "<b class='corriente'>" + C.actividades[sel.act].nombre + "</b>: toca en el tablero dónde se suelta (cuadrados con borde amarillo).";
        p.appendChild(boton("Volver", function () { sel = {}; render(); }));
        return;
      }
      if (!sel.cont) {
        h.innerHTML = "¿Qué suelta " + C.actividades[sel.act].nombre.toLowerCase() + " en " + NODOS[sel.fuente].n + "?";
        var g2 = document.createElement("div"); g2.className = "opciones";
        C.actividades[sel.act].contaminantes.forEach(function (c) { g2.appendChild(boton("<i style='background:" + CONT[c].color + "'></i>" + CONT[c].nombre, function () { sel.cont = c; render(); })); });
        p.appendChild(g2); return;
      }
      if (!sel.via) {
        h.innerHTML = "¿Por dónde baja? El acuífero es lento, pero no perdona: las organizaciones y los humedales no lo frenan.";
        var g3 = document.createElement("div"); g3.className = "opciones";
        g3.appendChild(boton("Por el río <small>rápido</small>", function () { sel.via = "rio"; render(); }));
        g3.appendChild(boton("Por el acuífero <small>lento, difícil de frenar</small>", function () { sel.via = "acuifero"; render(); }));
        p.appendChild(g3); return;
      }
      h.innerHTML = "<b class='corriente'>" + C.actividades[sel.act].nombre + "</b> en " + NODOS[sel.fuente].n + " suelta <b>" + CONT[sel.cont].nombre.toLowerCase() + "</b> por " + (sel.via === "rio" ? "el río" : "el acuífero") + ".";
      p.appendChild(boton("Soltar ficha", soltar, "principal"));
      p.appendChild(boton("Cambiar", function () { sel = {}; render(); }));
      return;
    }
    // Naciente
    var quedan = C.jugadasPorTurno - S.jugadas;
    if (sel.carta) {
      var o = TIPOS_CARTA[sel.carta.clase].objetivo, lista = objetivosDe(sel.carta);
      h.innerHTML = "<b class='naciente'>" + nombreCarta(sel.carta) + "</b>" + (S.bonus ? " (vale doble)" : "") + ": " +
        ({ ficha: "toca una ficha en el río", fichaDebil: "toca una ficha débil", tramo: "toca un tramo de río", fuente: "toca una fuente", toma: "toca una toma", cuenca: "elige una cuenca" }[o] || "") + ".";
      if (o === "cuenca") { var g4 = document.createElement("div"); g4.className = "opciones"; lista.forEach(function (k) { g4.appendChild(boton(CUENCAS[k].nombre, function () { usarCarta(sel.carta, k); })); }); p.appendChild(g4); }
      if (!lista.length) h.innerHTML += "<br><span class='suave'>No hay a quién aplicarla ahora.</span>";
      p.appendChild(boton("Elegir otra carta", function () { sel = {}; render(); }));
      return;
    }
    h.innerHTML = "<b class='naciente'>Naciente</b> · te queda" + (quedan === 1 ? "" : "n") + " " + quedan + " jugada" + (quedan === 1 ? "" : "s") + (S.bonus ? " · la próxima carta vale doble" : "") + ". Después, las fichas bajan.";
    var m = document.createElement("div"); m.className = "mano";
    S.mano.forEach(function (c) {
      var T = TIPOS_CARTA[c.clase], sinObjetivo = T.objetivo === null, lista = objetivosDe(c), puede = c.clase === "comision" ? !S.bonus : quedan > 0 && (sinObjetivo || (lista && lista.length));
      var b = boton("<span class='tipo'>" + T.tipo + (c.cuenca ? " · " + CUENCAS[c.cuenca].nombre : c.clase === "organizacion" ? " · nacional" : "") + "</span><b>" + nombreCarta(c) + "</b><span>" + T.texto(c) + "</span>",
        function () { if (sinObjetivo) usarCarta(c, null); else { sel = { carta: c }; render(); } }, "carta " + c.clase, !puede);
      m.appendChild(b);
    });
    p.appendChild(m);
    p.appendChild(boton("Terminar turno: las fichas bajan", function () { resolverRonda(); if (S.fase !== "fin") render(); }, "principal"));
  }
  function efectosPanel() {
    var h = "<h3>Efectos en salud <span class='borrador'>borrador</span></h3><ul>";
    C.efectos.forEach(function (e) {
      var u = S.efectos[e.id];
      h += "<li class='" + (u ? "on" : "") + "'><span>" + e.nombre + "</span><small>" + e.tipo + " · " + e.contaminantes.map(function (c) { return CONT[c].nombre.split(" ")[0].toLowerCase(); }).join(", ") +
        " · " + e.llegadas + " llegada" + (e.llegadas > 1 ? "s" : "") + (e.soloGestante ? " · solo gestante" : "") + (u ? " · " + NODOS[u.toma].n : "") + "</small></li>";
    });
    $("efectos").innerHTML = h + "</ul><p class='suave'>Niñez y gestantes: los crónicos se desbloquean con 1 llegada menos. Riesgo poblacional, no causalidad individual.</p>";
  }
  function bitacora() { $("bitacora").innerHTML = S.log.slice(0, 40).map(function (l) { return "<li class='" + l.cls + "'>" + l.t + "</li>"; }).join(""); }

  $("btn-reglas").addEventListener("click", function () { $("reglas").hidden = !$("reglas").hidden; });
  $("btn-empezar").addEventListener("click", function () { $("inicio").hidden = true; nuevaPartida(); });
  $("btn-nueva").addEventListener("click", function () { if (confirm("¿Empezar una partida nueva?")) nuevaPartida(); });
  window.__JUEGO__ = { estado: function () { return S; } };   // para pruebas
})();
