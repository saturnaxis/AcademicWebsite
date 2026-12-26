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
    const label = anchor ? anchor.textContent : 'Heart of the Lion';
    return { ...s, label, hint: s.name + ' · ' + label,
      description: card ? card.querySelector('p').textContent : '',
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
  const most = Math.max(1, ...Object.values(data.counts));
  const radius = d3 ? d3.scaleSqrt().domain([0, most]).range([7,14]).clamp(true) : n => 7+7*Math.sqrt(n/most);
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
  // Reserve the tallest wrapped hint without exposing duplicate labels to assistive technology.
  const hintSizer = document.createElement('span');
  hintSizer.className = 'leo-hint-sizer';
  hintSizer.setAttribute('aria-hidden', 'true');
  const hintText = document.createElement('span');
  hintText.className = 'leo-hint-text';
  for (const item of items) {
    const sample = document.createElement('span'); sample.textContent = item.hint; hintSizer.append(sample);
  }
  hint.replaceChildren(hintSizer, hintText);
  let selectedTheme = null;
  let selectedHint = "";
  const buttons = new Map();
  const marks = new Map();
  function preview(parent, {id, reason}) {
    const template=document.getElementById('paper-preview-'+id);
    if (!template) return;
    const why=document.createElement('p'); why.className='paper-reason'; why.textContent=reason; parent.append(why);
    const card=template.content.cloneNode(true);
    parent.append(card);
  }
  function section(label, entries, empty, render) {
    if (!entries.length) return;
    const block = document.createElement('section');
    const heading = document.createElement('h4'); heading.textContent = label; block.append(heading);
    block.className = label === 'Related research themes' ? 'research-context' : label === 'Selected publications' ? 'research-papers' : 'research-context-resource';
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
  const glance = document.getElementById('leo-glance');
  function renderGlance() {
    glance.replaceChildren();
    const item=items.find(s=>s.theme && s.theme===selectedTheme);
    const heading=document.createElement('h3');
    heading.textContent=item?item.label:'Explore the research';
    glance.append(heading);
    const paragraph=value=>{const p=document.createElement('p');p.textContent=value;glance.append(p);};
    if(!item)paragraph('Select a star or research topic to see its connections here.');
    else {
      const papers=data.details[item.theme].papers;
      paragraph(papers.length+' of '+data.counts[item.theme]+' papers');
      const a=document.createElement('a'); a.href=item.href; a.textContent='Explore theme'; glance.append(a);
      const list=document.createElement('ul');
      for(const p of papers){
        const li=document.createElement('li'), b=document.createElement('button');
        b.type='button'; b.dataset.paperDetail=p.id; b.textContent=p.reason+': '+p.label+' ('+p.year+')';
        li.append(b);list.append(li);
      }
      if(papers.length)glance.append(list);
      const related=data.details[item.theme].related;
      if(related.length){
        paragraph('Related topics');
        const links=document.createElement('ul');for(const {id} of related){const r=items.find(s=>s.theme===id);if(!r)continue;const li=document.createElement('li');addLink(li,r.label,r.href);links.append(li);}glance.append(links);
      }
      const resources=[...data.details[item.theme].projects,...data.details[item.theme].references];
      if(resources.length){
        paragraph('Research resources');
        const links=document.createElement('ul');for(const r of resources){const li=document.createElement('li');addLink(li,r.title,r.href,'',true);links.append(li);}glance.append(links);
      }
    }
    glance.hidden=false;
    glance.scrollTop=0;
  }
  function expand(item) {
    content.replaceChildren(); content.hidden = !item.theme;
    if (!item.theme) return;
    const detail = data.details[item.theme];
    section('Selected publications', detail.papers, 'No papers featured here yet.', preview);
    section('Research projects', detail.projects, 'Explore the topic page for more information.', (li,p) => addLink(li,p.title,p.href,' — '+p.description,true));
    section('Research guides and methods', detail.references, 'Explore the topic page for more information.', (li,p) => addLink(li,p.title,p.href,' — '+p.description,true));
    section('Related research themes', detail.related, 'Explore the other research topics above.', (li,r) => {
      const button = document.createElement('button'); button.type = 'button'; button.textContent = r.title;
      button.addEventListener('click', () => { const next = items.find(s => s.theme === r.id); select(next); buttons.get(next.id).focus(); });
      li.append(button, document.createTextNode(r.shared ? ` — ${r.shared} shared paper${r.shared===1?'':'s'}` : ' — planets in binary stars'));
    });
    const all = document.createElement('a'); all.href = '../publications/'; all.textContent = 'View publications'; content.append(all);
  }
  function select(item) {
    for (const [id, button] of buttons) button.setAttribute('aria-pressed', String(id === item.id));
    for (const [id, mark] of marks) mark.classList.toggle('leo-selected', id === item.id);
    for (const {edge,line} of sharedLines) line.setAttribute("visibility", item.theme && [edge.source,edge.target].includes(item.theme) ? "visible" : "hidden");
    selectedTheme = item.theme || null;
    selectedHint = item.hint; hintText.textContent = selectedHint;
    document.getElementById('leo-details').hidden = !item.theme; // The section already states the central question.
    title.textContent = item.label;
    text.textContent = item.theme ? `${item.description} I have ${data.counts[item.theme]} papers on this topic.` : '';
    link.hidden = !item.href;
    if (item.href) { link.href = item.href; link.textContent = 'Explore ' + item.label; }
    else link.removeAttribute('href');
    expand(item);
    renderGlance();
    if (item.theme) document.dispatchEvent(new CustomEvent('research-topic', {detail: item.theme}));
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
    group.addEventListener("pointerenter", () => { hintText.textContent = item.hint; });
    group.addEventListener("pointerleave", () => { hintText.textContent = selectedHint; });
    group.append(hit, tip);
    if (item.role !== 'center') group.append(label);
    svg.append(group);
    group.addEventListener('click', () => select(item));
    marks.set(item.id, group);
    const button = document.createElement('button');
    button.type = 'button'; button.textContent = item.label; button.dataset.leoSelect = item.id; button.setAttribute('aria-controls','leo-details');
    button.addEventListener('click', () => select(item));
    button.addEventListener('focus', () => { group.classList.add('leo-focused'); hintText.textContent = item.hint; });
    button.addEventListener('blur', () => { group.classList.remove('leo-focused'); hintText.textContent = selectedHint; });
    selectors.append(button); buttons.set(item.id, button);
  }
  select(items.find(s => s.role === 'center'));
  controls.hidden = false;
})();

// Research explorer: narrows the static list of papers and adds the connected view.
(() => {
  'use strict';
  const explorer = document.getElementById('research-explorer');
  if (!explorer) return;
  const find = id => document.getElementById('explorer-' + id);
  const controls = find('controls'), topic = find('topic'), year = find('year'), status = find('status');
  const time = find('time'), connected = find('connected');
  const views = [...find('views').querySelectorAll('button')];
  const topics = [...time.children].map(lane => {
    const link = lane.querySelector('h3 a');
    return {id: lane.dataset.topic, lane, label: link.textContent, href: link.getAttribute('href')};
  });
  const papers = new Map();
  for (const {id, lane} of topics) for (const link of lane.querySelectorAll('a[data-paper]')) {
    const paper = papers.get(link.dataset.paper) || {id: link.dataset.paper, label: link.textContent, href: link.getAttribute('href'), year: link.closest('[data-year]').dataset.year, topics: []};
    paper.topics.push(id);
    papers.set(paper.id, paper);
  }
  let view = 'time', observer;

  function showTime() {
    for (const {id, lane} of topics) {
      let any = false;
      for (const row of lane.querySelectorAll('[data-year]')) {
        row.hidden = year.value !== 'all' && row.dataset.year !== year.value;
        any ||= !row.hidden;
      }
      lane.hidden = !any || (topic.value !== 'all' && id !== topic.value);
    }
  }
  function column(title, entries, kind) {
    const block = document.createElement('div'), heading = document.createElement('h3'), list = document.createElement('ul');
    heading.textContent = title;
    for (const entry of entries) {
      const item = document.createElement('li'), link = document.createElement('a');
      link.href = entry.href; link.dataset[kind] = entry.id;
      link.textContent = entry.label + (entry.year ? ` (${entry.year})` : '');
      item.append(link); list.append(item);
    }
    block.append(heading, list);
    return block;
  }
  function showConnected(shown) {
    observer?.disconnect();
    connected.replaceChildren();
    if (!shown.length) return;
    const ns = 'http://www.w3.org/2000/svg', drawing = document.createElementNS(ns, 'svg');
    for (const [name, value] of Object.entries({viewBox: '0 0 100 100', preserveAspectRatio: 'none', 'aria-hidden': 'true'})) drawing.setAttribute(name, value);
    const edges = shown.flatMap(paper => paper.topics.map(id => {
      const edge = document.createElementNS(ns, 'line');
      edge.dataset.paper = paper.id; edge.dataset.topic = id; drawing.append(edge);
      return edge;
    }));
    const reached = topics.filter(({id}) => shown.some(paper => paper.topics.includes(id)));
    connected.append(column('Papers', shown, 'paper'), drawing, column('Topics', reached, 'topic'));
    const box = (kind, id) => connected.querySelector(`a[data-${kind}="${id}"]`).getBoundingClientRect();
    const position = () => {
      const area = drawing.getBoundingClientRect();
      if (!area.height || !area.width) return; // Closed: measured when it opens.
      for (const edge of edges) {
        const a = box('paper', edge.dataset.paper), b = box('topic', edge.dataset.topic);
        const ends = {x1: (a.right - area.left) / area.width, y1: (a.top + a.height / 2 - area.top) / area.height, x2: (b.left - area.left) / area.width, y2: (b.top + b.height / 2 - area.top) / area.height};
        for (const [name, value] of Object.entries(ends)) edge.setAttribute(name, 100 * value);
      }
    };
    observer = new ResizeObserver(position);
    for (const node of [drawing, ...connected.querySelectorAll('a')]) observer.observe(node);
  }
  // Pointing at or focusing a link picks out its connections; following it needs no extra step.
  function highlight(link) {
    const {paper, topic: id} = link?.dataset || {};
    const near = new Set();
    for (const edge of connected.querySelectorAll('line')) {
      const on = edge.dataset.paper === paper || edge.dataset.topic === id;
      edge.classList.toggle('is-related', on);
      if (on) near.add(edge.dataset.paper).add(edge.dataset.topic);
    }
    for (const node of connected.querySelectorAll('a')) node.classList.toggle('is-related', near.has(node.dataset.paper || node.dataset.topic));
  }
  for (const type of ['pointerover', 'focusin']) connected.addEventListener(type, event => highlight(event.target.closest('a')));
  for (const type of ['pointerleave', 'focusout']) connected.addEventListener(type, () => highlight(null));

  function show() {
    const shown = [...papers.values()].filter(p => (topic.value === 'all' || p.topics.includes(topic.value)) && (year.value === 'all' || p.year === year.value))
      .sort((a, b) => a.year - b.year);
    for (const button of views) button.setAttribute('aria-pressed', String(button.dataset.view === view));
    time.hidden = view !== 'time';
    connected.hidden = view === 'time';
    showTime();
    if (view === 'connected') showConnected(shown); else { observer?.disconnect(); connected.replaceChildren(); }
    status.textContent = shown.length ? `Showing ${shown.length} of ${papers.size} selected papers.` : 'No papers here match this topic and year.';
  }
  // Back from a study returns to the same view, choices and open state.
  const remember = () => history.replaceState({...history.state, explorer: {open: explorer.open, view, topic: topic.value, year: year.value}}, '');
  const update = () => { show(); remember(); };
  for (const button of views) button.addEventListener('click', () => { view = button.dataset.view; update(); });
  topic.addEventListener('change', update);
  year.addEventListener('change', update);
  explorer.addEventListener('toggle', remember);
  document.addEventListener('research-topic', event => { topic.value = event.detail; update(); });
  const saved = history.state?.explorer;
  if (saved) { view = saved.view; topic.value = saved.topic; year.value = saved.year; explorer.open = saved.open; }
  controls.hidden = false;
  show();
})();
