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
  // Reserve the tallest wrapped hint without exposing duplicate labels to assistive technology.
  const hintSizer = document.createElement('span');
  hintSizer.className = 'leo-hint-sizer';
  hintSizer.setAttribute('aria-hidden', 'true');
  const hintText = document.createElement('span');
  hintText.className = 'leo-hint-text';
  for (const item of items) {
    const sample = document.createElement('span'); sample.textContent = item.label; hintSizer.append(sample);
  }
  hint.replaceChildren(hintSizer, hintText);
  let mode = 'constellation';
  let selectedTheme = null;
  let selectedPaper = null;
  let selectedLabel = "Heart of the Lion";
  const buttons = new Map();
  const marks = new Map();
  function preview(parent, id) {
    const template=document.getElementById('paper-preview-'+id);
    if (!template) return;
    const card=template.content.cloneNode(true);
    card.querySelectorAll('[data-paper-detail]').forEach(b=>{b.hidden=false;});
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
    const paper=data.papers.find(p=>p.id===selectedPaper);
    const visible=data.papers.filter(p=>mode==='constellation' || document.getElementById('leo-year').value==='all' || String(p.year)===document.getElementById('leo-year').value);
    const heading=document.createElement('h3');
    heading.textContent=paper?'Selected publication':item?item.label:'Explore the research';
    glance.append(heading);
    const paragraph=value=>{const p=document.createElement('p');p.textContent=value;glance.append(p);};
    if(!paper&&!item){paragraph('Select a star, research topic or publication to see its connections here.');}
    else {
      const papers=paper?[paper]:visible.filter(p=>p.themes.includes(item.theme));
      paragraph(paper?paper.title.replace(/:.*$/, ''):papers.length+' featured publication'+(papers.length===1?'':'s'));
      if(paper)paragraph(paper.result);
      if(item) {
        const a=document.createElement('a'); a.href=item.href; a.textContent='Explore theme'; glance.append(a);
      }
      const list=document.createElement('ul');
      for(const p of papers){
        const li=document.createElement('li'), b=document.createElement('button');
        b.type='button'; b.dataset.paperDetail=p.id; b.textContent=shortTitle(p)+' ('+p.year+')';
        b.setAttribute('aria-label','View research: '+p.title);li.append(b);list.append(li);
      }
      if(papers.length)glance.append(list);
      const related=paper?paper.themes:item?data.details[item.theme].related.map(r=>r.id):[];
      if(related.length){
        const label=document.createElement('p');label.textContent=paper?'Research topics':'Related topics';glance.append(label);
        const links=document.createElement('ul');for(const id of related){const r=items.find(s=>s.theme===id);if(!r)continue;const li=document.createElement('li');addLink(li,r.label,r.href);links.append(li);}glance.append(links);
      }
      if(item){
        const resources=[...data.details[item.theme].projects,...data.details[item.theme].references];
        if(resources.length){const label=document.createElement('p');label.textContent='Research resources';glance.append(label);}
        const links=document.createElement('ul');for(const r of resources){const li=document.createElement('li');addLink(li,r.title,r.href,'',true);links.append(li);}if(resources.length)glance.append(links);
      }
    }
    glance.hidden=false;
    glance.scrollTop=0;
  }
  function expand(item) {
    content.replaceChildren(); content.hidden = !item.theme;
    if (!item.theme) return;
    const detail = data.details[item.theme];
    section('Selected publications', detail.papers, 'No papers featured here yet.', (li,p) => preview(li,p.id));
    section('Research projects', detail.projects, 'Explore the topic page for more information.', (li,p) => addLink(li,p.title,p.href,' — '+p.description,true));
    section('Research guides and methods', detail.references, 'Explore the topic page for more information.', (li,p) => addLink(li,p.title,p.href,' — '+p.description,true));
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
    selectedTheme = item.theme || null;
    selectedLabel = item.label; hintText.textContent = selectedLabel;
    title.textContent = item.label;
    text.textContent = item.description + (item.theme ? ` Selected papers: ${data.counts[item.theme]} of ${data.publication_total}.` : ` Explore the stars to discover connections across my research.`);
    link.hidden = !item.href;
    if (item.href) { link.href = item.href; link.textContent = 'Explore ' + item.label; }
    else link.removeAttribute('href');
    expand(item);
    renderGlance();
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
    group.addEventListener("pointerenter", () => { hintText.textContent = item.label; });
    group.addEventListener("pointerleave", () => { hintText.textContent = selectedLabel; });
    group.append(hit, tip);
    if (item.role !== 'center') group.append(label);
    svg.append(group);
    group.addEventListener('click', () => select(item));
    marks.set(item.id, group);
    const button = document.createElement('button');
    button.type = 'button'; button.textContent = item.label; button.dataset.leoSelect = item.id; button.setAttribute('aria-controls','leo-details');
    button.addEventListener('click', () => select(item));
    button.addEventListener('focus', () => { group.classList.add('leo-focused'); hintText.textContent = item.label; });
    button.addEventListener('blur', () => { group.classList.remove('leo-focused'); hintText.textContent = selectedLabel; });
    selectors.append(button); buttons.set(item.id, button);
  }
  select(items.find(s => s.role === 'center'));
  controls.hidden = false;
  const modes = document.getElementById('leo-modes');
  const alternative = document.getElementById('leo-alternative');
  const year = document.getElementById('leo-year');
  const graph = document.getElementById('leo-mode-graph');
  const list = document.getElementById('leo-mode-list');
  for (const y of data.years) { const option = document.createElement('option'); option.value = String(y); option.textContent = String(y); year.append(option); }
  function element(tag, attrs, label) {
    const node = document.createElementNS(ns, tag); attributes(node, attrs);
    if (label) node.textContent = label;
    return node;
  }
  const details = document.getElementById('leo-publication-details');
  const themes = items.filter(i => i.theme);
  function shortTitle(p) { return p.title.split(':')[0].split(' around an Earth-mass')[0]; }
  function renderDetails() {
    details.replaceChildren();
    const p = data.papers.find(p => p.id === selectedPaper);
    const t = themes.find(t => t.theme === selectedTheme);
    const h = document.createElement('h4'); h.textContent = p ? p.title : t ? t.label : 'Explore the selected publications'; if (p && p.href) { h.textContent=''; addLink(h,p.title,p.href,'',true); } details.append(h);
    const paragraph = value => { const el = document.createElement('p'); el.textContent = value; details.append(el); };
    if (p) {
      h.textContent='Selected publication';
      preview(details,p.id);
      paragraph(p.themes.map(t => data.details[t].title).join(' · '));
    } else if (t) {
      paragraph(t.description); paragraph(`${data.papers.filter(p=>p.themes.includes(t.theme) && (year.value==='all' || String(p.year)===year.value)).length} explicitly associated papers in the current selection.`); addLink(details,'Explore '+t.label,t.href);
      for (const paper of data.papers.filter(p=>p.themes.includes(t.theme) && (year.value==='all' || String(p.year)===year.value))) preview(details,paper.id);
    } else paragraph('Choose a publication or research topic to see its details.');
  }
  function updateSelection() {
    for (const node of graph.querySelectorAll('button[data-paper],button[data-topic]')) {
      const active = node.dataset.paper ? node.dataset.paper === selectedPaper : node.dataset.topic === selectedTheme;
      node.setAttribute('aria-pressed',String(active));
      const p=data.papers.find(p=>p.id===node.dataset.paper);
      const related = selectedPaper ? data.papers.find(p=>p.id===selectedPaper).themes.includes(node.dataset.topic) : selectedTheme && p && p.themes.includes(selectedTheme);
      node.classList.toggle('leo-related',Boolean(related));
    }
    for (const edge of graph.querySelectorAll('.leo-mode-edge')) edge.classList.toggle('leo-related',Boolean(selectedPaper ? edge.dataset.paper===selectedPaper : selectedTheme && edge.dataset.topic===selectedTheme));
    renderDetails();
    renderGlance();
  }
  function node(label,kind,id) {
    const b=document.createElement('button'); b.type='button'; b.textContent=label; b.dataset[kind]=id; b.className='leo-mode-node'; b.setAttribute('aria-controls','leo-publication-details');
    b.addEventListener('click',()=>{selectedPaper=kind==='paper'?id:null; selectedTheme=kind==='topic'?id:null; updateSelection();}); return b;
  }
  function renderMode() {
    const overview = mode === 'constellation';
    root.hidden = !overview; controls.hidden = !overview; alternative.hidden = overview;
    for (const button of modes.querySelectorAll('button')) button.setAttribute('aria-pressed', String(button.dataset.mode === mode));
    document.getElementById('leo-mode-instruction').textContent=overview?'Select a star or research topic to explore its connections.':mode==='network'?'Select a publication or topic to highlight its connections.':'Select a year, topic or publication to explore the featured research.';
    document.getElementById('leo-active-lanes').hidden=mode!=='evolution';
    if (overview) return;
    const papers = data.papers.filter(p => year.value === 'all' || String(p.year) === year.value);
    if (!papers.some(p=>p.id===selectedPaper)) selectedPaper=null;
    document.getElementById('leo-mode-title').textContent = mode === 'network' ? 'Connected research' : 'Research through time';
    document.getElementById('leo-mode-status').textContent = `${papers.length} of ${data.publication_total} selected papers shown.`;
    graph.replaceChildren(); list.replaceChildren();
    graph.className=mode==='network'?'leo-network':'leo-timeline';
    if (mode==='network') {
      // Native HTML buttons provide full-size labels and identical renderer behavior.
      const left=document.createElement('div'), right=document.createElement('div');
      left.className='leo-network-column'; right.className='leo-network-column';
      for (const [column,label] of [[left,'Publications'],[right,'Research topics']]) { const h=document.createElement('h4');h.textContent=label;column.append(h); }
      for (const p of papers) {const slot=document.createElement('div');slot.className='leo-network-slot'; const b=node(shortTitle(p)+' ('+p.year+')','paper',p.id);slot.append(b);left.append(slot);}
      for (const t of themes) {const slot=document.createElement('div');slot.className='leo-network-slot';slot.append(node(t.label,'topic',t.theme));right.append(slot);}
      const drawing=element('svg',{viewBox:'0 0 100 100',preserveAspectRatio:'none','aria-hidden':'true'});
      drawing.classList.add('leo-network-lines');
      for (const p of papers) for (const t of p.themes) {const edge=element('line',{x1:0,y1:0,x2:100,y2:100,class:'leo-mode-edge'});edge.dataset.paper=p.id;edge.dataset.topic=t;drawing.append(edge);}
      graph.append(left,drawing,right);
      const position=()=>{if(!drawing.isConnected)return;const rect=drawing.getBoundingClientRect();if(!rect.height)return;for(const edge of drawing.children){const a=left.querySelector('[data-paper="'+edge.dataset.paper+'"]').getBoundingClientRect(),b=right.querySelector('[data-topic="'+edge.dataset.topic+'"]').getBoundingClientRect();attributes(edge,{x1:100*(a.right-rect.left)/rect.width,x2:100*(b.left-rect.left)/rect.width,y1:100*(a.top+a.height/2-rect.top)/rect.height,y2:100*(b.top+b.height/2-rect.top)/rect.height});}};
      requestAnimationFrame(position); if(window.ResizeObserver){const observer=new ResizeObserver(()=>{if(!drawing.isConnected)observer.disconnect();else position();});observer.observe(graph); observer.observe(left); observer.observe(right); for(const b of graph.querySelectorAll("button")) observer.observe(b); networkObserver=observer;}
    } else {
      const onlyPopulated=document.getElementById('leo-populated-only').checked;
      if(onlyPopulated && selectedTheme && !papers.some(p=>p.themes.includes(selectedTheme)))selectedTheme=null;
      const shownYears=data.years.filter(y=>papers.some(p=>p.year===y));
      for(const t of themes){
        if(onlyPopulated && !papers.some(p=>p.themes.includes(t.theme)))continue;
        const lane=document.createElement('section');lane.className='leo-time-lane';lane.append(node(t.label,'topic',t.theme));
        const associated=papers.filter(p=>p.themes.includes(t.theme));
        if(!associated.length){const empty=document.createElement('p');empty.className='leo-time-empty';empty.textContent='No featured papers in this selection.';lane.append(empty);}
        else {const years=document.createElement('div');years.className='leo-time-years';years.style.setProperty('--leo-years',String(Math.max(1,shownYears.length)));for(const y of shownYears){const cell=document.createElement('div');const h=document.createElement('strong');h.textContent=y;cell.append(h);for(const p of associated.filter(p=>p.year===y)){const slot=document.createElement('div');slot.append(node(shortTitle(p),'paper',p.id));cell.append(slot);}years.append(cell);}lane.append(years);}
        graph.append(lane);
      }
    }
    list.textContent=mode==='network'?'Lines connect featured publications to their research topics. Highlighted nodes and lines show the current selection.':'Each lane represents a research topic. A paper can appear in multiple lanes; empty lanes do not imply an absence of research.';
    updateSelection();
  }
  let networkObserver;
  function refresh(){if(networkObserver){networkObserver.disconnect();networkObserver=null;}renderMode();}
  for (const button of modes.querySelectorAll('button')) button.addEventListener('click',()=>{ mode=button.dataset.mode; if(mode==='constellation'){selectedPaper=null;select(themes.find(t=>t.theme===selectedTheme)||items.find(s=>s.role==='center'));} refresh(); });
  year.addEventListener('change',refresh);
  document.getElementById('leo-populated-only').addEventListener('change',event=>{
    if(event.target.checked && selectedTheme && !data.papers.some(p=>p.themes.includes(selectedTheme) && (year.value==='all'||String(p.year)===year.value))) selectedTheme=null;
    refresh();
  });
  document.getElementById('leo-clear-selection').addEventListener('click',()=>{selectedPaper=null;selectedTheme=null;updateSelection();});
  modes.hidden=false;
})();
