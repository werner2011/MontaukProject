"""Optional UI smoke test: pip install playwright; provide CHROMIUM or install chromium."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright

p=Path(sys.argv[1] if len(sys.argv)>1 else 'results/index.html').resolve()
with sync_playwright() as pw:
    options={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader']}
    if os.environ.get('CHROMIUM'): options['executable_path']=os.environ['CHROMIUM']
    browser=pw.chromium.launch(**options); page=browser.new_page(viewport={'width':1360,'height':1000});errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content(p.read_text(encoding='utf-8'),wait_until='load',timeout=90000)
    page.wait_for_function("window.__arcanaReady === true && document.querySelectorAll('.js-plotly-plot').length === 16 && Array.from(document.querySelectorAll('.js-plotly-plot')).every(x=>x._fullLayout)",timeout=60000)
    assert page.locator('.js-plotly-plot').count()==16
    # Exercise same Plotly API used by dropdown and graph-time slider.
    page.evaluate("async () => {const a=document.getElementById('fig7');await Plotly.update(a,{visible:[true,false,false]});}") if page.evaluate("document.getElementById('fig7').data.length===3") else None
    page.evaluate("async () => {const a=document.getElementById('fig4');const step=a.layout.sliders[0].steps[20];await Plotly.restyle(a,...step.args);}")
    assert not errors,errors
    if os.environ.get('SCREENSHOT'):page.screenshot(path=os.environ['SCREENSHOT'])
    print('16 rendered charts; Plotly update and restyle exercised; no page errors')
    browser.close()
