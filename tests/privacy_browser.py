"""Mock-only browser checks. All external requests are intercepted; no delivery or tracking."""
import json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_support import chromium_options, start_trace, finish_trace, strip_local_scripts
ROOT=Path(__file__).resolve().parents[1]
source=strip_local_scripts((ROOT/'_site/index.html').read_text())
js=(ROOT/'js/site.js').read_text()
with sync_playwright() as p:
 browser=p.chromium.launch(**chromium_options())
 context=browser.new_context(); page=context.new_page()
 start_trace(page)
 try:
  # Nothing may leave the browser, even if a mock is missing.
  page.route('**/*',lambda route:route.abort());page.set_content(source);assert page.locator('#send-button').is_disabled();assert page.locator('#contact-form').get_attribute('method')=='dialog'
  def setup(config):
   saved=page.evaluate("window.mockConsent ?? null")
   # New document via a fresh page, with an explicitly simulated storage and transport.
   page.set_content(source)
   page.locator('#site-config').evaluate('(e,c)=>e.textContent=JSON.stringify(c)',config)
   page.evaluate("""saved=>{window.mockConsent=saved;window.mockRequests=[];Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:()=>window.mockConsent,setItem:(k,v)=>window.mockConsent=v}});window.fetch=async (url,opts)=>{window.mockRequests.push([url,opts.method]);return {ok:true,status:200,json:async()=>({next:'/thanks'})}};const append=document.head.append.bind(document.head);document.head.append=(node)=>{if(node.tagName==='SCRIPT'&&node.src.includes('googletagmanager')){node.type='application/json';}return append(node)};}""",saved)
   page.add_script_tag(content='(()=>{'+js+';window.testEvent=event;})();')
  config={'analyticsMeasurementId':'G-MOCK123','contactEndpoint':''};setup({**config,'analyticsMeasurementId':''});assert page.locator('script[src*=googletagmanager]').count()==0
  setup(config);assert page.evaluate("window['ga-disable-G-MOCK123']") is False
  page.evaluate("document.querySelector('#allow-analytics').click()")
  page.wait_for_function("document.querySelector('script[src*=googletagmanager]')!==null")
  assert page.evaluate("localStorage.getItem('bq-analytics')")=='allow'
  setup(config);assert page.evaluate("window['ga-disable-G-MOCK123']") is False
  page.evaluate("document.querySelector('#deny-analytics').click()")
  assert page.evaluate("window['ga-disable-G-MOCK123']") is True
  assert page.evaluate("localStorage.getItem('bq-analytics')")=='deny'
  assert page.evaluate("(()=>{let n=dataLayer.length;testEvent('contact_submit');return dataLayer.length===n})()")
  setup(config);assert page.locator('script[src*=googletagmanager]').count()==0
  def fill():
   page.evaluate("document.querySelector('#contact-dialog').showModal()")
   for key,value in [('name','Mock User'),('email','mock@example.invalid'),('message','Mock only')]:page.locator(f'[name={key}]').fill(value)
   page.locator('[name=subject]').select_option(label='Other');page.locator('#send-button').click()
  fill();assert 'No message' in page.locator('#form-status').inner_text();assert page.evaluate('mockRequests.length')==0
  setup({'analyticsMeasurementId':'','contactEndpoint':'https://formspree.io/f/mock123'});fill();page.wait_for_function("document.querySelector('#form-status').textContent.includes('Your message was sent')")
  assert page.evaluate('mockRequests')==[['https://formspree.io/f/mock123','POST']];assert page.url=='about:blank'
 except BaseException:
  finish_trace(page,"privacy-mock",True);raise
 else:
  finish_trace(page,"privacy-mock")
 browser.close();print('PASS: disabled native form, mock preview and POST, a kept choice, withdrawal and reload suppression')
