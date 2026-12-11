"""Static checks and Chromium integration test. Run from repository root: python tests/test_site.py"""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
import threading,csv,json,os,hashlib,mimetypes,re
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.refs=[];self.ids=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag in ('a','script','link','img'):
   v=a.get('href') or a.get('src');
   if v:self.refs.append(v)
results=[]
def check(name,cond):
 if not cond:raise AssertionError(name)
 results.append(name)
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
pages=sorted(x for x in R.rglob('index.html') if 'archive' not in x.parts)
for p in pages:
 parser=Parser();parser.feed(p.read_text());check('Unique IDs: '+str(p.relative_to(R)),len(parser.ids)==len(set(parser.ids)))
 for v in parser.refs:
  u=urlsplit(v)
  if u.scheme or u.netloc:continue
  if not u.path:
   if u.fragment:check('Anchor '+str(p.relative_to(R))+'#'+u.fragment,u.fragment in parser.ids)
   continue
  target=(p.parent/unquote(u.path)).resolve();check('Link '+str(p.relative_to(R))+' -> '+v,target.exists() and (not target.is_dir() or (target/'index.html').exists()))
rows=list(csv.DictReader((R/'data/counties.csv').open()));check('58 unique county FIPS',len(rows)==len({r['fips'] for r in rows})==58);check('California population reconciliation',sum(int(r['population']) for r in rows)==39538223);check('Positive land areas',all(int(r['land_m2'])>0 for r in rows));js=json.loads((R/'data/counties.js').read_text().split(' = ',1)[1].strip().rstrip(';'));check('CSV and JS data parity',all(a['fips']==b['fips'] and int(a['population'])==b['population'] and int(a['land_m2'])==b['land_m2'] and float(a['lat'])==b['lat'] and float(a['lon'])==b['lon'] for a,b in zip(rows,js)) and len(js)==len(rows))
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(R)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'; errors=[]
with sync_playwright() as pw:
 exe=os.environ.get('CHROMIUM_PATH'); browser=pw.chromium.launch(headless=True,executable_path=exe or None,args=['--no-sandbox']);page=browser.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);page.on('pageerror',lambda err:errors.append(str(err)));page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
 offline=bool(os.environ.get('PORTFOLIO_OFFLINE_TEST'))
 def go(rel=''):
  if not offline:
   response=page.goto(url+rel);return response.status
  f=R/rel
  if f.is_dir():f=f/'index.html'
  html=f.read_text()
  # Isolated content fixture: replace local resources with their exact bytes;
  # CSP and actual HTTP navigation are exercised only in normal server mode.
  html=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>', '', html)
  html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (f.parent/m[1]).read_text()+'</style>',html)
  html=re.sub(r'<script src="([^"]+)" defer></script>',lambda m:'<script>'+ (f.parent/m[1]).read_text()+'</script>',html)
  html=re.sub(r'<link rel="icon"[^>]*>','',html)
  page.set_content(html);page.evaluate("window.scrollTo({top:0,behavior:'instant'})");return 200
 for p in pages:
  rel=p.relative_to(R).as_posix();status=go(rel);check(('Isolated render ' if offline else 'HTTP page ')+rel,status==200);check('Visible main heading '+rel,page.locator('main h1').is_visible());check('Desktop horizontal overflow '+rel,page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'))
 for width in (360,390,768,1024,1440,1920):
  page.set_viewport_size({'width':width,'height':1000})
  for rel in ('','about/','projects/','publications/','lab/','atlas/'):
   go(rel);check(f'Responsive {width}px {rel or "home"}',page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'))
 page.set_viewport_size({'width':390,'height':844});go();page.locator('#menu').click();check('Mobile menu opens',page.locator('#menu').get_attribute('aria-expanded')=='true');page.keyboard.press('Escape');check('Mobile escape closes menu',page.locator('#menu').get_attribute('aria-expanded')=='false');page.locator('#menu').click();link=page.locator('#nav a').get_by_text('Lab',exact=True);check('Mobile nav destination',link.get_attribute('href')=='lab/');
 if not offline:link.click();check('Mobile nav route',page.url.endswith('/lab/'))
 page.set_viewport_size({'width':1440,'height':1000});go();
 if page.locator('html').get_attribute('data-theme')=='dark':page.locator('#theme').click()
 check('Light theme applied',page.locator('html').get_attribute('data-theme')=='light');page.locator('#theme').click();check('Dark theme applied',page.locator('html').get_attribute('data-theme')=='dark');go('projects/');
 if not offline:check('Theme persists across navigation',page.locator('html').get_attribute('data-theme')=='dark');page.locator('#theme').click();
 page.locator('[data-filter=mobility]').click();check('Project filter',page.locator('#project-grid article:visible').count()==3);page.locator('[data-filter=all]').click();check('Project reset',page.locator('#project-grid article:visible').count()==8);go('publications/');page.locator('[data-filter=brief]').click();check('Publication filter',page.locator('#pubs article:visible').count()==2)
 go('lab/');check('Mobility defaults',page.locator('#vmt-out').inner_text()=='99.0' and page.locator('#em-out').inner_text()=='84.2');check('Emissions defaults',page.locator('#annual-diff').inner_text()=='210.00');check('First hit defaults',page.locator('#risk-out').inner_text()=='40.1%')
 def set_range(id,value):page.locator('#'+id).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}',str(value))
 set_range('growth',40);set_range('travel',0);set_range('intensity',0);check('Mobility max bound',page.locator('#vmt-out').inner_text()=='140.0' and page.locator('#em-out').inner_text()=='140.0');page.locator('#mob-reset').click();check('Mobility reset',page.locator('#vmt-out').inner_text()=='99.0');page.locator('#base-ef').fill('0');check('Zero baseline percentage undefined',page.locator('#annual-pct').inner_text()=='N/A');check('Negative emission reduction visible',page.locator('#annual-diff').inner_text()=='-150.00');page.locator('#days').fill('367');check('Invalid days blocks CSV',page.locator('#ef-download').is_disabled());page.locator('#days').fill('');check('Blank input blocks CSV',page.locator('#ef-download').is_disabled());page.locator('#ef-reset').click();check('Emissions reset',page.locator('#annual-diff').inner_text()=='210.00');set_range('hazard',100);set_range('mitigation',0);check('Risk certainty',page.locator('#risk-out').inner_text()=='100.0%');set_range('mitigation',100);check('Risk full mitigation',page.locator('#risk-out').inner_text()=='0.0%');page.locator('#risk-reset').click();check('Risk reset',page.locator('#risk-out').inner_text()=='40.1%')
 for id,filename in [('mob-download','mobility-scenario.csv'),('ef-download','annual-emissions.csv'),('risk-download','first-hit-risk.csv')]:
  with page.expect_download() as info:page.locator('#'+id).click()
  d=info.value;check('CSV download '+id,d.suggested_filename==filename and len(Path(d.path()).read_text().splitlines())==2)
 go('atlas/');check('Atlas 58 map points and rows',page.locator('#county-map circle').count()==page.locator('#county-table tr').count()==58);check('Population ranking LA first',page.locator('#county-table tr').first.inner_text().startswith('Los Angeles'));page.locator('#metric').select_option('density');check('Density ranking SF first',page.locator('#county-table tr').first.inner_text().startswith('San Francisco'));page.locator('#county-search').fill('Sacramento');check('County search one match',page.locator('#county-table tr').count()==1);page.locator('#county-table button').click();check('County selected details',page.locator('#map-detail').inner_text().startswith('Sacramento County'));page.locator('#county-search').fill('nonexistent');check('Empty search safe',page.locator('#county-table tr').count()==0 and 'No matching' in page.locator('#map-detail').inner_text());page.locator('#atlas-reset').click();check('Atlas reset',page.locator('#county-table tr').count()==58);page.locator('#county-map circle[data-fips="06037"]').focus();page.keyboard.press('Enter');check('Keyboard point selection',page.locator('#map-detail').inner_text().startswith('Los Angeles County'))
 if not offline:
  with page.expect_download() as info:page.get_by_role('link',name='Download source CSV').click()
  check('County CSV download',len(Path(info.value.path()).read_text().splitlines())==59)
 else:check('County CSV link',page.get_by_role('link',name='Download source CSV').get_attribute('href')=='../data/counties.csv')
 # Homepage neural visualization: actual canvas pixels, controls, links and geometry.
 page.set_viewport_size({'width':1440,'height':1000});go();stage=page.locator('#nexus-stage');stage.scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#nexus-stage').dataset.running === 'true'");check('Canvas ready',stage.evaluate("e=>e.classList.contains('ready')"));check('Six accessible nodes',page.locator('button[data-node]').count()==6)
 snap=lambda:page.locator('#neural-canvas').evaluate('e=>e.toDataURL()')
 first=snap();page.wait_for_timeout(300);check('Animated pixels change',snap()!=first)
 page.locator('#signal-toggle').click();page.wait_for_timeout(100);first=snap();page.wait_for_timeout(250);check('Pause freezes canvas pixels',snap()==first and stage.get_attribute('data-running')=='false');check('Pause state exposed',page.locator('#signal-toggle').get_attribute('aria-pressed')=='true')
 for node,href in [('people','research/autonomous-mobility/'),('data','atlas/'),('mobility','projects/calcast/'),('ai','research/strategic-ai/'),('policy','projects/cascade/'),('systems','projects/ctip/')]:
  button=page.locator(f'button[data-node={node}]');button.focus();page.keyboard.press('Enter');check('Keyboard selects '+node,button.get_attribute('aria-pressed')=='true' and page.locator('button[data-node][aria-pressed=true]').count()==1);check('Node route '+node,page.locator('#node-link').get_attribute('href')==href);check('Node context '+node,page.locator('#node-label').inner_text()==node.upper())
 page.locator('#signal-toggle').click();page.wait_for_function("document.querySelector('#nexus-stage').dataset.running === 'true'");first=snap();page.wait_for_timeout(300);check('Resume restarts canvas',snap()!=first)
 for width in (360,390,768,1024,1440,1920):
  page.set_viewport_size({'width':width,'height':1000});go();page.wait_for_timeout(80);check(f'Neural nodes contained {width}px',stage.evaluate("e=>{const r=e.getBoundingClientRect();return [...e.querySelectorAll('button')].every(b=>{const q=b.getBoundingClientRect();return q.left>=r.left-1&&q.right<=r.right+1&&q.top>=r.top-1&&q.bottom<=r.bottom+1&&q.width>=44&&q.height>=44})}"));check(f'Neural nodes nonoverlapping {width}px',stage.evaluate("e=>{const b=[...e.querySelectorAll('button')].map(x=>x.getBoundingClientRect());return b.every((a,i)=>b.every((c,j)=>i===j||Math.hypot(a.x+a.width/2-c.x-c.width/2,a.y+a.height/2-c.y-c.height/2)>=(a.width+c.width)/2-1))}"))
 page.set_viewport_size({'width':390,'height':844});go();page.locator('button[data-node=policy]').click();check('Mobile node selection',page.locator('#node-label').inner_text()=='POLICY');page.emulate_media(reduced_motion='reduce');go();check('Reduced motion starts paused',stage.get_attribute('data-running')=='false' and page.locator('#signal-toggle').get_attribute('aria-pressed')=='true');page.locator('#signal-toggle').click();stage.scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#nexus-stage').dataset.running === 'true'");check('Reduced motion explicit opt-in',page.locator('#signal-toggle').get_attribute('aria-pressed')=='false');page.emulate_media(reduced_motion='no-preference');page.set_viewport_size({'width':1440,'height':1000});go();page.locator('footer').scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#nexus-stage').dataset.running === 'false'");check('Offscreen animation idles',page.locator('#signal-status').inner_text()=='Signals idle');stage.scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#nexus-stage').dataset.running === 'true'");check('Visible animation resumes',True)
 go('archive/v1.0/index.html');check('Archived v1 page loads',page.locator('body').is_visible());check('No browser runtime or console errors',not errors)
 if os.environ.get('PORTFOLIO_PREVIEWS'):
  out=Path(os.environ['PORTFOLIO_PREVIEWS']);out.mkdir(parents=True,exist_ok=True)
  for rel,name,w,h in [('', 'home',1440,1000),('', 'mobile',390,844),('projects/','projects',1440,1000),('lab/','lab',1440,1000),('atlas/','atlas',1440,1000),('publications/','publications',1440,1000)]:
   page.set_viewport_size({'width':w,'height':h});go(rel);page.wait_for_timeout(900 if not rel else 100);page.screenshot(path=str(out/f'{name}.png'),full_page=False)
 browser.close()
server.shutdown();print(f'PASS: {len(results)} checks; {len(pages)} v2 pages.');(R/'tests/results.json').write_text(json.dumps({'status':'pass','checks':len(results),'pages':len(pages),'mode':'isolated HTML rendering' if offline else 'HTTP server','details':results},indent=2)+'\n')
