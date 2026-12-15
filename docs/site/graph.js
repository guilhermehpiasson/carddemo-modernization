"use strict";

const graphColors = {
  programa: "#527dec", assembler: "#627695", copybook: "#9a72d9", dataset: "#1b9a83",
  transacao: "#e4a328", jcl: "#e16b54", proc: "#b95575", bms: "#2c9dc2", db2: "#75a34d", ims: "#a7835c",
};

function graphLegend() {
  return '<div class="chips">' + Object.entries(graphColors).map(([kind, color]) =>
    `<span class="badge"><span class="dot" style="background:${color}"></span>${TYPES[kind]}</span>`
  ).join("") + "</div>";
}

function graphPage() {
  return intro("Grafo interativo", "Dependências do legado", "Explore chamadas, COPYs, mapas de tela, datasets e execuções JCL. A vista inicial mostra as conexões diretas do fluxo de sign-on.") +
    '<h2 id="rede">Rede de dependências</h2><div class="graph-tools">' +
    '<input type="search" id="graph-query" autocomplete="off" list="graph-suggestions" placeholder="Buscar nó…" aria-label="Buscar nó por nome">' +
    '<datalist id="graph-suggestions"></datalist><button class="button" id="graph-find">Focar nó</button>' +
    '<button class="button" id="graph-overview" aria-pressed="false">Ver rede completa</button>' +
    '<button class="button" id="graph-fit">Restaurar zoom</button><button class="button" id="graph-labels" aria-pressed="true">Rótulos</button></div>' +
    '<div id="graph" role="region" aria-label="Grafo de dependências com arraste, pan e zoom"></div>' +
    '<p id="graph-status" class="counter" aria-live="polite"></p><div id="graph-detail" class="callout graph-detail" aria-live="polite"></div>' +
    '<h2 id="tipos-de-no">Tipos de nó</h2>' + graphLegend() +
    '<p class="caption">Passe o ponteiro para identificar um nó; clique para abrir as conexões no painel abaixo. Arraste para explorar e use a roda para aproximar. A busca e as fichas também são acessíveis pelo teclado.</p>';
}

function initGraph() {
  const box = document.getElementById("graph");
  const query = document.getElementById("graph-query");
  const status = document.getElementById("graph-status");
  const detail = document.getElementById("graph-detail");
  const overview = document.getElementById("graph-overview");
  const labelToggle = document.getElementById("graph-labels");
  const keyForLabel = new Map();
  const entries = Object.entries(entities);
  const nameCounts = new Map();
  entries.forEach(([, entity]) => nameCounts.set(entity.name, (nameCounts.get(entity.name) || 0) + 1));
  entries.sort(([, a], [, b]) => a.name.localeCompare(b.name)).forEach(([key, entity]) => {
    const value = nameCounts.get(entity.name) === 1 ? entity.name : `${entity.name} · ${TYPES[entity.kind]} · ${entity.source}`;
    keyForLabel.set(value, key);
  });
  document.getElementById("graph-suggestions").innerHTML = Array.from(keyForLabel.keys(), value =>
    `<option value="${esc(value)}"></option>`
  ).join("");
  let labels = true;
  let network = null;
  let nodes;
  let focus = "programa/COSGN00C";

  function select(key) {
    const e = entities[key];
    const related = adjacency.get(key) || [];
    detail.innerHTML = `<strong>${esc(e.name)}</strong> · ${TYPES[e.kind]} · ${related.length} relações · ${entityLink(key, "Abrir ficha")}` +
      (related.length ? '<div class="chips">' + Array.from(new Set(related.map(([neighbor]) => neighbor))).map(neighbor => entityLink(neighbor, null, "chip")).join("") + "</div>" : "");
  }

  function show(key) {
    focus = key;
    const nearby = key ? (adjacency.get(key) || []).map(([id]) => id) : Object.keys(entities);
    const ids = new Set(key ? [key, ...nearby] : nearby);
    const included = data.edges.filter(([from, to]) => ids.has(from) && ids.has(to));
    const font = getComputedStyle(document.documentElement).getPropertyValue("--text").trim();
    if (network) network.destroy();
    nodes = new vis.DataSet([...ids].map(id => {
      const entity = entities[id];
      return {
        id, label: labels ? entity.name : "", shape: "dot", size: id === key ? 23 : 11,
        title: `${esc(entity.name)} · ${TYPES[entity.kind]} (${(adjacency.get(id) || []).length} relações)`,
        color: {background: graphColors[entity.kind], border: graphColors[entity.kind],
          highlight: {background: graphColors[entity.kind], border: font}, hover: {background: graphColors[entity.kind], border: font}},
        font: {color: font, face: "system-ui", size: 13},
      };
    }));
    const links = new vis.DataSet(included.map(([from, to, title], index) =>
      ({id: index, from, to, title: esc(title), color: {color: "#8698b2", opacity: .58}, width: 1})));
    network = new vis.Network(box, {nodes, edges: links}, {
      layout: {randomSeed: 39, improvedLayout: false},
      physics: {stabilization: {iterations: key ? 180 : 360, fit: true}, barnesHut: {springLength: key ? 132 : 74, gravitationalConstant: -3000, avoidOverlap: .35}},
      interaction: {hover: true, tooltipDelay: 180, keyboard: {enabled: true, bindToWindow: false}},
      edges: {arrows: {to: {enabled: true, scaleFactor: .38}}, smooth: {enabled: false}},
    });
    network.once("stabilizationIterationsDone", () => network.setOptions({physics: false}));
    network.on("click", ({nodes: selected}) => {
      if (selected.length) select(selected[0]);
    });
    network.on("doubleClick", ({nodes: selected}) => {
      if (selected.length) show(selected[0]);
    });
    overview.setAttribute("aria-pressed", String(!key));
    overview.textContent = key ? "Ver rede completa" : "Voltar à vista inicial";
    status.textContent = `${ids.size} de ${entries.length} nós · ${included.length} relações em tela`;
    if (key) select(key);
    else detail.textContent = "Selecione um nó para ver suas dependências e abrir a ficha técnica.";
  }

  function find() {
    const search = normalize(query.value);
    if (!search) return show("programa/COSGN00C");
    const exact = keyForLabel.get(query.value);
    const match = exact || entries.find(([, e]) => normalize(e.name) === search)?.[0] ||
      Array.from(keyForLabel).find(([label]) => normalize(label).includes(search))?.[1];
    if (match) {
      query.value = entities[match].name;
      show(match);
    } else {
      status.textContent = "Nenhum nó encontrado. Tente outro identificador.";
    }
  }

  document.getElementById("graph-find").addEventListener("click", find);
  query.addEventListener("keydown", event => {
    if (event.key === "Enter") find();
  });
  document.getElementById("graph-fit").addEventListener("click", () => network.fit({animation: true}));
  overview.addEventListener("click", () => show(focus ? null : "programa/COSGN00C"));
  labelToggle.addEventListener("click", () => {
    labels = !labels;
    labelToggle.setAttribute("aria-pressed", String(labels));
    nodes.update(nodes.getIds().map(id => ({id, label: labels ? entities[id].name : ""})));
  });
  show(focus);
  return {
    destroy: () => network.destroy(),
    restyle: () => {
      const color = getComputedStyle(document.documentElement).getPropertyValue("--text").trim();
      nodes.update(nodes.getIds().map(id => ({id, font: {color, face: "system-ui", size: 13}})));
    },
  };
}
