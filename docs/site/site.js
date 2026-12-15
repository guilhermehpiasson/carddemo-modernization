"use strict";

const data = window.CARDDEMO;
const {entities, summary, docs} = data;
const TYPES = {
  programa: "Programa COBOL", assembler: "Rotina Assembler", copybook: "Copybook", bms: "Mapa BMS",
  jcl: "Job JCL", proc: "PROC JCL", dataset: "Dataset", transacao: "Transação CICS",
  db2: "Tabela DB2", ims: "Definição IMS",
};
const SECTIONS = [
  ["Explorar", [["inicio", "Visão geral"], ["arvore", "Visão em árvore"], ["fluxos", "Fluxos"], ["operacoes", "Operações"]]],
  ["Referência", [["tecnica", "Documentação técnica"], ["copybooks", "Relatório de copybooks"], ["legenda", "Legenda"], ["grafo", "Grafo interativo"]]],
  ["Modernizar", [["modernizacao", "Modernização"], ["equivalencia", "Equivalência funcional"], ["solucao", "Desenho de solução"], ["epicos", "Épicos e histórias"]]],
];
const TITLES = Object.fromEntries(SECTIONS.flatMap(([, pages]) => pages));
const LIST = Object.entries(entities).sort(([, a], [, b]) => a.name.localeCompare(b.name, "pt-BR"));
const lookup = Object.fromEntries(LIST.map(([key, e]) => [`${e.kind}:${e.name}`, key]));
const sourceKeys = new Map(LIST.filter(([, e]) => !["dataset", "transacao"].includes(e.kind)).map(([key, e]) => [e.source, key]));
const adjacency = new Map();
for (const [from, to, label] of data.edges) {
  if (!adjacency.has(from)) adjacency.set(from, []);
  if (!adjacency.has(to)) adjacency.set(to, []);
  adjacency.get(from).push([to, label, true]);
  adjacency.get(to).push([from, label, false]);
}

function esc(value) {
  return String(value ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"})[c]);
}

function normalize(value) {
  return String(value).normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase().trim();
}

const code = value => value ? `<code>${esc(value)}</code>` : "—";
const byKind = (...kinds) => LIST.filter(([, e]) => kinds.includes(e.kind));
const route = key => "#ficha/" + encodeURIComponent(key);
const entityLink = (key, label, css) => key && entities[key]
  ? `<a ${css ? `class="${css}"` : ""} href="${route(key)}">${esc(label || entities[key].name)}</a>`
  : esc(label || "—");
const fileUrl = path => "../../legacy-carddemo/" + path.split("/").map(encodeURIComponent).join("/");
const sourceLink = (path, label = path, line = null) =>
  `<a href="${fileUrl("app/" + path)}${line ? "#L" + line : ""}">${esc(label)}</a>`;
const doc = (id, label) => `<a href="../${docs[id]}">${esc(label || "Documento " + id)}</a>`;
const badge = (label, value) => `<span class="badge"><b>${esc(label)}</b> ${value}</span>`;
const lineBadge = (path, line) => line ? badge("Fonte", sourceLink(path, "L" + line, line)) : "—";
const empty = (message = "Não identificado na extração estática.") => `<p class="muted">${esc(message)}</p>`;
const links = keys => keys.length ? '<div class="chips">' + keys.map(key => entityLink(key, null, "chip")).join("") + "</div>" : "";
const getKey = (kind, name) => lookup[`${kind}:${name}`];
const named = (kind, name) => entityLink(getKey(kind, name), name);
const count = n => n.toLocaleString("pt-BR");

function intro(title, eyebrow, lead) {
  return `<span class="eyebrow">${esc(eyebrow)}</span><h1>${esc(title)}</h1><p class="lead">${esc(lead)}</p>`;
}

function table(headers, rows, filter = false, id = "rows") {
  if (!rows.length) return empty();
  const controls = filter ? `<div class="table-filter"><input type="search" data-filter="${id}" aria-label="Filtrar tabela" placeholder="Filtrar por nome, módulo ou destino…"><span class="counter" aria-live="polite">${count(rows.length)} itens</span></div>` : "";
  return controls + `<div class="wrap-table"><table id="${id}" class="${filter ? "record-list" : ""}"><thead><tr>${headers.map(h => `<th scope="col">${esc(h)}</th>`).join("")}</tr></thead>
    <tbody>${rows.map(row => "<tr>" + row.map(cell => `<td>${cell ?? "—"}</td>`).join("") + "</tr>").join("")}</tbody></table></div>`;
}

function stats() {
  const c = summary.counts;
  return '<div class="stats">' + [[c.cobol_programs, "Programas COBOL"], [c.copybooks, "Copybooks"],
    [byKind("transacao").length, "Transações CICS"], [c.jcl_jobs, "Jobs JCL"]].map(([n, label]) =>
    `<div class="stat"><strong>${count(n)}</strong><span>${label}</span></div>`).join("") + "</div>";
}

function flow(items) {
  return '<div class="flow">' + items.map(([label, href]) => href
    ? `<a class="flow-node" href="${href}">${esc(label)}</a>`
    : `<span class="flow-node">${esc(label)}</span>`).join('<span class="flow-arrow" aria-label="leva a">→</span>') + "</div>";
}

function miniFlow(...nodes) {
  return flow(nodes.map(node => Array.isArray(node) ? [node[1], route(node[0])] : [node]));
}

function diagram(id, label, height, boxes, edges, groups = []) {
  return `<figure class="blueprint"><svg viewBox="0 0 808 ${height}" role="img" aria-labelledby="${id}-title">
  <title id="${id}-title">${esc(label)}</title>
  <defs><marker id="${id}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="var(--accent)"/></marker></defs>
  ${groups.map(([x,y,width,h,text]) => `<rect class="diagram-group" x="${x}" y="${y}" width="${width}" height="${h}" rx="13"/><text class="diagram-kicker" x="${x+12}" y="${y+19}">${esc(text)}</text>`).join("")}
  ${edges.map(([d, both]) => `<path class="diagram-edge" d="${d}" marker-end="url(#${id}-arrow)" ${both ? `marker-start="url(#${id}-arrow)"` : ""}/>`).join("")}
  ${boxes.map(([x,y,w,name,note,legacy]) => `<rect class="diagram-node${legacy ? " diagram-current" : ""}" x="${x}" y="${y}" width="${w}" height="54" rx="8"/>
    <text class="diagram-text" x="${x+w/2}" y="${y+22}" text-anchor="middle">${esc(name)}</text>
    <text class="diagram-note" x="${x+w/2}" y="${y+39}" text-anchor="middle">${esc(note)}</text>`).join("")}
  </svg></figure>`;
}

function currentArchitecture() {
  return diagram("legado", "Terminal e clientes MQ acionam CICS; CICS e jobs batch usam VSAM, DB2 e IMS. O agendador submete os jobs.", 282, [
    [18,30,160,"Terminal 3270","Operador · telas BMS",true],
    [18,110,160,"POS / sistemas","Requisições IBM MQ",true],
    [18,190,160,"CA-7 / Control-M","Agendamento em z/OS",true],
    [240,30,180,"CICS · COBOL","BMS, COMMAREA, XCTL",true],
    [240,110,180,"IBM MQ","Filas de entrada e saída",true],
    [240,190,180,"JCL / JES","Jobs, PROCs e utilitários",true],
    [549,68,230,"VSAM · DB2 · IMS","Arquivos, tabelas e hierarquia",true],
    [549,190,230,"Sequenciais / GDG","Extratos, relatórios e backups",true],
  ], [["M178 57H240"], ["M178 137H240", true], ["M178 217H240"], ["M330 110V84", true],
    ["M420 57H481V91H549"], ["M420 208H489V108H549"], ["M420 225H549"]]);
}

function proposedArchitecture() {
  return diagram("aws", "Solução proposta: CloudFront e Cognito, VPC com ALB e ECS em EC2 Auto Scaling, Aurora e Amazon MQ; Step Functions aciona tarefas e S3 armazena artefatos.", 438, [
    [25,18,202,"CloudFront + Amazon S3","Interface React / TypeScript"],
    [293,18,202,"Amazon Cognito","OIDC / grupos de acesso"],
    [637,18,145,"Clientes e POS","Mensagens externas"],
    [34,140,176,"Application Load Balancer","Roteamento HTTPS"],
    [243,140,353,"Serviços ECS · Spring Boot","Contas, cartões, transações, fraude e usuários"],
    [243,236,353,"Tarefas ECS · Spring Batch","Postagem, juros, extratos, relatórios, ETL e expurgo"],
    [34,236,176,"Amazon Aurora","PostgreSQL compatível · Multi-AZ"],
    [633,140,142,"Amazon MQ","Requisição / resposta"],
    [26,364,184,"AWS Step Functions","EventBridge · ECS RunTask"],
    [243,364,353,"Amazon ECR · CloudWatch","Imagens e observabilidade"],
    [633,364,142,"Amazon S3","Extratos, relatórios, GDG"],
  ], [["M126 72V140"], ["M394 72V82H165V140"], ["M709 72V140", true],
    ["M210 167H243"], ["M596 167H633",true], ["M355 194V213H173V236"],
    ["M243 265H210"], ["M210 390H224V285H243"], ["M419 364V290"],
    ["M596 263H704V364"]],
    [[18,96,772,227,"VPC · MULTI-AZ"],
     [231,113,378,188,"CLUSTER ECS SOBRE EC2 AUTO SCALING  ·  SUB-REDES PRIVADAS"]]);
}

function homePage() {
  return `<div class="hero"><span class="eyebrow">CardDemo · Guia do repositório</span><h1>Visão geral</h1>
      <p>Do mainframe à AWS: explore o que o CardDemo executa hoje e como preservar seu comportamento em contêineres Java sobre Amazon EC2.</p>
      <div class="hero-actions"><a class="button primary" href="#fluxos">Explorar fluxos</a><a class="button" href="#solucao">Ver desenho de solução</a></div></div>
    ${stats()}
    <h2 id="resumo">Resumo</h2><p>O núcleo do CardDemo usa COBOL, CICS e VSAM para autenticação, contas, cartões, transações, pagamento de fatura e administração. A malha JCL cuida da postagem, dos juros, dos extratos, dos relatórios e das cargas.</p>
    <div class="tiles"><div class="tile"><h3>CICS online</h3><p>O terminal 3270 apresenta telas BMS. O estado entre interações é passado em <code>COMMAREA</code>.</p></div>
    <div class="tile"><h3>Processamento batch</h3><p>Jobs JCL e PROCs ligam programas, utilitários e datasets. CA-7 e Control-M registram condições de agendamento.</p></div></div>
    <h2 id="tecnologias">Tecnologias e módulos</h2>
    ${table(["Módulo", "Escopo", "Programas"], [
      ["core", "COBOL, CICS/BMS, VSAM, JCL e Assembler", count(summary.programs_by_module.core)],
      ["app-authorization-ims-db2-mq", "Autorizações e fraude com IMS HIDAM, DB2 e IBM MQ", count(summary.programs_by_module["app-authorization-ims-db2-mq"])],
      ["app-transaction-type-db2", "Catálogo de tipos de transação com SQL estático DB2", count(summary.programs_by_module["app-transaction-type-db2"])],
      ["app-vsam-mq", "Consultas de conta e data por IBM MQ", count(summary.programs_by_module["app-vsam-mq"])],
    ])}
    <h2 id="arquitetura">Arquitetura legada</h2>${currentArchitecture()}
    <h2 id="fontes">Fontes</h2><p>Documentação e catálogos locais, processados a partir do código-fonte do repositório. O cenário EC2 deste site é uma proposta, não infraestrutura existente.</p>
    <ul>${Object.keys(docs).map(id => `<li>${doc(id, docs[id])}</li>`).join("")}</ul>`;
}

function treePage() {
  function branch(tree, path = []) {
    return "<ul>" + Object.entries(tree).map(([name, child]) => {
      const parts = [...path, name];
      const local = parts.join("/");
      const key = local.startsWith("app/") && sourceKeys.get(local.slice(4));
      if (child === null) return `<li><a href="${fileUrl(local)}">${esc(name)}</a>${key ? " · " + entityLink(key, "Ficha") : ""}</li>`;
      return `<li><details ${path.length === 0 && name === "app" ? "open" : ""}><summary>${esc(name)}/</summary>${branch(child, parts)}</details></li>`;
    }).join("") + "</ul>";
  }
  return intro("Visão em árvore", "Organização do código-fonte", "Abra as pastas para navegar pelos módulos e artefatos originais. Onde existe ficha técnica, ela aparece ao lado do arquivo.") +
    '<h2 id="repositorio">Repositório</h2><ul><li><a href="../../README.md">README.md</a></li><li><a href="../">docs/</a> — guias de engenharia reversa, catálogos e este site</li>' +
    '<li><a href="../../tools/generate_site.py">tools/</a> — scripts de extração e geração</li></ul><h2 id="fontes-legadas">legacy-carddemo/</h2><div class="tree">' +
    branch(data.tree) + "</div>";
}

function flowPage() {
  const tr = (id, title = id) => [getKey("transacao", id), title];
  const job = name => getKey("jcl", name) ? [name, route(getKey("jcl", name))] : [name];
  const report = data.report_submission;
  return intro("Fluxos", "Do acionamento à saída", "Navegue pelo online CICS, pelas integrações por fila e pela malha batch. As setas mostram a sequência ou dependência documentada, não uma execução observada.") +
    `<h2 id="online">Online · CICS</h2>
    <p>O sign-on <code>CC00</code> direciona o usuário ao menu regular ou administrativo. Nos fluxos de tela, o CICS envia o mapa, retorna com <code>TRANSID</code> e <code>COMMAREA</code>, e recebe a próxima interação.</p>
    ${miniFlow("Terminal 3270", tr("CC00", "CC00 · Login"), tr("CM00", "CM00 · Menu de usuário"))}
    ${miniFlow(tr("CC00"), tr("CA00", "CA00 · Menu administrativo"))}
    ${table(["Origem", "Função", "Destino"], [
      [named("transacao", "CM00"), "Contas", ["CAVW", "CAUP"].map(x => named("transacao", x)).join(" · ")],
      [named("transacao", "CM00"), "Cartões", named("transacao", "CCLI") + " → " + named("transacao", "CCDL") + " ou " + named("transacao", "CCUP")],
      [named("transacao", "CM00"), "Transações", named("transacao", "CT00") + " → " + named("transacao", "CT01") + "; inclusão: " + named("transacao", "CT02")],
      [named("transacao", "CM00"), "Pagamento e relatório", named("transacao", "CB00") + " · " + named("transacao", "CR00")],
      [named("transacao", "CA00"), "Administração de usuários", ["CU00","CU01","CU02","CU03"].map(x => named("transacao", x)).join(" · ")],
      [named("transacao", "CA00"), "Tipos de transação (opcional)", ["CTLI","CTTU"].map(x => named("transacao", x)).join(" · ")],
    ], false, "online-branches")}
    <h3>Submissão de relatório</h3>
    ${flow([
      ["CR00 · Selecionar período", route(getKey("transacao", "CR00"))],
      ["TDQ JOBS"], ["Leitor interno (INTRDR)"],
      [report.name + " · Job gerado no COBOL", fileUrl("app/" + report.source) + "#L" + report.line],
      [entities[report.proc].name + " · PROC de relatório", route(report.proc)],
    ])}
    <h3>Integrações opcionais</h3>
    ${miniFlow("POS / IBM MQ", tr("CP00", "CP00 · Autorizar"), "Consultar VSAM e persistir IMS", "Responder por MQ")}
    ${miniFlow(tr("CPVS", "CPVS · Resumo IMS"), tr("CPVD", "CPVD · Detalhe"), [getKey("programa", "COPAUS2C"), "LINK COPAUS2C · Fraude DB2"])}
    <p>O módulo VSAM/MQ recebe <code>ACCT</code> ou <code>DATE</code>, processa em ${named("transacao", "CDRA")} ou ${named("transacao", "CDRD")} e devolve a resposta ao consumidor.</p>
    <h3>Transações cadastradas</h3>
    ${table(["Transação", "Programa", "Módulo", "Mapa referenciado"], byKind("transacao").map(([key, e]) => [entityLink(key), entityLink(e.program, e.program_name) + (e.program ? "" : " (sem fonte)"), esc(e.module), code(e.map_ref)]), true, "flow-transactions")}
    <h2 id="batch">Batch · JCL</h2>
    <h3>CA-7 · cadeia de postagem</h3>
    ${flow(["CLOSEFIL", "CBPAUP0J", "POSTTRAN", "WAITSTEP", "OPENFIL"].map(job))}
    <details><summary>Gatilhos listados em CardDemo.ca7</summary>
    ${table(["Origem", "Destino", "SCHID"], data.ca7.map(([from, to, id]) => [named("jcl", from), named("jcl", to), esc(id)]), false, "ca7-list")}</details>
    <h3>Control-M · condições por pasta</h3>
    ${Object.entries(data.controlm).map(([folder, edges]) => `<details><summary>${esc(folder)}</summary>
      ${edges.map(([from, to]) => flow([job(from), job(to)])).join("") || empty("Sem par INCOND/OUTCOND identificado na pasta.")}</details>`).join("")}
    <h3>Script de lote de exemplo</h3><p>A sequência abaixo é a ordem de submissão do script; não representa confirmação de conclusão de cada job.</p>
    ${flow(data.batch_script.map(key => [entities[key].name, route(key)]))}
    <h3>Jobs e passos</h3>
    ${table(["Job", "Passos", "PGM / PROC", "Datasets identificados"], byKind("jcl").map(([key, e]) =>
      [entityLink(key), count(e.definition.steps_count), esc([...e.definition.programs, ...e.definition.procs].join(", ")), count(e.definition.datasets.length)]), true, "flow-jobs")}
    <p class="caption">Fontes: ${doc("05", "CICS/BMS")}, ${doc("06", "batch")}, ${doc("07", "módulos opcionais")},
    ${sourceLink("scheduler/CardDemo.ca7", "CA-7")}, ${sourceLink("scheduler/CardDemo.controlm", "Control-M")} e <a href="${fileUrl("scripts/run_full_batch.sh")}">script de lote</a>.</p>`;
}

function accessResources(e, direction) {
  const values = new Set(e.accesses.filter(row => row[1] === direction).map(row => row[3]));
  return values.size ? [...values].map(code).join(" ") : "—";
}

function operationsPage() {
  const opRow = (key, e, label = entityLink(key)) => [label, esc(e.purpose), accessResources(e, "Entrada"), accessResources(e, "Saída")];
  return intro("Operações", "Contratos e regras legadas", "Identifique o que cada transação ou programa recebe, consulta e produz. Abra uma ficha para ver a instrução e a linha de origem.") +
    '<div class="callout">Entrada e saída refletem operações identificadas no fonte. Valores dinâmicos aparecem como variáveis; o JCL vincula DDs batch aos datasets. Um traço não prova ausência de acesso.</div>' +
    '<h2 id="por-transacao">Por transação CICS</h2>' +
    table(["Transação / programa", "Regra ou finalidade", "Entrada / leitura", "Saída / gravação"],
      byKind("transacao").map(([key, e]) => {
        const label = entityLink(key) + " · " + entityLink(e.program, e.program_name);
        return e.program ? opRow(e.program, entities[e.program], label) : [label, "Definido no CSD, sem COBOL no repositório.", "—", "—"];
      }), true, "ops-transactions") +
    '<h2 id="por-programa">Por programa COBOL</h2>' +
    table(["Programa", "Regra ou finalidade", "Entrada / leitura", "Saída / gravação"],
      byKind("programa").map(([key, e]) => opRow(key, e)), true, "ops-programs") +
    `<p class="caption">Fontes: ${doc("02", "operações de middleware")}, ${doc("03", "fichas COBOL")}, ${doc("05", "transações")} e ${doc("07", "módulos opcionais")}.</p>`;
}

function indexPage() {
  return intro("Documentação técnica", "Inventário navegável", "Consulte as fichas dos artefatos legados por categoria ou use a busca para ir direto a um identificador.") +
    Object.entries(TYPES).map(([kind, type]) =>
      `<h2 id="tipo-${kind}">${type}</h2>${table(["Artefato", "Fonte", "Módulo"], byKind(kind).map(([key, e]) =>
        [entityLink(key), sourceLink(e.source), esc(e.definition?.module || e.module || "—")]), true, "index-" + kind)}`
    ).join("");
}

function related(key) {
  const edges = adjacency.get(key) || [];
  return '<h2 id="referencias">Referências</h2>' +
    table(["Artefato", "Relação", "Sentido"], edges.map(([id, label, out]) =>
      [entityLink(id), esc(label), out ? "Deste artefato" : "Para este artefato"]), false, "related");
}

function programDetail(key, e) {
  const d = e.definition;
  const divData = e.sections.filter(([, , division]) => division === "DATA");
  const divProc = e.sections.filter(([, , division]) => division === "PROCEDURE");
  const trends = [
    ["CICS", d.cics.summary], ["SQL", d.sql.summary], ["DL/I", d.ims.summary], ["MQ", d.mq.calls],
  ].filter(([, ops]) => Object.keys(ops).length).flatMap(([domain, ops]) =>
    Object.entries(ops).map(([op, n]) => [esc(domain), code(op), count(n)]));
  return `<h2 id="operacoes-detalhe">Entradas e saídas</h2>
    ${table(["Sentido", "Operação", "Recurso", "Tipo", "Linha"], e.accesses.map(([line, direction, op, value, type]) => {
      const found = (adjacency.get(key) || []).find(([id]) => {
        const ref = entities[id];
        return ref.alias === value || ref.name === value || ref.definition?.maps?.some(m => m.name === value);
      });
      return [esc(direction), code(op), found ? entityLink(found[0], value) : code(value), esc(type), lineBadge(e.source, line)];
    }), false, "program-io")}
    <p class="caption">Os valores de constantes locais são resolvidos quando identificáveis. No <code>CICS LINK</code>, a COMMAREA é compartilhada: o programa chama com dados e pode ler o resultado ao retornar. Variáveis de execução e chamadas dinâmicas podem exigir inspeção do fonte.</p>
    ${trends.length ? table(["Subsistema", "Operação catalogada", "Ocorrências"], trends, false, "middleware") : ""}
    ${related(key)}
    <h2 id="divisao-dados">Divisão de dados</h2>
    ${table(["Seção", "Linha"], divData.map(([line, name]) => [code(name), lineBadge(e.source, line)]), false, "data-division")}
    ${d.files.length ? table(["SELECT", "DD", "Organização", "Chave"], d.files.map(f => [code(f.select), code(f.assign_to), code(f.organization), code(f.record_key)]), false, "files") : ""}
    <h2 id="divisao-procedimento">Divisão de procedimento</h2>
    ${divProc.map(([line, name]) => badge("Divisão", code(name) + " " + lineBadge(e.source, line))).join(" ")}
    ${table(["Parágrafo", "Linha"], e.paragraphs.map(([line, p]) => [code(p), lineBadge(e.source, line)]), true, "paragraphs")}
    ${d.calls.length ? `<h3>Chamadas COBOL declaradas</h3>${table(["Alvo", "Tipo"], d.calls.filter(c => c.type === "STATIC" || c.target !== "IF").map(c => [code(c.target), code(c.type)]), false, "calls")}` : ""}
    <h2 id="destino">Equivalência proposta</h2><p><strong>${esc(e.target[0])}</strong> · ${esc(e.target[2])}. Consulte a <a href="#equivalencia">matriz de equivalência</a>.</p>
    <p class="caption">${count(d.metrics.total_lines)} linhas totais · ${count(d.metrics.paragraphs_count)} parágrafos catalogados.</p>`;
}

function detailPage(key, e) {
  const d = e.definition;
  const languages = {programa: "COBOL", assembler: "Assembler z/OS", copybook: "COBOL", bms: "BMS / Assembler",
    jcl: "JCL", proc: "JCL", transacao: "CSD", db2: "SQL DB2", ims: "IMS DBD / PSB"};
  const page = `<span class="eyebrow">${TYPES[e.kind]}</span><h1>${esc(e.name)}</h1><div class="meta">
    ${badge("Tipo", TYPES[e.kind])}${badge("Fonte", sourceLink(e.source, e.source, e.line))}
    ${languages[e.kind] ? badge("Linguagem", languages[e.kind]) : ""}
    ${d?.type ? badge("Classe", code(d.type)) : ""}</div><h2 id="descricao">Descrição</h2>`;
  if (e.kind === "programa") return page + `<p>${esc(e.purpose)}</p>` + programDetail(key, e);
  if (e.kind === "assembler") return page + `<p>${esc(e.purpose)}</p>${related(key)}
    <h2 id="secoes">Seções e macros</h2><p><strong>CSECT:</strong> ${d.csects.map(code).join(" ")} · <strong>Macros:</strong> ${d.system_macros.map(code).join(" ")}</p>
    <h2 id="destino">Equivalência proposta</h2><p>${esc(e.target[0])} · ${esc(e.target[2])}</p>`;
  if (e.kind === "copybook") return page + `<p>${d.category === "BMS_MAP_COPYBOOK" ? "Leiaute simbólico de mapas BMS." : "Estrutura COBOL compartilhada para dados ou controle."} Possui ${count(d.total_lines)} linhas e ${count(d.fields_count)} campos no catálogo.</p>
    ${related(key)}<h2 id="leiaute">Leiaute</h2>
    ${table(["Nível", "Campo", "PIC", "USAGE", "REDEFINES", "Linha"], d.fields.map(f =>
      [esc(f.level), code(f.name), code(f.pic), code(f.usage), code(f.redefines), lineBadge(e.source, f.line)]), true, "copy-fields")}
    ${d.cond_88.length ? `<h3>Condições de nível 88</h3><p>${d.cond_88.map(c => code(typeof c === "string" ? c : c.name)).join(" ")}</p>` : ""}`;
  if (e.kind === "bms") return page + `<p>Conjunto de mapas BMS para o terminal 3270, com ${count(d.named_fields_count)} campos nomeados.</p>
    ${related(key)}<h2 id="telas">Telas e entrada</h2>
    ${table(["Mapa", "Dimensão", "Linha"], d.maps.map(m => [code(m.name), esc(m.size), lineBadge(e.source, m.line)]), false, "map-screens")}
    <p><strong>Campos não protegidos:</strong> ${d.editable_fields.map(code).join(" ") || "Nenhum identificado"}</p>`;
  if (e.kind === "jcl" || e.kind === "proc") {
    const stepAnchor = index => "passo-" + (index + 1);
    function stepTarget(s) {
      return s.pgm ? entityLink(getKey("programa", s.pgm) || getKey("assembler", s.pgm), s.pgm) : named("proc", s.proc || "PROC");
    }
    return page + `<p>${e.kind === "jcl" ? "Job" : "Procedimento reutilizável"} com ${count(d.steps_count)} passos catalogados. A ordem abaixo é a ordem declarada; condições JCL podem pular passos.</p>
      ${flow(d.steps.map((s, i) => [`${s.step} · ${s.pgm || s.proc}`, route(key) + "!" + stepAnchor(i)]))}
      <h2 id="passos">Passos e DDs</h2>
      ${d.steps.map((s, i) => `<h3 id="${stepAnchor(i)}">${esc(s.step)} · ${stepTarget(s)} ${lineBadge(e.source, s.line)}</h3>
        ${s.invokes ? `<p>Programa acionado pelo utilitário: ${entityLink(s.invokes[0])} ${lineBadge(e.source, s.invokes[1])}.</p>` : ""}
        ${table(["DD", "Dataset", "DISP", "Acesso COBOL"], s.dds.map(dd =>
          [code(dd.dd), dd.dataset ? entityLink(dd.dataset) : code(dd.dsn), code(dd.disp), esc(dd.directions?.join(" / ") || "—")]), false, "dd-" + stepAnchor(i))}`).join("")}
      ${related(key)}
      <h2 id="destino">Equivalência proposta</h2><p><strong>${esc(e.target[0])}</strong> · ${esc(e.target[1])}</p>`;
  }
  if (e.kind === "dataset") return page + `<p>${e.alias ? "Dataset definido no CSD sob o nome " + code(e.alias) + "." : "Nome de dataset referenciado por JCL/PROC; pode incluir símbolos ou geração relativa GDG."}</p>
    ${e.layout ? `<p><strong>Leiaute:</strong> ${named("copybook", e.layout)} · <strong>Chave:</strong> ${esc(e.record_key)}</p>` : ""}
    <h2 id="uso">Alocação em batch</h2>
    ${table(["Job ou PROC", "Passo", "DD", "DISP"], e.uses.map(([id, step, dd, disp]) =>
      [entityLink(id), code(step), code(dd), code(disp)]), false, "dataset-use")}
    <p class="caption">DISP descreve a alocação, não garante direção exclusivamente de leitura ou escrita.</p>
    ${related(key)}<h2 id="destino">Equivalência proposta</h2><p>${esc(e.target)}</p>`;
  if (e.kind === "transacao") {
    const p = entities[e.program];
    return page + `<p>Transação registrada no CSD para ${entityLink(e.program, e.program_name)}. ${p ? esc(p.purpose) : "Não há implementação COBOL desse programa no repositório."}</p>
      <p><strong>Mapa referenciado:</strong> ${code(e.map_ref)}</p>
      ${p ? `<h2 id="operacoes-transacao">Operações</h2>
        ${table(["Entrada / leitura", "Saída / gravação"], [[accessResources(p, "Entrada"), accessResources(p, "Saída")]], false, "transaction-io")}
        <p>${entityLink(e.program, "Ver instruções e linhas no programa")}</p>` : ""}
      ${related(key)}`;
  }
  if (e.kind === "db2") return page + `<p>Tabela identificada nos DDLs DB2.</p>${related(key)}<h2 id="colunas">Colunas no catálogo</h2>
    <p>${d.columns_raw.map(code).join(" ") || "—"}</p><p class="caption">O DDL indicado em Fonte é a referência para o esquema completo.</p>
    <h2 id="destino">Equivalência proposta</h2><p>${esc(e.target)}</p>`;
  return page + `<p>Definição IMS do tipo ${code(d.kind)}.</p>
    <h2 id="estrutura">Estrutura</h2><p>Consulte a definição original e o ${doc("04", "modelo de dados legado")} para os segmentos e PCBs.</p>
    <h2 id="destino">Equivalência proposta</h2><p>${esc(e.target)}</p>`;
}

function copyPage() {
  const copies = byKind("copybook");
  return intro("Relatório de copybooks", "Dados e interfaces", "Veja os leiautes reutilizados, as condições de nível 88 e o consumo de cada membro. Os totais vêm do catálogo, não de ocorrências em tempo de execução.") +
    '<h2 id="inventario-copy">Inventário</h2>' +
    table(["Copybook", "Categoria", "Módulo", "Campos", "Nível 88", "Programas relacionados"], copies.map(([key, e]) => {
      const d = e.definition;
      const users = [...new Set((adjacency.get(key) || []).filter(([, label]) => label === "COPY").map(([id]) => id))];
      return [entityLink(key), d.category === "DATA_OR_CONTROL_COPYBOOK" ? "Dados / controle" : "Mapa BMS", esc(d.module),
        count(d.fields_count), count(d.cond_88_count), users.map(id => entityLink(id)).join(", ") || "—"];
    }), true, "copy-inventory") +
    `<h2 id="conversao-copy">Cuidados de conversão</h2><p>Valide EBCDIC e decimal compacto (<code>COMP-3</code>) na carga. Modele <code>REDEFINES</code> com tipos explícitos e <code>OCCURS</code> com coleções, preservando o contrato dos arquivos de transição.</p>
    <p class="caption">Fontes: ${doc("04", "modelo de dados")} e ${doc("08", "decisões de migração")}.</p>`;
}

function modernizationPage() {
  return intro("Modernização", "Java em contêineres no EC2", "O alvo proposto preserva os contratos de negócio e troca componentes do mainframe por serviços Java e AWS. É uma adaptação do blueprint do repositório para o requisito EC2.") +
    `${stats()}<h2 id="implantacao">Modelo de implantação</h2>
    <p><strong>Amazon ECS com capacidade EC2:</strong> o cluster usa um <em>capacity provider</em> associado a um Auto Scaling Group em sub-redes privadas. Serviços Spring Boot atendem via ALB; Step Functions inicia tarefas Spring Batch no mesmo modelo de capacidade.</p>
    <p>O ${doc("08", "blueprint original")} recomenda ECS Fargate para reduzir operação de infraestrutura e cita EKS como alternativa. Fargate permanece uma opção separada; neste desenho, as tarefas executam em instâncias EC2 gerenciadas pelo time.</p>
    <h2 id="preservar">Preservar comportamento</h2>
    <div class="tiles">
      <div class="tile"><h3>Precisão financeira</h3><p>Use <code>BigDecimal</code> e valide escala, sinais e arredondamento contra dados legados. Compare valores centavo a centavo.</p></div>
      <div class="tile"><h3>Concorrência e reprocessamento</h3><p>Valide concorrência otimista nas alterações de conta e cartão. Configure idempotência, rollback e retomada em Spring Batch.</p></div>
      <div class="tile"><h3>Dados e transações</h3><p>Consolide VSAM, DB2 e a hierarquia IMS no Aurora. Faça a marcação de fraude em uma transação local quando os dados estiverem no mesmo banco.</p></div>
      <div class="tile"><h3>Identidade e mensageria</h3><p>Substitua USRSEC por Cognito e preserve correlação e resposta para clientes MQ. Use credenciais gerenciadas e perfis de tarefa IAM.</p></div>
    </div><h2 id="proximos">Próximos passos</h2><p>Detalhar OpenAPI e DDL Flyway, validar contratos de fila e arquivos, ensaiar cargas e executar o batch em paralelo antes do corte.</p>
    <p><a href="#equivalencia">Ver equivalência por artefato</a> · <a href="#epicos">Ver ondas e critérios de saída</a></p>`;
}

function equivalencePage() {
  const edgeTargets = key => [...new Set((adjacency.get(key) || []).filter(([id]) => entities[id].kind === "programa").map(([id]) => id))];
  return intro("Equivalência funcional", "Legado → Java / AWS", "Associações de referência para a migração. Programas, jobs e datasets inventariados têm destino proposto ou indicação explícita do que ainda precisa ser validado.") +
    '<h2 id="equiv-programas">Programas e rotinas</h2>' +
    table(["Legado", "Domínio", "Java / serviço alvo", "Dados ou substituição"], byKind("programa", "assembler").map(([key, e]) =>
      [entityLink(key), esc(e.target[1]), esc(e.target[0]), esc(e.target[2])]), true, "eq-programs") +
    '<h2 id="equiv-jobs">Jobs e PROCs</h2>' +
    table(["Legado", "Programas relacionados", "Job ou serviço alvo", "Equivalência proposta"], byKind("jcl", "proc").map(([key, e]) =>
      [entityLink(key, e.kind === "proc" ? e.name + " (PROC)" : e.name), edgeTargets(key).map(id => entityLink(id)).join(", ") || "—", esc(e.target[0]), esc(e.target[1])]), true, "eq-jobs") +
    '<h2 id="equiv-datasets">Datasets e definições de dados</h2>' +
    table(["Artefato", "Tipo", "Destino de dados"], byKind("dataset", "db2", "ims").map(([key, e]) =>
      [entityLink(key), TYPES[e.kind], esc(e.target)]), true, "eq-data") +
    `<p class="caption">Serviços online Java usam serviços ECS em EC2; jobs Spring Batch executam como tarefas ECS em EC2 quando há processamento. Aurora, Cognito, S3 e Step Functions são serviços gerenciados, não contêineres. Fontes: ${doc("04", "dados")}, ${doc("06", "batch")} e ${doc("08", "blueprint")}.</p>`;
}

function solutionPage() {
  return intro("Desenho de solução", "Do mainframe ao Amazon ECS sobre EC2", "Compare a topologia atual com um desenho de referência para executar os serviços e jobs Java em uma frota EC2.") +
    `<h2 id="atual">Arquitetura atual</h2>${currentArchitecture()}<p>O CICS executa operações interativas e integrações MQ; o batch é submetido ao JES. O armazenamento usa VSAM e, nos módulos opcionais, DB2 e IMS.</p>
    <h2 id="proposta">Arquitetura proposta · ECS em EC2</h2>${proposedArchitecture()}
    <h3>Entrada, processamento e dados</h3><ul>
      <li>A SPA é entregue por CloudFront/S3; Cognito emite tokens que os serviços validam. O ALB recebe tráfego HTTPS e encaminha às tarefas do ECS.</li>
      <li>O cluster usa EC2 Auto Scaling em sub-redes privadas, com papéis IAM por tarefa. O ALB fica nas sub-redes públicas; Aurora e o broker Amazon MQ ficam em sub-redes privadas.</li>
      <li>EventBridge/Step Functions orquestram tarefas Spring Batch. Os contêineres consultam Aurora e escrevem arquivos no S3; autorizações e integrações externas usam Amazon MQ.</li>
      <li>ECR armazena imagens. CloudWatch/OpenTelemetry observam as tarefas; Secrets Manager e KMS protegem credenciais e dados.</li>
    </ul><h2 id="decisoes">Decisões a validar</h2><p>Dimensionamento das instâncias, limites de IP/capacidade, configuração do broker e estratégia de corte precisam ser validados. A adoção de ECS sobre EC2 altera a capacidade e operação do cluster, não o contrato dos serviços descritos no ${doc("08", "blueprint")}.</p>`;
}

function backlogItem(item, kind) {
  const type = {epic: "Épico", story: "História", task: "Subtarefa"}[kind];
  const refs = item.legacy_artifacts.map(reference => {
    const qualified = reference.includes(":");
    const [prefix, name = prefix] = reference.split(":");
    const kinds = qualified ? [prefix] : Object.keys(TYPES);
    const keys = kinds.map(kind => getKey(kind, name)).filter(Boolean);
    return entityLink(keys.length === 1 ? keys[0] : null, qualified ? name + " (" + TYPES[prefix] + ")" : name);
  }).join(", ");
  const criteria = item.acceptance_criteria
    ? `<p><strong>Critérios de aceite</strong></p><ul>${item.acceptance_criteria.map(value => `<li>${esc(value)}</li>`).join("")}</ul>` : "";
  const children = (item.stories ?? item.subtasks ?? []).map(child =>
    backlogItem(child, kind === "epic" ? "story" : "task")).join("");
  return `<details data-backlog-kind="${kind}" data-backlog-artifacts="${esc(item.legacy_artifacts.join(" "))}" id="${esc(item.id)}">
    <summary>${type} · ${esc(item.id)} · ${esc(item.title)}</summary>
    <div class="backlog-fields">
      <p>${esc(item.description)}</p>
      <p>${badge("Prioridade", esc(item.priority))} ${badge("Estimativa", `${count(item.estimate)} ${kind === "task" ? "h" : "pts"}`)}</p>
      <p><strong>Componente:</strong> ${esc(item.target)} · <strong>Tecnologias:</strong> ${esc(item.tech.join(", "))}</p>
      <p><strong>Dependências:</strong> ${esc(item.dependencies.join(", ") || "—")} · <strong>Rótulos:</strong> ${esc(item.labels.join(", "))}</p>
      <p><strong>Legado:</strong> ${refs || "—"}</p>${criteria}
    </div>${children}</details>`;
}

function epicsPage() {
  const {epics, waves} = data.backlog;
  return intro("Épicos e histórias", "Backlog proposto", "Épicos, histórias e subtarefas para modernizar o CardDemo em Amazon ECS com Java e Python quando aplicável. São insumos para planejamento, não funcionalidades implementadas.") +
    `<p><a href="backlog.csv" download>Baixar backlog em CSV</a> · <a href="../backlog/backlog.json">Consultar JSON</a> · ${doc("08", "Blueprint de modernização")}</p>
    <div class="table-filter" id="backlog-filter">
      <label>Busca <input type="search" id="backlog-query" placeholder="ID, título, tecnologia ou artefato"></label>
      <label>Onda <select id="backlog-wave"><option value="">Todas</option>${waves.map(({id}) => `<option value="${id}">Onda ${id}</option>`).join("")}</select></label>
      <label>Tipo <select id="backlog-kind"><option value="">Todos</option><option value="epic">Épico</option><option value="story">História</option><option value="task">Subtarefa</option></select></label>
    </div>
    <p class="counter" id="backlog-count" role="status">${count(epics.length)} épicos</p>` +
    waves.map(({id, title}) => {
      const [, scope, output, acceptance] = data.waves.find(row => row[0].startsWith(`Onda ${id} —`)) ?? [];
      return `<section data-backlog-wave="${id}"><h2 id="onda-${id}">Onda ${id} — ${esc(title)}</h2>
        ${scope ? `<p><strong>Escopo:</strong> ${esc(scope)}</p><p><strong>Entregável da onda:</strong> ${esc(output)}</p>
        <p><strong>Critério de saída da onda:</strong> ${esc(acceptance)}</p>` : ""}
        ${epics.filter(epic => epic.wave === id).map(epic => backlogItem(epic, "epic")).join("")}</section>`;
    }).join("");
}

function filterBacklog() {
  const query = normalize(document.getElementById("backlog-query").value);
  const wave = document.getElementById("backlog-wave").value;
  const kind = document.getElementById("backlog-kind").value;
  let visible = 0;
  for (const group of main.querySelectorAll("[data-backlog-wave]")) {
    const inWave = !wave || group.dataset.backlogWave === wave;
    const before = visible;
    for (const item of [...group.querySelectorAll("[data-backlog-kind]")].reverse()) {
      const own = inWave && (!kind || item.dataset.backlogKind === kind) &&
        (!query || normalize(item.dataset.backlogArtifacts).includes(query) ||
          [...item.children].slice(0, 2).some(element => normalize(element.textContent).includes(query)));
      const descendant = [...item.children].some(element => element.matches("details:not([hidden])"));
      item.hidden = !own && !descendant;
      if (query || kind) item.open = descendant;
      if (own) visible++;
    }
    group.hidden = visible === before;
  }
  document.getElementById("backlog-count").textContent = visible === 1 ? "1 item encontrado" :
    visible ? `${count(visible)} itens encontrados` : "Nenhum item encontrado.";
  setToc("epicos");
}

function legendPage() {
  return intro("Legenda", "Guia de leitura", "Interprete os tipos, rótulos e limites da extração usados nas fichas e no grafo.") +
    '<h2 id="tipos">Tipos no grafo</h2>' + graphLegend() +
    '<h2 id="siglas">Siglas do legado</h2>' +
    table(["Sigla", "Significado neste site"], [
      ["BMS", "Definições de tela do terminal 3270."], ["CICS / CSD", "Monitor online e arquivo de definições de recursos."],
      ["COMMAREA", "Área de comunicação com estado ou parâmetros entre execuções CICS."],
      ["DD / DSN / DISP", "Nome lógico da alocação, nome do dataset e disposição/alocação JCL."],
      ["GDG", "Grupo de gerações de datasets, referenciadas relativamente (por exemplo, (+1))."],
      ["KSDS / AIX", "Dataset VSAM indexado por chave / caminho de índice alternativo."],
      ["IMS / DL/I", "Banco hierárquico e interface de acesso aos segmentos."],
      ["XCTL / LINK", "Transferência de controle ou chamada com retorno em CICS."],
      ["TDQ / INTRDR", "Fila transiente CICS / leitor interno que recebe JCL para submissão."],
    ]) +
    '<h2 id="rastreabilidade">Rastreabilidade</h2><p><strong>Fonte / Lnn:</strong> arquivo local e número da linha. O fragmento pode não ser destacado pelo visualizador local. <strong>—:</strong> sem valor identificado no catálogo ou não aplicável. A extração é estática; alvos dinâmicos e DSNs locais podem depender da configuração de execução.</p>';
}

const PAGES = {inicio: homePage, arvore: treePage, fluxos: flowPage, operacoes: operationsPage, tecnica: indexPage,
  copybooks: copyPage, legenda: legendPage, grafo: graphPage, modernizacao: modernizationPage,
  equivalencia: equivalencePage, solucao: solutionPage, epicos: epicsPage};
const main = document.getElementById("conteudo");
const toc = document.getElementById("sumario");
const sidebar = document.getElementById("sidebar");
const menu = document.getElementById("menu");
const dialog = document.getElementById("search-dialog");
const search = document.getElementById("search");
let lastPath;
let graphView;

function nav(active, key) {
  const navItem = (id, title, css = "", href = "#" + id) =>
    `<a class="${css}" href="${href}"${active === id || key === id ? ' aria-current="page"' : ""}>${esc(title)}</a>`;
  document.getElementById("sidebar-nav").innerHTML = SECTIONS.map(([group, links]) =>
    `<p class="nav-caption">${group}</p>` + links.map(([id, title]) => navItem(id, title, "nav-item") +
      (id === "tecnica" && key ? navItem(key, entities[key].name, "nav-sub", route(key)) : "")).join("")
  ).join("");
  document.getElementById("top-nav").innerHTML = ["inicio", "fluxos", "operacoes", "tecnica", "modernizacao", "grafo"]
    .map(id => navItem(id, TITLES[id])).join("");
}

function setToc(path, section) {
  const headings = [...main.querySelectorAll("h2[id]")].filter(h => !h.closest("[hidden]"));
  toc.innerHTML = '<p class="toc-title">Nesta página</p>' + headings.map((h, i) =>
    `<a href="#${path}!${h.id}"${(section ? section === h.id : i === 0) ? ' aria-current="location"' : ""}>${esc(h.textContent)}</a>`
  ).join("");
}

function closeMenu() {
  sidebar.classList.remove("open");
  menu.setAttribute("aria-expanded", "false");
  menu.setAttribute("aria-label", "Abrir menu");
}

function render() {
  let [path, section] = (location.hash.slice(1) || "inicio").split("!");
  let key;
  if (path === "conteudo") {
    main.focus();
    return;
  }
  if (path.startsWith("ficha/")) {
    try { key = decodeURIComponent(path.slice(6)); } catch { key = null; }
    if (!Object.hasOwn(entities, key)) key = null;
  }
  const page = Object.hasOwn(PAGES, path) ? path : "inicio";
  if (path !== lastPath) {
    if (graphView) {
      graphView.destroy();
      graphView = null;
    }
    const label = key ? entities[key].name : TITLES[page];
    const crumb = page === "inicio" && !key ? "" : `<nav class="crumb" aria-label="Caminho"><a href="#inicio">CardDemo</a><span aria-hidden="true">/</span>${key ? '<a href="#tecnica">Documentação técnica</a><span aria-hidden="true">/</span>' : ""}<span>${esc(label)}</span></nav>`;
    main.innerHTML = crumb + (key ? detailPage(key, entities[key]) : PAGES[page]()) +
      '<footer class="page-footer">CardDemo · Engenharia reversa e modernização &nbsp;·&nbsp; <a href="../../README.md">Repositório</a></footer>';
    document.title = label + " · CardDemo";
    nav(key ? "tecnica" : page, key);
    if (page === "grafo") graphView = initGraph();
    closeMenu();
    if (lastPath != null) main.focus({preventScroll: true});
    if (!section) window.scrollTo(0, 0);
    lastPath = path;
  }
  setToc(path, section);
  if (section) document.getElementById(section)?.scrollIntoView();
}

main.addEventListener("change", event => {
  if (event.target.matches("#backlog-filter select")) filterBacklog();
});

main.addEventListener("input", event => {
  if (event.target.id === "backlog-query") filterBacklog();
  const id = event.target.dataset.filter;
  if (!id) return;
  const query = normalize(event.target.value);
  const rows = [...document.getElementById(id).tBodies[0].rows];
  let visible = 0;
  rows.forEach(row => {
    row.hidden = !normalize(row.textContent).includes(query);
    if (!row.hidden) visible++;
  });
  event.target.nextElementSibling.textContent = `${count(visible)} de ${count(rows.length)} itens`;
});

function searchResults() {
  const q = normalize(search.value);
  const results = document.getElementById("search-results");
  if (!q) {
    results.innerHTML = empty("Busque uma seção, um programa, um mapa, um job ou um dataset.");
    return;
  }
  const hits = Object.entries(TITLES).filter(([, title]) => normalize(title).includes(q))
    .map(([id, title]) => ["#" + id, title, "Seção"]);
  const entitiesFound = LIST.filter(([, e]) => normalize([e.name, TYPES[e.kind], e.source, e.purpose, e.alias].join(" ")).includes(q));
  entitiesFound.sort(([, a], [, b]) => Number(normalize(b.name) === q) - Number(normalize(a.name) === q));
  hits.push(...entitiesFound.map(([key, e]) => [route(key), e.name, TYPES[e.kind] + " · " + e.source]));
  results.innerHTML = hits.length
    ? hits.slice(0, 24).map(([url, label, description]) =>
      `<a class="result" href="${url}"><strong>${esc(label)}</strong><small>${esc(description)}</small></a>`).join("") +
      (hits.length > 24 ? empty(`Exibindo 24 de ${hits.length} resultados. Refine a busca para ver outros itens.`) : "")
    : empty("Nenhum resultado encontrado.");
}

function openSearch() {
  if (!dialog.open) dialog.showModal();
  searchResults();
  search.focus();
  search.select();
}

document.getElementById("search-open").addEventListener("click", openSearch);
document.getElementById("search-close").addEventListener("click", () => dialog.close());
search.addEventListener("input", searchResults);
search.addEventListener("keydown", event => {
  if (event.key === "Enter") document.querySelector(".result")?.click();
});
dialog.addEventListener("click", event => {
  if (event.target.closest(".result")) dialog.close();
});
document.addEventListener("keydown", e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
    e.preventDefault();
    openSearch();
  }
  if (e.key === "Escape") closeMenu();
});
menu.addEventListener("click", () => {
  if (sidebar.classList.contains("open")) return closeMenu();
  sidebar.classList.add("open");
  menu.setAttribute("aria-expanded", "true");
  menu.setAttribute("aria-label", "Fechar menu");
});
sidebar.addEventListener("click", e => {
  if (e.target.closest("a")) closeMenu();
});

const theme = document.getElementById("theme");
function setTheme(dark) {
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  theme.setAttribute("aria-pressed", String(dark));
  theme.setAttribute("aria-label", dark ? "Ativar tema claro" : "Ativar tema escuro");
  graphView?.restyle();
}
let savedTheme;
try { savedTheme = localStorage.getItem("carddemo-theme"); } catch { /* file: pode bloquear armazenamento */ }
setTheme(savedTheme ? savedTheme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches);
theme.addEventListener("click", () => {
  const dark = document.documentElement.dataset.theme !== "dark";
  setTheme(dark);
  try { localStorage.setItem("carddemo-theme", dark ? "dark" : "light"); } catch { /* tema continua ativo nesta página */ }
});

document.querySelector(".skip").addEventListener("click", event => {
  event.preventDefault();
  main.focus();
  main.scrollIntoView();
});
window.addEventListener("hashchange", render);
render();
