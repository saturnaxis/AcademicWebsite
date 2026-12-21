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
  const svg = root.querySelector('svg');
  const ns = 'http://www.w3.org/2000/svg';
  const items = data.stars.filter(s => s.role !== 'structure').map(s => {
    const card = s.theme && document.getElementById('theme-' + s.theme);
    const anchor = card && card.querySelector('h3 a');
    return { ...s, label: anchor ? anchor.textContent : 'Regulus — central question',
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
  for (const edge of data.shared) {
    const a=anchors.get(edge.source), b=anchors.get(edge.target);
    const line=document.createElementNS(ns,'line');
    attributes(line,{x1:a.getAttribute('cx'),y1:a.getAttribute('cy'),x2:b.getAttribute('cx'),y2:b.getAttribute('cy'),class:'leo-shared'});
    layer.append(line);
  }
  for (const [theme,star] of anchors) {
    const halo=document.createElementNS(ns,'circle');
    attributes(halo,{cx:star.getAttribute('cx'),cy:star.getAttribute('cy'),r:radius(data.counts[theme]),class:'leo-halo'});
    layer.append(halo);
  }
  const buttons = new Map();
  const marks = new Map();
  function select(item) {
    for (const [id, button] of buttons) button.setAttribute('aria-pressed', String(id === item.id));
    for (const [id, mark] of marks) mark.classList.toggle('leo-selected', id === item.id);
    title.textContent = item.label;
    text.textContent = item.description + (item.theme ? ` Selected papers: ${data.counts[item.theme]} of ${data.publication_total}.` : ` Current selection: ${data.publication_total} papers; not a complete bibliography.`);
    link.hidden = !item.href;
    if (item.href) { link.href = item.href; link.textContent = 'Explore ' + item.label; }
    else link.removeAttribute('href');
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
    group.append(hit, tip);
    svg.append(group);
    group.addEventListener('click', () => select(item));
    marks.set(item.id, group);
    const button = document.createElement('button');
    button.type = 'button'; button.textContent = item.label;
    button.addEventListener('click', () => select(item));
    selectors.append(button); buttons.set(item.id, button);
  }
  select(items.find(s => s.role === 'center'));
  controls.hidden = false;
})();
