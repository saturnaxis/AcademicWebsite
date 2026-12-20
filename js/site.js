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
function getConsent(){try{return localStorage.getItem('bq-analytics');}catch{return null;}}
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
function enableAnalytics(){
  if(!analyticsValid || !analyticsConsent || analyticsLoaded) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = function(){window.dataLayer.push(arguments);};
  window.gtag('js',new Date());
  window.gtag('config',config.analyticsMeasurementId,{send_page_view:true,allow_google_signals:false,allow_ad_personalization_signals:false});
  const script=document.createElement('script'); script.async=true;
  script.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(config.analyticsMeasurementId);
  document.head.append(script);analyticsLoaded=true;
}
function analyticsStatus(){
  $('#analytics-status').textContent=!analyticsValid?'Analytics is not configured in this prototype.':analyticsConsent?'Optional analytics is enabled.':'Optional analytics is off.';
  $('#allow-analytics').disabled=!analyticsValid;
  $('#deny-analytics').disabled=!analyticsValid;
}
$('#allow-analytics').addEventListener('click',()=>{if(analyticsValid){setConsent('allow');applyConsent(true);}});
$('#deny-analytics').addEventListener('click',()=>{setConsent('deny');applyConsent(false);});
window.addEventListener('storage',e=>{if(e.key==='bq-analytics'||e.key===null)applyConsent(getConsent()==='allow');});
applyConsent(getConsent()==='allow');

function filter(category){
  active=categories.includes(category)?category:'all';
  if(!$('#search'))return;
  const query=$('#search').value.trim().toLowerCase();
  let count=0;
  $$('.project-card').forEach(card=>{
    const same=active==='all'||card.dataset.category===active;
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
  filter(category); event('project_category_select',{project_category:category});
}
$$('[data-filter]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.filter)));
$$('.category[data-category]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.category)));
$$('[data-go-category]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.goCategory)));
$('#search')?.addEventListener('input',()=>filter(active));
const dialogOpeners=new WeakMap();
function openDialog(dialog){if(!dialog.open){dialogOpeners.set(dialog,document.activeElement);dialog.showModal();}}
$$('dialog').forEach(d=>d.addEventListener('close',()=>{const opener=dialogOpeners.get(d);if(opener?.isConnected)opener.focus();}));
$$('[data-close]').forEach(b=>b.addEventListener('click',()=>b.closest('dialog').close()));
$$('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close();}}));
$$('[data-project-detail]').forEach(b=>b.addEventListener('click',()=>{
  const p=projects.find(x=>x.id===b.dataset.projectDetail);if(!p)return;
  const dialog=$('#project-dialog'), root=dialog.dataset.root;
  const category=p.category[0].toUpperCase()+p.category.slice(1);
  dialog.dataset.category=p.category;
  $('#project-kind').textContent=category+' · '+p.kind;
  $('#project-group').textContent=p.group||'';
  $('#project-group').hidden=!p.group;
  const image=$('#project-image'), fallback=root+'assets/images/tile-'+p.category+'.svg';
  image.onerror=()=>{image.onerror=null;image.alt='';image.src=fallback;};
  image.alt=p.artwork?.alt||'';
  image.src=p.artwork?root+p.artwork.path:fallback;
  image.hidden=false;
  $('#project-category-link').href=root+p.category+'/';
  $('#project-category-link').textContent='Browse '+category;

  $('#project-title').textContent=p.title;
  $('#project-description').textContent=p.description;
  $('#project-launch').href=p.homepage||p.repo;
  $('#project-launch').textContent=p.homepage?'Open project ↗':'Open repository ↗';
  $('#project-launch').setAttribute('aria-label',(p.homepage?'Open project: ':'Open repository: ')+p.title+' (opens in new tab)');
  $('#project-launch').dataset.launch=p.id;
  $('#project-repo').href=p.repo;
  $('#project-repo').hidden=!p.homepage;
  $('#project-repo').setAttribute('aria-label','GitHub repository: '+p.title+' (opens in new tab)');
  $('#project-repo').dataset.launch=p.id;
  openDialog($('#project-dialog'));event('project_detail_view',{project_id:p.id,project_category:p.category});
}));
document.addEventListener('click',e=>{
  const link=e.target.closest('a[data-launch]');
  if(link){const p=projects.find(x=>x.id===link.dataset.launch);if(p)event('project_click',{project_id:p.id,project_category:p.category});}
});
$$('[data-contact]').forEach(b=>b.addEventListener('click',()=>{openDialog($('#contact-dialog'));event('contact_open');}));
$$('[data-privacy]').forEach(b=>b.addEventListener('click',()=>openDialog($('#privacy-dialog'))));
if(endpointValid){$('#contact-note').textContent='Send a message using our contact form. Your details will be submitted to the form provider for delivery.';$('#send-button').textContent='Send message';}
$('#contact-form').addEventListener('submit',async e=>{
  e.preventDefault();const form=e.currentTarget;const status=$('#form-status');const submit=$('#send-button');
  if(!form.reportValidity())return;
  if(!endpointValid){form.reset();status.textContent='Preview complete. No message was sent or stored.';return;}
  if(form.elements._gotcha.value){form.reset();status.textContent='Unable to send. Please try again later.';return;}
  submit.disabled=true;status.textContent='Sending…';
  try{
    const response=await fetch(config.contactEndpoint,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'},credentials:'omit',redirect:'error',referrerPolicy:'no-referrer'});
    if(!response.ok)throw new Error('Delivery failed');
    status.textContent='Message sent. Thank you.';form.reset();event('contact_submit');
  }catch{status.textContent='Unable to send. Please try again later.';}finally{submit.disabled=false;}
});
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
  const fallback=()=>{if(img.dataset.fallback){img.src=img.dataset.fallback;img.alt='';delete img.dataset.fallback;}};
  img.addEventListener('error',fallback,{once:true});
  if(img.complete && !img.naturalWidth)fallback();
});
