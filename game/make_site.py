# the website copy: same game, its own name, its own fonts, its own icon
import re,shutil,glob,os,zipfile,sys
URL=sys.argv[1] if len(sys.argv)>1 else ''
s=open('/home/claude/deep-toll/index.html').read();O='/home/claude/site/'
def f(p):return [x for x in glob.glob('/home/claude/fonts_tmp/**/'+p,recursive=True)][0]
for a,b in(('grenze-gotisch-latin-600-normal.woff2','title.woff2'),('alegreya-sans-latin-500-normal.woff2','text-500.woff2'),('alegreya-sans-latin-700-normal.woff2','text-700.woff2'),('alegreya-sans-latin-800-normal.woff2','text-800.woff2')):shutil.copy(f(a),O+b)
s,n=re.subn(r'<title>[^<]*</title>','<title>Deep Toll</title>',s,count=1);assert n
s,n=re.subn(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Your crew went down to find a cure and never came back. Parry the beasts of the deep and follow them down.">\n<meta name="theme-color" content="#04222a"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Deep Toll">\n<link rel="icon" href="icon.png"><link rel="apple-touch-icon" href="icon.png"><link rel="manifest" href="app.webmanifest">\n<meta property="og:title" content="Deep Toll"><meta property="og:description" content="Your crew went down to find a cure and never came back."><meta property="og:type" content="website"><meta property="og:image" content="'+URL+'share.jpg"><meta name="twitter:card" content="summary_large_image">',s,count=1);assert n
s,n=re.subn(r'<link href="https://fonts.googleapis[^>]*>',"<style>@font-face{font-family:'Grenze Gotisch';font-weight:600;src:url(title.woff2) format('woff2');font-display:swap}"+''.join("@font-face{font-family:'Alegreya Sans';font-weight:%d;src:url(text-%d.woff2) format('woff2');font-display:swap}"%(w,w) for w in(500,700,800))+'</style>',s,count=1);assert n
s=s.replace('const hot=self.claude?.hot;','const hot=null;')
assert 'claude' not in s.lower() or print([s[m.start()-40:m.end()+40] for m in re.finditer('claude',s,re.I)])
import re as _r
m=_r.search(r'<canvas id="g"[^>]*></canvas>',s);assert m
s=s[:m.end()]+'<style>#side{display:none}@media (min-aspect-ratio:5/4){#side{display:block;position:fixed;inset:0;pointer-events:none;background:linear-gradient(90deg,#020b0f calc(50% - 72vh),#020b0f00 calc(50% - 52vh),#020b0f00 calc(50% + 50vh),#020b0f calc(50% + 65vh))}}</style><i id="side"></i>'+s[m.end():]
n=s.count('env(safe-area-inset-bottom,0px)');assert n>=4,n
s=s.replace('env(safe-area-inset-bottom,0px)','env(safe-area-inset-bottom,0px) + var(--bdg,0px)')
# the host's badge sits bottom right: lift everything above it, only where it overlaps
i=s.rindex('</script>')+9
s=s[:i]+"<script>{const f=()=>{const b=document.querySelector('iframe'),r=b&&b.getBoundingClientRect();document.documentElement.style.setProperty('--bdg',r&&r.height>8&&innerWidth<1040?Math.max(44,Math.min(90,innerHeight-r.top-6))+'px':'0px')};new MutationObserver(()=>{f();setTimeout(f,400);setTimeout(f,1500)}).observe(document.body,{childList:true});addEventListener('resize',f);f()}</script>"+s[i:]
open(O+'index.html','w').write(s)
open(O+'app.webmanifest','w').write('{"name":"Deep Toll","short_name":"Deep Toll","start_url":".","display":"fullscreen","orientation":"portrait","background_color":"#04222a","theme_color":"#04222a","icons":[{"src":"icon.png","sizes":"512x512","type":"image/png"}]}')
z=zipfile.ZipFile('/home/claude/Deep Toll website.zip','w',zipfile.ZIP_DEFLATED)
for x in sorted(os.listdir(O)):z.write(O+x,x)
z.close();print(sorted(os.listdir(O)),os.path.getsize('/home/claude/Deep Toll website.zip')//1024,'KB')
