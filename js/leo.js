/* Local D3 enhancement with native SVG fallback; fixed astronomical anchors. */
(() => {
  'use strict';
  const root = document.getElementById('leo-visualization');
  if (!root) return;
  const data = JSON.parse(document.getElementById('leo-data').textContent);
  const controls = document.getElementById('leo-controls');
  const selectors = document.getElementById('leo-selectors');
  const title = document.getElementById('leo-detail-title');
  const text = document.getElementById('leo-detail-text');
  const link = document.getElementById('leo-detail-link');
  const content = document.getElementById('leo-topic-content');
  const svg = root.querySelector('svg');
  const ns = 'http://www.w3.org/2000/svg';
  const items = data.stars.filter(s => s.role !== 'structure').map(s => {
    const card = s.theme && document.getElementById('theme-' + s.theme);
    const anchor = card && card.querySelector('h3 a');
    return { ...s, label: anchor ? anchor.textContent : 'Heart of the Lion',
      description: card ? card.querySelector('p').textContent : document.querySelector('.research-question').textContent,
      href: anchor ? anchor.getAttribute('href') : null };
  });
  const d3 = window.d3;
  const anchors = new Map(items.filter(s => s.theme).map(s => [s.theme, svg.querySelector('[data-leo-star="' + s.id + '"]')]));
  const layer = document.createElementNS(ns, 'g');
  layer.setAttribute('class', 'leo-publication-layer');
  svg.insertBefore(layer, svg.querySelector('[data-leo-star]'));
  function attributes(node, attrs) {
    if (d3) { const selection = d3.select(node); for (const [k,v] of Object.entries(attrs)) selection.attr(k,v); }
    else for (const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
  }
  const radius = d3 ? d3.scaleSqrt().domain([0, Math.max(1,data.publication_total)]).range([7,14]).clamp(true) : n => 7+7*Math.sqrt(n/Math.max(1,data.publication_total));
  const sharedLines = [];
  for (const edge of data.shared) {
    const a=anchors.get(edge.source), b=anchors.get(edge.target);
    const line=document.createElementNS(ns,'line');
    attributes(line,{x1:a.getAttribute('cx'),y1:a.getAttribute('cy'),x2:b.getAttribute('cx'),y2:b.getAttribute('cy'),class:'leo-shared'});
    line.setAttribute("visibility", "hidden");
    sharedLines.push({edge,line});
    layer.append(line);
  }
  for (const [theme,star] of anchors) {
    const halo=document.createElementNS(ns,'circle');
    attributes(halo,{cx:star.getAttribute('cx'),cy:star.getAttribute('cy'),r:radius(data.counts[theme]),class:'leo-halo'});
    layer.append(halo);
  }
  const hint = document.getElementById("leo-star-hint");
  let selectedLabel = "Heart of the Lion";
  const buttons = new Map();
  const marks = new Map();
  function section(label, entries, empty, render) {
    const block = document.createElement('section');
    const heading = document.createElement('h4'); heading.textContent = label; block.append(heading);
    if (!entries.length) {
      const p = document.createElement('p'); p.textContent = empty; block.append(p);
    } else {
      const list = document.createElement('ul');
      for (const entry of entries) { const li = document.createElement('li'); render(li, entry); list.append(li); }
      block.append(list);
    }
    content.append(block);
  }
  function addLink(li, label, href, suffix = '', external = false) {
    const a = document.createElement(href ? 'a' : 'span'); a.textContent = label;
    if (href) a.href = href;
    if (href && external) { a.target = '_blank'; a.rel = 'noopener noreferrer'; a.setAttribute('aria-label', label + ' (opens in new tab)'); }
    li.append(a, document.createTextNode(suffix));
  }
  function expand(item) {
    content.replaceChildren(); content.hidden = !item.theme;
    if (!item.theme) return;
    const detail = data.details[item.theme];
    section('Research projects', detail.projects, 'Explore the topic page for more information.', (li,p) => addLink(li,p.title,p.href,' — '+p.description,true));
    section('Research guides and methods', detail.references, 'Explore the topic page for more information.', (li,p) => addLink(li,p.title,p.href,' — '+p.description,true));
    section('Selected publications', detail.papers, 'No papers featured here yet.', (li,p) => addLink(li,p.title,p.href,` (${p.year})`));
    section('Related research themes', detail.related, 'Explore the other research topics above.', (li,r) => {
      const button = document.createElement('button'); button.type = 'button'; button.textContent = r.title;
      button.addEventListener('click', () => { const next = items.find(s => s.theme === r.id); select(next); buttons.get(next.id).focus(); });
      li.append(button, document.createTextNode(r.shared ? ` — ${r.shared} shared selected paper${r.shared===1?'':'s'}` : ' — planets in binary stars'));
    });
    const all = document.createElement('a'); all.href = '../publications/'; all.textContent = 'All publications and bibliographic resources'; content.append(all);
  }
  function select(item) {
    for (const [id, button] of buttons) button.setAttribute('aria-pressed', String(id === item.id));
    for (const [id, mark] of marks) mark.classList.toggle('leo-selected', id === item.id);
    for (const {edge,line} of sharedLines) line.setAttribute("visibility", item.theme && [edge.source,edge.target].includes(item.theme) ? "visible" : "hidden");
    selectedLabel = item.label; hint.textContent = selectedLabel;
    title.textContent = item.label;
    text.textContent = item.description + (item.theme ? ` Selected papers: ${data.counts[item.theme]} of ${data.publication_total}.` : ` Explore the stars to discover connections across my research.`);
    link.hidden = !item.href;
    if (item.href) { link.href = item.href; link.textContent = 'Explore ' + item.label; }
    else link.removeAttribute('href');
    expand(item);
  }
  for (const item of items) {
    const star = svg.querySelector('[data-leo-star="' + item.id + '"]');
    if (!star) return;
    const group = document.createElementNS(ns, 'g');
    group.setAttribute('class', 'leo-marker');
    const hit = document.createElementNS(ns, 'circle');
    for (const attr of ['cx', 'cy']) hit.setAttribute(attr, star.getAttribute(attr));
    hit.setAttribute('r', '17');
    hit.setAttribute('class', 'leo-hit');
    const tip = document.createElementNS(ns, 'title'); tip.textContent = item.name + ': ' + item.label;
    const label = document.createElementNS(ns, 'text');
    const x = Number(star.getAttribute('cx')), y = Number(star.getAttribute('cy'));
    // Short star names fit even at the edge; full topic name is shown below.
    attributes(label,{x,y:y-21,'text-anchor':'middle',class:'leo-context-label'});
    label.textContent = item.name;
    group.addEventListener("pointerenter", () => { hint.textContent = item.label; });
    group.addEventListener("pointerleave", () => { hint.textContent = selectedLabel; });
    group.append(hit, tip, label);
    svg.append(group);
    group.addEventListener('click', () => select(item));
    marks.set(item.id, group);
    const button = document.createElement('button');
    button.type = 'button'; button.textContent = item.label; button.dataset.leoSelect = item.id; button.setAttribute('aria-controls','leo-details');
    button.addEventListener('click', () => select(item));
    button.addEventListener('focus', () => { group.classList.add('leo-focused'); hint.textContent = item.label; });
    button.addEventListener('blur', () => { group.classList.remove('leo-focused'); hint.textContent = selectedLabel; });
    selectors.append(button); buttons.set(item.id, button);
  }
  select(items.find(s => s.role === 'center'));
  controls.hidden = false;
  const modes = document.getElementById('leo-modes');
  const alternative = document.getElementById('leo-alternative');
  const year = document.getElementById('leo-year');
  const graph = document.getElementById('leo-mode-graph');
  const list = document.getElementById('leo-mode-list');
  let mode = 'constellation';
  for (const y of data.years) { const option = document.createElement('option'); option.value = String(y); option.textContent = String(y); year.append(option); }
  function element(tag, attrs, label) {
    const node = document.createElementNS(ns, tag); attributes(node, attrs);
    if (label) node.textContent = label;
    return node;
  }
  function renderMode() {
    const overview = mode === 'constellation';
    root.hidden = overview === false; controls.hidden = !overview; alternative.hidden = overview;
    for (const button of modes.querySelectorAll('button')) button.setAttribute('aria-pressed', String(button.dataset.mode === mode));
    if (overview) return;
    const papers = data.papers.filter(p => year.value === 'all' || String(p.year) === year.value);
    document.getElementById('leo-mode-title').textContent = mode === 'network' ? 'Connected research' : 'Research through time';
    document.getElementById('leo-mode-status').textContent = `${papers.length} of ${data.publication_total} selected papers shown.`;
    graph.replaceChildren(); list.replaceChildren();
    if (!papers.length) { list.textContent = 'No selected papers for this year.'; return; }
    const themes = items.filter(i => i.theme);
    // Use the full catalog for positions and numbering, so filtering never moves nodes.
    const height = Math.max(220, 48 * Math.max(data.papers.length, themes.length) + 32);
    const drawing = element('svg', {viewBox:`0 0 360 ${height}`, 'aria-hidden':'true'});
    const themeY = new Map(themes.map((t,i)=>[t.theme,32+i*48]));
    const paperY = new Map(data.papers.map((p,i)=>[p.id,32+i*48]));
    if (mode === 'network') {
      for (const p of papers) for (const t of p.themes) drawing.append(element('line',{x1:70,y1:paperY.get(p.id),x2:280,y2:themeY.get(t),class:'leo-mode-edge'}));
      for (const [i,t] of themes.entries()) {
        drawing.append(element('circle',{cx:280,cy:themeY.get(t.theme),r:9,class:'leo-mode-node'}),element('text',{x:295,y:themeY.get(t.theme)+5},`T${i+1}`));
      }
      for (const p of papers) drawing.append(element('circle',{cx:70,cy:paperY.get(p.id),r:9,class:'leo-mode-node'}),element('text',{x:12,y:paperY.get(p.id)+5},`P${data.papers.indexOf(p)+1}`));
    } else {
      // Categorical year rows, not a continuous time axis or trend line.
      for (const p of papers) {
        const y=paperY.get(p.id);
        drawing.append(element('text',{x:12,y:y+5},String(p.year)),element('circle',{cx:110,cy:y,r:8,class:'leo-mode-node'}),element('text',{x:130,y:y+5},`P${data.papers.indexOf(p)+1}`));
      }
    }
    graph.append(drawing);
    const legend = document.createElement('p'); legend.textContent = mode === 'network' ? 'P = paper; T = research topic. Lines connect papers to their topics.' : 'Each marker represents a featured paper in its publication year.'; list.append(legend);
    if (mode === 'network') {
      const ul=document.createElement('ul');
      for (const [i,t] of themes.entries()) { const li=document.createElement('li'); addLink(li,`T${i+1}: ${t.label}`,t.href); ul.append(li); }
      list.append(ul);
    }
    const ul=document.createElement('ul');
    for (const p of papers) {
      const li=document.createElement('li');
      addLink(li,`P${data.papers.indexOf(p)+1}: ${p.title}`,p.href,` (${p.year})`);
      const detail=document.createElement('p'); detail.textContent=p.themes.length ? p.themes.map(t=>data.details[t].title).join(' · ') : 'Explore this paper to learn more.'; li.append(detail); ul.append(li);
    }
    list.append(ul);
  }
  for (const button of modes.querySelectorAll('button')) button.addEventListener('click',()=>{ mode=button.dataset.mode; select(items.find(s => s.role === "center")); renderMode(); });
  year.addEventListener('change',renderMode);
  modes.hidden=false;
})();
