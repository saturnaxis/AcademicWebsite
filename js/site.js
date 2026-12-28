'use strict';
const projects = JSON.parse(document.querySelector('#project-data').textContent);
const config = JSON.parse(document.querySelector('#site-config').textContent);
const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const categories = ['all','education','research','games'];
let active = 'all';
let analyticsLoaded = false;
let analyticsConsent = false;
const analyticsValid = /^G-[A-Z0-9]+$/.test(config.analyticsMeasurementId || '');
const endpointValid = /^https:\/\/formspree\.io\/f\/[A-Za-z0-9]+$/.test(config.contactEndpoint || '');
// Visits are counted unless the visitor, or a browser that asks not to be tracked, says no. A browser that cannot keep the answer is not counted.
function getConsent(){try{return localStorage.getItem('bq-analytics');}catch{return 'unavailable';}}
function countsVisits(){const answer=getConsent();return answer===null?!(navigator.globalPrivacyControl||navigator.doNotTrack==='1'):answer==='allow';}
// The European Economic Area, the United Kingdom and Switzerland, where analytics cookies need the visitor's agreement. Google applies this by the visitor's region.
const cookieConsentRegions=['AT','BE','BG','CH','CY','CZ','DE','DK','EE','ES','FI','FR','GB','GR','HR','HU','IE','IS','IT','LI','LT','LU','LV','MT','NL','NO','PL','PT','RO','SE','SI','SK'];
function setConsent(value){try{localStorage.setItem('bq-analytics',value);}catch{}}
function applyConsent(allowed){
  analyticsConsent=analyticsValid && allowed;
  if(analyticsValid)window['ga-disable-'+config.analyticsMeasurementId]=!analyticsConsent;
  if(analyticsConsent)enableAnalytics();
  analyticsStatus();
}
function event(name, params = {}){
  if(analyticsLoaded && analyticsConsent && typeof window.gtag === 'function') window.gtag('event',name,params);
}
// Addresses go to Google without their query and fragment, which could hold more than the page.
function plainAddress(address){try{const url=new URL(address);return url.origin+url.pathname;}catch{return '';}}
function enableAnalytics(){
  if(!analyticsValid || !analyticsConsent || analyticsLoaded) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function(){window.dataLayer.push(arguments);};
  const advertising={ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'};
  window.gtag('consent','default',{analytics_storage:'granted',...advertising});
  if(getConsent()!=='allow')window.gtag('consent','default',{analytics_storage:'denied',...advertising,region:cookieConsentRegions});
  window.gtag('js',new Date());
  window.gtag('config',config.analyticsMeasurementId,{send_page_view:true,page_location:plainAddress(location.href),page_referrer:plainAddress(document.referrer),cookie_expires:31536000,allow_google_signals:false,allow_ad_personalization_signals:false});
  const script=document.createElement('script'); script.async=true;
  script.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(config.analyticsMeasurementId);
  document.head.append(script);analyticsLoaded=true;
}
// Google sets its cookies for the widest domain that a browser accepts, so expire them for each one.
function expireAnalyticsCookies(){
  try{
    const parts=location.hostname.split('.');
    const names=document.cookie.split(';').map(c=>c.split('=')[0].trim()).filter(name=>/^_ga(_|$)/.test(name));
    const domains=['',...parts.map((_,i)=>';domain='+parts.slice(i).join('.'))];
    names.forEach(name=>domains.forEach(domain=>{document.cookie=name+'=;max-age=0;path=/'+domain;}));
  }catch{}
}
function analyticsStatus(){
  $('#analytics-status').textContent=!analyticsValid?'Analytics is currently unavailable.':analyticsConsent?'Your visits are counted.':'Your visits are not counted.';
  $('#allow-analytics').disabled=!analyticsValid;
  $('#deny-analytics').disabled=!analyticsValid;
}
function chooseAnalytics(allowed){
  setConsent(allowed?'allow':'deny');
  if(allowed&&analyticsLoaded)window.gtag('consent','update',{analytics_storage:'granted'});
  applyConsent(allowed);
  if(!allowed)expireAnalyticsCookies();
}
$('#allow-analytics').addEventListener('click',()=>{if(analyticsValid)chooseAnalytics(true);});
$('#deny-analytics').addEventListener('click',()=>chooseAnalytics(false));
window.addEventListener('storage',e=>{if(e.key==='bq-analytics'||e.key===null)applyConsent(countsVisits());});
applyConsent(countsVisits());

function filter(category){
  active=(categories.includes(category)||$$('[data-filter]').some(b=>b.dataset.filter===category))?category:'all';
  if(!$('#search'))return;
  const query=$('#search').value.trim().toLowerCase();
  let count=0;
  $$('.project-card').forEach(card=>{
    const same=active==='all'||card.dataset.category===active||card.dataset.themeGroup===active;
    const matches=card.dataset.search.includes(query);
    card.hidden=!(same&&matches);
    count+=Number(!card.hidden);
  });
  $$('.catalog-group').forEach(group=>{group.hidden=!group.querySelector('.project-card:not([hidden])');});
  $$('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===active)));
  $$('.category[data-category]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.category===active)));
  $('#result-count').textContent=count+' project'+(count===1?'':'s');
  $('#empty').hidden=count!==0;
}
function choose(category){
  filter(category); event('select_content',{content_type:'category',content_id:category});
}
$$('[data-filter]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.filter)));
$$('.category[data-category]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.category)));
$$('[data-go-category]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.goCategory)));
$('#search')?.addEventListener('input',()=>filter(active));
const dialogOpeners=new WeakMap();
// A popup may open from the page, or from a control inside the details dialog that is already open.
const aboveOpenDialogs=opener=>$$('dialog[open]').every(dialog=>dialog.contains(opener));
function restoreDialogFocus(dialog){
  const opener=dialogOpeners.get(dialog);
  dialogOpeners.delete(dialog);
  if(!dialog.open && opener?.isConnected && aboveOpenDialogs(opener))opener.focus({preventScroll:true});
}
function closeDialog(dialog){
  if(!dialog.open)return;
  dialog.close();
  if(dialog.id==='video-dialog')$('#video-dialog-body').replaceChildren(); // Removing the player stops playback.
  restoreDialogFocus(dialog);
}
function openDialog(dialog, opener=document.activeElement){
  if(dialog.open || !aboveOpenDialogs(opener))return false;
  dialogOpeners.set(dialog,opener);
  dialog.showModal();
  dialog.querySelector('[data-close]').focus({preventScroll:true});
  return true;
}
$$('dialog').forEach(d=>{
  d.addEventListener('cancel',e=>{e.preventDefault();closeDialog(d);});
  // Native close events are queued; never let an old event steal focus from a new modal.
  d.addEventListener('close',()=>{if(!d.open)restoreDialogFocus(d);});
  d.addEventListener('keydown',e=>{
    if(e.key!=='Tab')return;
    const controls=[...d.querySelectorAll('button, a[href], input, select, textarea, [tabindex]')].filter(x=>x.tabIndex>=0 && !x.matches(':disabled') && x.getClientRects().length && getComputedStyle(x).visibility==='visible');
    if(!controls.length)return;
    const first=controls[0],last=controls[controls.length-1];
    if(e.shiftKey && document.activeElement===first){e.preventDefault();last.focus();}
    else if(!e.shiftKey && document.activeElement===last){e.preventDefault();first.focus();}
  });
  d.addEventListener('click',e=>{if(e.target===d){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)closeDialog(d);}});
});
$$('[data-close]').forEach(b=>b.addEventListener('click',()=>closeDialog(b.closest('dialog'))));
// Compact cards link to the full study. With scripting, a plain activation opens it in place.
const plainClick=event=>event.button===0 && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey;
document.addEventListener('click',event=>{
  const button=event.target.closest('[data-paper-detail]');
  if(!button || !plainClick(event) || document.querySelector('dialog[open]'))return;
  const template=document.getElementById('paper-detail-'+button.dataset.paperDetail);
  if(!template)return;
  event.preventDefault();
  $('#paper-dialog-body').replaceChildren(template.content.cloneNode(true));
  openDialog($('#paper-dialog'),button);
});
// Figures, videos and citations open in a popup. Their content is requested only now, and YouTube waits for play.
document.addEventListener('click',event=>{
  const link=event.target.closest('a[data-media-open]');
  if(!link || !plainClick(event))return;
  const kind=link.dataset.mediaOpen, dialog=$(`#${kind}-dialog`);
  const template=link.closest('.scientific-postcard,[data-media-card]').querySelector(`template[data-media="${kind}"]`);
  if(!template)return;
  event.preventDefault();
  if(!openDialog(dialog,link))return;
  $(`#${kind}-dialog-title`).textContent=template.dataset.title;
  if(kind!=='figure'){$(`#${kind}-dialog-body`).replaceChildren(document.importNode(template.content,true));return;}
  figures=[...template.content.querySelectorAll('img')];
  $('#figure-steps').hidden=figures.length<2;
  showFigure(0);
});
// A study's figures share one popup. Each image is requested when the reader reaches it; nothing advances by itself.
let figures=[], figureShown=0;
function showFigure(number){
  figureShown=(number+figures.length)%figures.length;
  const image=document.importNode(figures[figureShown],true);
  image.id='figure-image';
  image.style.setProperty('--ratio',image.getAttribute('width')/image.getAttribute('height')); // Fit the window height.
  $('#figure-viewport').replaceChildren(image);
  $('#figure-viewport').scrollTo(0,0);
  $('#figure-caption').replaceChildren(...document.importNode(figures[figureShown].nextElementSibling,true).childNodes);
  $('#figure-original').href=image.src;
  $('#figure-position').textContent=figures.length>1?`Figure ${figureShown+1} of ${figures.length}`:'';
}
$$('[data-figure-step]').forEach(b=>b.addEventListener('click',()=>showFigure(figureShown+Number(b.dataset.figureStep))));
$('#figure-dialog').addEventListener('keydown',event=>{
  const step={ArrowLeft:-1,ArrowRight:1}[event.key];
  // Inside the figure these keys scroll sideways.
  if(!step || figures.length<2 || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey || event.target.closest('#figure-viewport'))return;
  event.preventDefault();
  showFigure(figureShown+step);
});
// Carousel of media coverage, and of screenshots in a game's popup. A swipe scrolls it without help; the buttons move it by the cards in view. Nothing advances by itself.
function carousel(root){
  const track=root.querySelector('.carousel-track');
  const cards=[...track.children], steps=root.querySelector('.carousel-steps');
  let first=0, inView=1, target=null; // target: where a button is taking the track.
  const place=i=>cards[i].offsetLeft-cards[0].offsetLeft;
  function mark(){
    if(target!==null){
      if(Math.abs(track.scrollLeft-Math.min(place(target),track.scrollWidth-track.clientWidth))>2)return;
      target=null;
    }
    const pitch=place(1);
    inView=Math.max(1,Math.round(track.clientWidth/pitch));
    label(Math.round(track.scrollLeft/pitch));
  }
  function label(start){
    first=Math.max(0,Math.min(start,cards.length-inView));
    const last=first+inView;
    cards.forEach((card,i)=>{card.inert=i<first||i>=last;}); // Tab reaches only the cards in view.
    steps.querySelector('p').textContent=(inView>1?`${first+1}–${last}`:first+1)+` of ${cards.length}`;
  }
  function move(step){
    const end=cards.length-inView;
    const next=step>0?(first===end?0:Math.min(end,first+inView)):(first===0?end:Math.max(0,first-inView));
    label(next);
    target=next;
    track.scrollLeft=place(next);
    mark();
  }
  steps.addEventListener('click',event=>{
    const button=event.target.closest('[data-carousel-step]');
    if(button)move(Number(button.dataset.carouselStep));
  });
  steps.addEventListener('keydown',event=>{
    const step={ArrowLeft:-1,ArrowRight:1}[event.key];
    if(!step || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey)return;
    event.preventDefault();
    move(step);
  });
  track.addEventListener('scroll',mark,{passive:true});
  for(const type of ['pointerdown','wheel','touchstart'])track.addEventListener(type,()=>{target=null;},{passive:true});
  new ResizeObserver(()=>{target=null;mark();}).observe(track);
  steps.hidden=false;
  mark();
}
if($('#in-the-media'))carousel($('#in-the-media'));
// Copy an entry; if the browser refuses, select it so that one keystroke copies it.
$('#citation-dialog').addEventListener('click',async event=>{
  const button=event.target.closest('[data-copy]');
  if(!button)return;
  const entry=button.parentElement.querySelector('pre'), status=$('#citation-dialog .copy-status');
  try{
    await navigator.clipboard.writeText(entry.textContent);
    status.textContent=button.dataset.copy+' entry copied.';
  }catch{
    getSelection().selectAllChildren(entry);
    status.textContent=button.dataset.copy+' entry selected. Press Ctrl+C or Command+C to copy it.';
  }
});
$$('[data-course-detail]').forEach(button=>button.addEventListener('click',()=>{
  const dialog=$('#course-dialog'), template=document.getElementById('course-detail-'+button.dataset.courseDetail);
  if(!template || document.querySelector('dialog[open]'))return;
  $('#course-detail-body').replaceChildren(template.content.cloneNode(true));
  const title=dialog.querySelector('[data-course-title]');
  $('#course-detail-title').textContent=title.textContent;
  title.remove();
  openDialog(dialog,button);
}));
$$('[data-project-detail]').forEach(b=>b.addEventListener('click',()=>{
  const p=projects.find(x=>x.id===b.dataset.projectDetail);if(!p)return;
  const dialog=$('#project-dialog'), root=dialog.dataset.root;
  const routes=JSON.parse($('#category-routes').textContent);
  const route=routes[p.category];
  const category=route[0].toUpperCase()+route.slice(1);
  dialog.dataset.category=p.category;
  $('#project-kind').textContent=category+' · '+p.kind;
  $('#project-group').textContent=p.group||'';
  $('#project-group').hidden=!p.group||p.category==='games';
  const image=$('#project-image'), fallback=root+'assets/images/tile-'+p.category+'.svg';
  const artButton=image.parentElement.querySelector('.artwork-info');
  artButton.hidden=!p.artwork?.credit;artButton.setAttribute('aria-expanded','false');artButton.nextElementSibling.hidden=true;
  $('#project-art-credit').textContent=p.artwork?.credit||'';
  if(p.artwork?.url){const source=document.createElement('a');source.href=p.artwork.url;source.textContent='Source';$('#project-art-credit').append(' ',source);}
  image.onerror=()=>{image.onerror=null;image.alt='';image.src=fallback;artButton.hidden=true;artButton.nextElementSibling.hidden=true;};
  image.alt=p.artwork?.alt||'';
  image.src=p.artwork?root+p.artwork.path:fallback;
  image.hidden=false;
  $('#project-category-link').href=root+route+'/';
  $('#project-category-link').textContent='Browse '+category;

  $('#project-title').textContent=p.title;
  $('#project-description').textContent=p.description;
  $('#project-launch').href=p.homepage||p.repo;
  const isGame=p.category==='games', launch=isGame?'Play':p.homepage?'Open project':'Open repository';
  $('#project-launch').textContent=launch+' ↗';
  $('#project-launch').setAttribute('aria-label',launch+': '+p.title+' (opens in new tab)');
  $('#project-launch').dataset.launch=p.id;
  $('#project-repo').href=p.repo;
  $('#project-repo').hidden=!p.homepage;
  $('#project-repo').textContent=isGame?'GitHub':'GitHub repository';
  $('#project-actions').classList.toggle('postcard-links',isGame);
  const details=isGame?document.getElementById('game-details-'+p.id):null;
  $('#project-more').replaceChildren(...(details?[document.importNode(details.content,true)]:[]));
  const gallery=$('#project-more .game-gallery');
  $('#project-gallery').replaceChildren(...(gallery?[gallery]:[]));
  $('#project-gallery').hidden=!gallery;
  const facts=$('#project-more .game-facts');
  $('#project-facts').replaceChildren(...(facts?[facts]:[]));
  $('#project-facts').hidden=!facts;
  const synopsis=$('#project-more .game-synopsis');
  if(synopsis){$('#project-description').textContent=synopsis.textContent;synopsis.remove();}
  image.parentElement.hidden=Boolean(gallery);
  $('#project-more').hidden=!details;
  $('#project-developed').hidden=Boolean(details);
  $('#project-repo').setAttribute('aria-label','GitHub repository: '+p.title+' (opens in new tab)');
  $('#project-repo').dataset.launch=p.id;
  openDialog($('#project-dialog'),b);
  // Firefox hands a new gallery the scroll position of the one shown before it.
  if(gallery){gallery.querySelector('.carousel-track').scrollTo({left:0,behavior:'instant'});carousel(gallery);}
  event('select_content',{content_type:p.category+' details',content_id:p.id});
}));
document.addEventListener('click',e=>{
  const link=e.target.closest('a[data-launch]');
  if(link){const p=projects.find(x=>x.id===link.dataset.launch);if(p)event('select_content',{content_type:p.category,content_id:p.id});}
  // Which paper was opened, and where: arXiv, Journal or SciX.
  const paper=e.target.closest('.postcard-links a[href^="http"]'), card=paper?.closest('[id^="paper-"]');
  if(card)event('select_content',{content_type:'paper: '+paper.firstChild.textContent.trim(),content_id:card.id.slice(6)});
});
$$('[data-print]').forEach(b=>{b.hidden=false;b.addEventListener('click',()=>print());});
$$('[data-contact]').forEach(b=>b.addEventListener('click',()=>{openDialog($('#contact-dialog'),b);event('contact_open');}));
$$('[data-privacy]').forEach(b=>b.addEventListener('click',()=>openDialog($('#privacy-dialog'),b)));
if(endpointValid){$('#contact-note').textContent='Formspree delivers your message to me. Please give an email address where I can reply.';$('#send-button').textContent='Send message';}
const contactStatus=$('#form-status');
let sending=false;
function contactResult(text,failed=false){
  contactStatus.textContent=text;contactStatus.classList.toggle('failed',failed);
  contactStatus.scrollIntoView({block:'nearest',behavior:'instant'});
}
// Formspree answers {next} for an accepted message and {errors:[{code,field,message}]} or {error} otherwise.
function contactProblem(status,answer){
  if((answer?.errors||[]).some(e=>e.field==='email'||e.code==='TYPE_EMAIL')){$('#contact-form').elements.email.focus();return 'Please check your email address, then send the message again.';}
  if(status===429)return 'Too many messages are arriving right now. Please try again in a few minutes.';
  if(status>=500)return 'The delivery service has a problem right now. Please try again later.';
  return 'The form cannot take messages right now. Please try again another day.';
}
$('#contact-form').addEventListener('submit',async e=>{
  e.preventDefault();const form=e.currentTarget;const submit=$('#send-button');
  if(sending||!form.reportValidity())return;
  if(!endpointValid){form.reset();contactResult('Preview complete. No message was sent or stored.');return;}
  const kept=' Your message is still in the form.';
  if(form.elements._gotcha.value){contactResult('The message could not be sent.'+kept,true);return;}
  // The button keeps the keyboard focus while the message is on its way, so it is not disabled.
  sending=true;submit.setAttribute('aria-disabled','true');contactResult('Sending…');
  try{
    // Formspree accepts messages from this site only, so it needs the site's origin. It never receives the page's path.
    const response=await fetch(config.contactEndpoint,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'},credentials:'omit',redirect:'error',referrerPolicy:'strict-origin-when-cross-origin',signal:AbortSignal.timeout(20000)});
    const answer=await response.json().catch(()=>null);
    if(response.ok&&!answer?.errors&&!answer?.error){form.reset();contactResult('Thank you. Your message was sent.');event('contact_submit');}
    else contactResult(contactProblem(response.status,answer)+kept,true);
  }catch(error){
    contactResult((error.name==='TimeoutError'?'No confirmation arrived, so your message may or may not have been sent. Please wait a few minutes before sending it again.':'The message could not be sent. Please check your connection and try again.')+kept,true);
  }finally{sending=false;submit.removeAttribute('aria-disabled');}
});
$('#contact-form').addEventListener('input',()=>{if(!sending)contactStatus.textContent='';});
// Enable controls only after the safe submit handler is installed.
$('#contact-fields').disabled=false;
$('#send-button').disabled=false;
filter('all');
// Legacy contact URL redirects to this hash.
function openContactFromHash(){if(location.hash==='#contact')openDialog($('#contact-dialog'));}
window.addEventListener('hashchange',openContactFromHash);
openContactFromHash();
// Optional project artwork falls back to the local category illustration on failure.
$$('img[data-fallback]').forEach(img=>{
  const fallback=()=>{if(img.dataset.fallback){img.src=img.dataset.fallback;img.alt='';delete img.dataset.fallback;img.dataset.fallbackUsed='true';const button=img.closest('.artwork-local')?.querySelector(':scope > .artwork-info');if(button){button.hidden=true;button.nextElementSibling.hidden=true;button.dataset.unavailable='true';}}};
  img.addEventListener('error',fallback,{once:true});
  if(img.complete && !img.naturalWidth)fallback();
});

// Local display preference only; independent of analytics consent.
(function(){
 const root=document.documentElement, media=matchMedia('(prefers-color-scheme: dark)'), select=document.querySelector('#theme-toggle');
 if(!select)return;
 let preference=root.dataset.themePreference||'system';
 try{preference=localStorage.getItem('bq-theme')||preference;}catch{}
 if(!['system','light','dark'].includes(preference))preference='system';
 function apply(){
  const theme=preference==='system'?(media.matches?'dark':'light'):preference;
  root.dataset.theme=theme;root.dataset.themePreference=preference;select.dataset.preference=preference;
  const modes=['system','light','dark'], next=modes[(modes.indexOf(preference)+1)%3];
  const label=v=>v[0].toUpperCase()+v.slice(1);
  select.setAttribute('aria-label',`Color theme: ${label(preference)}; switch to ${label(next)}`);select.title=select.getAttribute('aria-label');
  select.querySelector('path').setAttribute('d',({system:'M3 4h18v13H3z M8 21h8 M12 17v4',light:'M12 2v2 M12 20v2 M2 12h2 M20 12h2 M5 5l2 2 M17 17l2 2 M5 19l2-2 M17 7l2-2 M12 7a5 5 0 1 0 0 10a5 5 0 1 0 0-10',dark:'M20 15A9 9 0 0 1 9 4a9 9 0 1 0 11 11Z'})[preference]);
  document.querySelector('meta[name="theme-color"]').content=theme==='dark'?'#12243a':'#e9f0f5';
 }
 select.addEventListener('click',()=>{const modes=['system','light','dark'];preference=modes[(modes.indexOf(preference)+1)%3];try{localStorage.setItem('bq-theme',preference);}catch{}apply();});
 media.addEventListener('change',()=>{if(preference==='system')apply();});
 window.addEventListener('storage',e=>{if(e.key==='bq-theme'||e.key===null){preference=['light','dark'].includes(e.newValue)?e.newValue:'system';apply();}});
 apply();select.hidden=false;
})();

// Sections that start closed on phones open for a link to them, for print, and when the window becomes wide.
(() => {
  const folds = $$('details.fold');
  const open = hash => {
    const target = hash.length > 1 && document.getElementById(hash.slice(1));
    const fold = target && (target.closest('details.fold') || target.querySelector(':scope > details.fold'));
    if (!fold || fold.open) return null;
    fold.open = true;
    return target;
  };
  document.addEventListener('click', e => { const link = e.target.closest('a[href^="#"]'); if (link) open(link.hash); }, true);
  const arrive = () => open(location.hash)?.scrollIntoView();
  window.addEventListener('hashchange', arrive);
  arrive();
  matchMedia('(max-width:600px)').addEventListener('change', e => { if (!e.matches) folds.forEach(fold => { fold.open = true; }); });
  let closed = [];
  window.addEventListener('beforeprint', () => { closed = $$('details.fold,details.paper-notes').filter(fold => !fold.open); closed.forEach(fold => { fold.open = true; }); });
  window.addEventListener('afterprint', () => closed.forEach(fold => { fold.open = false; }));
})();

// Keep sequential keyboard navigation aligned with the responsive header layout.
(function(){
 const header=document.querySelector('.header-inner'), nav=header.querySelector('nav'), controls=header.querySelector('.header-controls');
 const desktop=matchMedia('(min-width:1101px)');
 function order(){const active=document.activeElement; if(desktop.matches){if(nav.nextElementSibling!==controls)nav.after(controls);}else if(controls.nextElementSibling!==nav)nav.before(controls); if(controls.contains(active)&&document.activeElement!==active)active.focus();}
 order();desktop.addEventListener('change',order);
})();
// Enhance native playback only when JavaScript is available.
document.querySelectorAll('.unk-media video').forEach(video=>{
 const button=video.parentElement.querySelector('.unk-play'), message=video.closest('.unk-media').querySelector('.media-error');
 if(!button)return;
 function sync(){button.hidden=!!video.error||(!video.paused&&!video.ended);}
 button.addEventListener('click',()=>{video.focus();video.play().catch(()=>{sync();if(message)message.hidden=false;});});
 for(const event of ['play','pause','ended'])video.addEventListener(event,sync);
 video.addEventListener('error',()=>{sync();if(message)message.hidden=false;});
 sync();
});

// Image-local attribution; footer disclosures remain native without JS.
function initArtwork(scope=document){
 scope.querySelectorAll('.artwork-info:not(.dialog-art .artwork-info):not([data-unavailable])').forEach(button=>{button.hidden=false;});
}
function closeArtwork(button){
 button.nextElementSibling.hidden=true;button.setAttribute('aria-expanded','false');button.focus();
}
initArtwork();
document.addEventListener('click',event=>{
 const button=event.target.closest('.artwork-info');
 const heroPanel=document.querySelector('.hero > .artwork-overlay:not([hidden])');
 if(heroPanel&&!heroPanel.contains(event.target)&&button!==heroPanel.previousElementSibling){
  const opener=heroPanel.previousElementSibling;
  // Preserve the focus of an independently activated control.
  const restore=heroPanel.contains(document.activeElement)||document.activeElement===document.body;
  heroPanel.hidden=true;opener.setAttribute('aria-expanded','false');if(restore)opener.focus();
 }
 if(button){event.preventDefault();const panel=button.nextElementSibling;if(!panel.hidden){closeArtwork(button);return;}panel.hidden=false;button.setAttribute('aria-expanded','true');panel.querySelector('.artwork-dismiss').focus();return;}
 const panel=event.target.closest('.artwork-overlay');
 if(panel&&!event.target.closest('a'))closeArtwork(panel.previousElementSibling);
});
document.addEventListener('keydown',event=>{
 if(event.key!=='Escape')return;
 const panel=event.target.closest('.artwork-local')?.querySelector(':scope > .artwork-overlay:not([hidden])');
 if(panel){event.preventDefault();event.stopPropagation();closeArtwork(panel.previousElementSibling);}
},true);

// Keep direct links available without JS; collapse the theme list on narrow screens.
(() => {
 const menu=document.querySelector('#research-themes details');
 if (!menu) return;
 const narrow=matchMedia('(max-width:900px)');
 const update=()=>{if (!menu.contains(document.activeElement)) menu.open=!narrow.matches;};
 update(); narrow.addEventListener('change',update);
})();

// One set of ordinary fragment links remains available without scripting.
(() => {
  const contents = document.querySelector('.research-contents');
  if (!contents) return;
  const toggle = contents.querySelector('#contents-toggle');
  const nav = contents.querySelector('nav');
  const label = toggle.querySelector('.contents-label'), place = toggle.querySelector('.contents-place');
  const narrow = matchMedia('(max-width:900px)');
  const links = [...nav.querySelectorAll('a')];
  const sections = links.map(link => document.getElementById(link.hash.slice(1)));
  const margins = sections.map(section => parseFloat(getComputedStyle(section).scrollMarginTop) || 0);
  const setOpen = open => {
    nav.hidden = narrow.matches && !open;
    toggle.setAttribute('aria-expanded', String(!nav.hidden));
  };
  function resize() {
    const active = document.activeElement;
    toggle.hidden = !narrow.matches;
    setOpen(false);
    if (narrow.matches && nav.contains(active)) toggle.focus({preventScroll:true});
    if (!narrow.matches && active === toggle) links[0].focus({preventScroll:true});
  }
  contents.classList.add('enhanced');
  resize();
  narrow.addEventListener('change', resize);
  toggle.addEventListener('click', () => setOpen(nav.hidden));
  contents.addEventListener('keydown', e => {
    if (e.key === 'Escape' && narrow.matches && !nav.hidden) {
      e.preventDefault();
      setOpen(false);
      toggle.focus({preventScroll:true});
    }
  });
  document.addEventListener('click', e => {
    if (narrow.matches && !contents.contains(e.target)) setOpen(false);
  });
  document.addEventListener('focusin', e => {
    if (narrow.matches && !contents.contains(e.target)) setOpen(false);
  });
  links.forEach((link, i) => {
    const target = sections[i];
    if (!target.matches('input')) target.tabIndex = -1;
    link.addEventListener('click', e => {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || e.button !== 0) return;
      setOpen(false);
      target.focus({preventScroll:true});
      // Keep native fragment navigation, history and Back behavior.
    });
  });
  function markCurrent() {
    const edge = (narrow.matches ? toggle.offsetHeight : 0) + 32;
    let current = -1;
    sections.forEach((section, i) => {
      if (!links[i].hidden && section.getBoundingClientRect().top - margins[i] <= edge) current = i;
    });
    // The last sections cannot reach the top of a tall window: at the end of the page, mark the chosen one or the last.
    if (current >= 0 && scrollY + innerHeight >= document.documentElement.scrollHeight - 2) {
      const chosen = links.findIndex(link => link.hash === location.hash);
      current = chosen > current ? chosen : links.findLastIndex(link => !link.hidden);
    }
    links.forEach((link, i) => {
      if (i === current) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    // The menu button names the section in view; above the first one it says what it opens.
    const name = current < 0 ? '' : links[current].dataset.place || links[current].textContent;
    if (place.textContent !== name) place.textContent = name;
    label.classList.toggle('sr-only', Boolean(name));
  }
  let pending = false;
  function schedule() {
    if (pending) return;
    pending = true;
    requestAnimationFrame(() => { pending = false; markCurrent(); });
  }
  window.addEventListener('scroll', schedule, {passive:true});
  window.addEventListener('resize', schedule);
  window.addEventListener('pageshow', schedule);
  // A search on Publications hides years without a match; their links go with them.
  function sync() {
    links.forEach((link, i) => { link.hidden = Boolean(sections[i].closest('[hidden]')); });
    markCurrent();
  }
  // Watch only the content: changing the links themselves must not start this again.
  const content = document.querySelector('.contents-main');
  if (content) new MutationObserver(sync).observe(content, {subtree:true, attributes:true, attributeFilter:['hidden']});
  sync();
})();

// Theme pages: filter studies, and always reveal the one named in a shared address.
(() => {
  const studies = document.querySelector('.theme-postcards');
  if (!studies) return;
  const cards = [...studies.children];
  const controls = document.querySelector('.study-filter');
  const search = document.querySelector('#study-search');
  const video = document.querySelector('#study-video');
  const plain = text => text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  const text = card => plain(['.postcard-headline', '.postcard-title', '.postcard-authors']
    .map(part => card.querySelector(part)?.textContent || '').join(' '));
  function apply() {
    if (!controls) return;
    const words = plain(search.value).split(/\s+/).filter(Boolean);
    let shown = 0;
    cards.forEach(card => {
      const content = text(card);
      card.hidden = !words.every(word => content.includes(word)) || Boolean(video?.checked && !card.querySelector('[data-media-open=video]'));
      const entry = document.querySelector('.study-index a[href="#' + card.id + '"]');
      if (entry) entry.parentElement.hidden = card.hidden;
      shown += Number(!card.hidden);
    });
    document.querySelector('#study-count').textContent = shown === cards.length ? cards.length + ' studies'
      : shown ? shown + ' of ' + cards.length + ' studies' : 'No studies match. Clear the search to see all ' + cards.length + '.';
  }
  function reveal() {
    const card = cards.find(item => '#' + item.id === location.hash);
    if (!card) return;
    if (card.hidden) {
      search.value = '';
      if (video) video.checked = false;
      apply();
      card.scrollIntoView();
    }
    // Continue keyboard navigation from the study without moving the page again.
    card.tabIndex = -1;
    card.focus({preventScroll:true});
  }
  if (controls) {
    controls.hidden = false;
    search.addEventListener('input', apply);
    video?.addEventListener('change', apply);
  }
  apply();
  window.addEventListener('hashchange', reveal);
  window.addEventListener('pageshow', event => {
    apply(); // Browsers restore field values on Back; match the list to them.
    const back = event.persisted || performance.getEntriesByType('navigation')[0]?.type === 'back_forward';
    if (!back) reveal();
  });
})();

// Publications: filter the paper list, and always reveal the paper named in a shared address.
(() => {
  const list = document.querySelector('#paper-years');
  if (!list) return;
  const papers = [...list.querySelectorAll('.paper-list > li')];
  const search = $('#paper-search'), topic = $('#paper-topic'), year = $('#paper-year'), led = $('#paper-led'), story = $('#paper-story'), reset = $('#paper-reset');
  const plain = text => text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  const content = new Map(papers.map(paper => [paper, plain(paper.querySelector('h3').textContent + ' '
    + paper.querySelector('.paper-authors').textContent + ' ' + (paper.dataset.authors || ''))]));
  // The book is not one of the papers counted here, but the search above it must find or hide it too.
  const books = document.querySelector('#books')?.closest('section');
  const years = new Map(papers.map(paper => [paper, paper.closest('.paper-year').querySelector('h2').textContent]));
  function apply() {
    const words = plain(search.value).split(/\s+/).filter(Boolean);
    let shown = 0;
    papers.forEach(paper => {
      const topics = paper.dataset.topics.split(' ');
      paper.hidden = !(words.every(word => content.get(paper).includes(word))
        && (topic.value === 'all' || topics.includes(topic.value))
        && (year.value === 'all' || years.get(paper) === year.value)
        && (!led.checked || 'led' in paper.dataset) && (!story.checked || 'story' in paper.dataset));
      shown += Number(!paper.hidden);
    });
    list.querySelectorAll('.paper-year').forEach(section => { section.hidden = !section.querySelector('.paper-list > li:not([hidden])'); });
    if (books) {
      const rows = [...books.querySelectorAll('.paper-list > li')];
      rows.forEach(book => {
        const text = plain(book.querySelector('h3').textContent + ' ' + book.querySelector('.paper-authors').textContent);
        book.hidden = !(words.every(word => text.includes(word)) && topic.value === 'all'
          && (year.value === 'all' || book.querySelector('.paper-source').textContent.includes(year.value)) && (!led.checked || 'led' in book.dataset)
          && (!story.checked || 'story' in book.dataset));
      });
      books.hidden = rows.every(book => book.hidden);
    }
    $('#paper-count').textContent = shown === papers.length ? papers.length + ' papers'
      : shown ? shown + ' of ' + papers.length + ' papers' : 'No papers match.';
    reset.hidden = shown === papers.length;
  }
  function clear() { search.value = ''; topic.value = 'all'; year.value = 'all'; led.checked = false; story.checked = false; apply(); }
  function reveal() {
    const paper = document.getElementById(location.hash.slice(1));
    if (!paper?.matches('.paper-list > li')) return;
    if (paper.hidden || paper.closest('.paper-year').hidden) { clear(); paper.scrollIntoView(); }
    // Continue keyboard navigation from the paper without moving the page again.
    paper.tabIndex = -1;
    paper.focus({preventScroll:true});
  }
  document.querySelector('.paper-filter').hidden = false;
  search.addEventListener('input', apply);
  [topic, year, led, story].forEach(control => control.addEventListener('change', apply));
  reset.addEventListener('click', () => { clear(); search.focus(); });
  apply();
  window.addEventListener('hashchange', reveal);
  window.addEventListener('pageshow', event => {
    apply(); // Browsers restore field values on Back; match the list to them.
    const back = event.persisted || performance.getEntriesByType('navigation')[0]?.type === 'back_forward';
    if (!back) reveal();
  });
})();
