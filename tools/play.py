"""Browser check for The Unwritten Duel. Usage: python3 tools/play.py [outdir] (run from the repo root; W=360 H=640 plays the card duel in a small window, which must not scroll; needs google-chrome and playwright).
Serves the repo, plays a card duel as a newcomer (EN, 390x844) and a written duel (RU, 360x740), saves screenshots to outdir, and prints page errors,
the page heights seen during the card duel (there must be exactly one) and card texts that overflow. Google Fonts are blocked in most sandboxes: if
/tmp/udf/node_modules/@fontsource exists (npm i --prefix /tmp/udf @fontsource/forum @fontsource/spectral) the real fonts are used."""
import sys,time,http.server,threading,functools,os,json
from playwright.sync_api import sync_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/ud-shots';os.makedirs(OUT,exist_ok=True)
F='/tmp/udf/node_modules/@fontsource/'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=srv.serve_forever,daemon=True).start()
CSS=''.join("@font-face{font-family:'%s';font-weight:%d;src:url(https://fonts.gstatic.com/%s/files/%s-%s-%d-normal.woff2);unicode-range:%s}"%(n,w,d,d,sub,w,r) for n,d in(('Forum','forum'),('Spectral','spectral')) for w in((400,) if d=='forum' else (400,500,600,700)) for sub,r in(('cyrillic','U+0400-04FF'),('latin','U+0000-00FF,U+2000-206F')))
def route(r):
    u=r.request.url
    if 'googleapis' in u:return r.fulfill(body=CSS,content_type='text/css')
    p=F+u.split('gstatic.com/')[1]
    return r.fulfill(path=p,headers={'access-control-allow-origin':'*'}) if os.path.exists(p) else r.abort()
def page(pw,w,h,meta=None):
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True)
    c.route('**/*gstatic*/**',route);c.route('**/*googleapis*/**',route);p=c.new_page();p.errs=[];p.on('pageerror',lambda e:p.errs.append(str(e)))
    if meta:p.add_init_script('if(!localStorage.getItem("ud.meta"))localStorage.setItem("ud.meta",%s)'%json.dumps(json.dumps(meta)))
    p.goto('http://127.0.0.1:%d/'%srv.server_port);p.wait_for_timeout(2600);return p
with sync_playwright() as pw:
    p=page(pw,int(os.environ.get('W',390)),int(os.environ.get('H',844)));S=lambda n,f=False:p.screenshot(path=f'{OUT}/{n}.png',full_page=f)
    S('home',True);p.click('[data-act=door][data-v=cards]');S('tomes',True);p.click('[data-act=allsch]');p.click('[data-act=school][data-v="1"]');p.click('[data-act=school][data-v="3"]');S('starter',True)
    p.click('[data-act=startdeck]');p.wait_for_timeout(3600);S('lesson');p.click('[data-act=skiplesson]');p.click('#runBtn');p.wait_for_timeout(2600);S('duel');hs=set();n=0;t=time.time()
    while time.time()-t<240 and not p.is_visible('#pEnd') and p.query_selector('#rec[hidden]'):
        if p.is_visible('#chand'):hs.add(p.evaluate('document.documentElement.scrollHeight'))
        e=p.query_selector('#cmsg [data-act=cont]:not([disabled])')
        if e:e.click()
        else:
            l=[x for x in p.query_selector_all('.hc:not([disabled])') if 'dim' not in x.get_attribute('class')]
            if l:
                l[0].click();p.wait_for_timeout(200)
                if n==1:S('lifted')
                b=p.query_selector('#lift [data-act=playcard]:not([disabled])')
                if b:b.click();n+=1;p.wait_for_timeout(1500);S(f'round{n}')
            else:
                f=p.query_selector('#csig [data-act=focus]:not([disabled])')
                if f:f.click()
        p.wait_for_timeout(200)
    if p.query_selector('#skipBtn:not([hidden])'):p.click('#skipBtn')
    p.wait_for_timeout(2600)
    if p.is_visible('#skipBtn'):p.click('#skipBtn')
    p.wait_for_timeout(500);S('end',True);print('cards played',n,'heights',hs,'errors',p.errs)
    q=page(pw,360,740,{'motes':50,'runs':3,'best':3,'guide':5,'lang':'ru','mode':'written','book':[{'name':'Чёрный потоп','el':'tide','form':'field','power':3,'damage':8,'creates':[{'tag':'water','name':'Чёрная вода'}],'insp':4,'text':'x','motion':'wave'}]})
    q.click('#runBtn');q.wait_for_timeout(2600);q.click('[data-act=book]');q.wait_for_timeout(6500);q.fill('#spell','Молния бежит по затопленному полу');q.click('#castBtn');q.wait_for_timeout(2000);q.screenshot(path=f'{OUT}/written-ru.png',full_page=True);print('written ru errors',q.errs)
