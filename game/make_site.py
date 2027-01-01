# the website copy: same game, its own name, its own fonts, its own icon
import re,shutil,glob,os,zipfile,sys
URL=sys.argv[1] if len(sys.argv)>1 else ''
s=open('/home/claude/deep-toll/index.html').read();O='/home/claude/site/'
def f(p):return [x for x in glob.glob('/home/claude/fonts_tmp/**/'+p,recursive=True)][0]
for a,b in(('grenze-gotisch-latin-600-normal.woff2','title.woff2'),('alegreya-sans-latin-500-normal.woff2','text-500.woff2'),('alegreya-sans-latin-700-normal.woff2','text-700.woff2'),('alegreya-sans-latin-800-normal.woff2','text-800.woff2')):pass
s,n=re.subn(r'<title>[^<]*</title>','<title>Deep Toll</title>',s,count=1);assert n
s,n=re.subn(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Your crew went down to find a cure and never came back. Parry the beasts of the deep and follow them down.">\n<meta name="theme-color" content="#04222a"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Deep Toll">\n<link rel="icon" href="icon.png"><link rel="apple-touch-icon" href="icon.png"><link rel="manifest" href="app.webmanifest">\n<meta property="og:title" content="Deep Toll"><meta property="og:description" content="Your crew went down to find a cure and never came back."><meta property="og:type" content="website"><meta property="og:image" content="'+URL+'share.jpg"><meta name="twitter:card" content="summary_large_image">',s,count=1);assert n
s,n=re.subn(r'<link href="https://fonts.googleapis[^>]*>',"<style>@font-face{font-family:'Grenze Gotisch';font-weight:600;src:url(title.woff2) format('woff2');font-display:swap}"+''.join("@font-face{font-family:'Alegreya Sans';font-weight:%d;src:url(text-%d.woff2) format('woff2');font-display:swap}"%(w,w) for w in(500,700,800))+'</style>',s,count=1);assert n
s=s.replace('const hot=self.claude?.hot;','const hot=null;')
# playtest reports exist only here, and only after a yes
for x,y in (("const PTON=false","const PTON=true"),
 ("<p>Nothing. There are no accounts, ads, trackers or purchases, and it never asks for your name, email or location.</p>","<p><b>Nothing, unless you say yes to playtest reports.</b> There are no accounts, ads or purchases, and it never asks for your real name or email.</p>\n <p>If you say yes, it sends a short report after each fight: the boss, your weapon, whether you won, how long it took, which attacks hit you, your parry timing, your screen size and whether the game ran slowly. It also sends anything you type as feedback, your nickname if you give one, a random code so reports from the same browser stay together, and the date and time.</p>\n <p><b>Netlify, our web host, also attaches your internet address and your browser and device type to each report.</b> An internet address can show your rough area. The game does not use it to work out who or where you are.</p>\n <p>Reports are optional. The game plays the same if you say no. If you are under 13, please say no.</p>\n <p>Reports are kept in our Netlify account, where the people making the game can read them, with help from Claude, an AI. They are only used to make the game better, and are never sold. Turn them off at any time in Menu, Settings and extras. That stops new reports, but does not remove ones already sent.</p>"),
 ("puts this website online. Like most web hosts","puts this website online and stores the playtest reports. Like most web hosts"),
 ("Last changed December 26, 2026.","Last changed January 1, 2027.")):
    assert s.count(x)>=(0 if 'puts this' in x else 1),x;s=s.replace(x,y)
assert not re.search(r'self\.claude|claude\.ai|claude:',s,re.I)
import re as _r
# the website has different company names behind it, and its own privacy page that can be linked from a store
s,n=_r.subn(r"const HOSTS=\[.*?\]\];","const HOSTS=[['Netlify','puts this website online and stores the playtest reports. Like most web hosts, it keeps short-term visit logs that include internet addresses. The small badge in the corner is theirs.']];",s,count=1);assert n
P=s[s.index('const about=ask=>{show(`')+len('const about=ask=>{show(`'):];P=P[:P.index('<button class="go" id="back">')]
P=_r.sub(r"\$\{ask\?.*?'\}","<p>To erase it, open the game, then Menu, Settings and extras, Privacy and credits.</p>",P,flags=_r.S)
P=_r.sub(r"\$\{HOSTS.*?join\(''\)\}","<p><b>Netlify</b> puts this website online and stores the playtest reports. Like most web hosts, it keeps short-term visit logs that include internet addresses. The small badge in the corner of the game is theirs.</p>",P,flags=_r.S)
assert '${' not in P,P
P=P.replace('<h2>','<h1>Deep Toll</h1><h2>',1).replace('Clearing your browser data erases it, or you can do it here.','Clearing your browser data erases it too.')
open(O+'privacy.html','w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Deep Toll privacy and credits</title><link rel="icon" href="icon.png"><style>@font-face{font-family:G;src:url(title.woff2)}@font-face{font-family:T;font-weight:500;src:url(text-500.woff2)}@font-face{font-family:T;font-weight:700;src:url(text-700.woff2)}body{margin:0;background:#04222a;color:#eafff7;font:500 19px/1.5 T,sans-serif}main{max-width:620px;margin:auto;padding:32px 20px 96px}h1,h2{font-family:G,serif;font-weight:600;line-height:1.1}h1{font-size:52px;margin:0}h2{font-size:30px;margin:6px 0 24px;color:#a9cfc8}h3{margin:28px 0 4px;font-size:21px}p{margin:0 0 10px}a{color:#9cf0d6}.hint{color:#a9cfc8;margin-top:28px}</style></head><body><main>'+P+'<p><a href="./">Play Deep Toll</a></p></main></body></html>')
m=_r.search(r'<canvas id="g"[^>]*></canvas>',s);assert m
s=s[:m.end()]+'<style>#side{display:none}@media (min-aspect-ratio:5/4){#side{display:block;position:fixed;inset:0;pointer-events:none;background:linear-gradient(90deg,#020b0f calc(50% - 72vh),#020b0f00 calc(50% - 52vh),#020b0f00 calc(50% + 50vh),#020b0f calc(50% + 65vh))}}</style><i id="side"></i>'+s[m.end():]
n=s.count('env(safe-area-inset-bottom,0px)');assert n>=4,n
s=s.replace('env(safe-area-inset-bottom,0px)','env(safe-area-inset-bottom,0px) + var(--bdg,0px)')
# the host's badge sits bottom right: lift everything above it, only where it overlaps
i=s.rindex('</script>')+9
s=s[:i]+"<script>{const f=()=>{const b=document.querySelector('iframe'),r=b&&b.getBoundingClientRect();document.documentElement.style.setProperty('--bdg',r&&r.height>8&&innerWidth<1040?Math.max(44,Math.min(90,innerHeight-r.top-6))+'px':'0px')};new MutationObserver(()=>{f();setTimeout(f,400);setTimeout(f,1500)}).observe(document.body,{childList:true});addEventListener('resize',f);f()}</script>"+s[i:]
import base64,hashlib
shutil.rmtree(O+'m',ignore_errors=True);os.makedirs(O+'m');_m=re.search(r"const BGM=(\{.*?\});\n",s,re.S);_n={}
for k,v in re.findall(r"(\w+):['\"]([A-Za-z0-9+/=]+)",_m.group(1)):
    d=base64.b64decode(v);_n[k]='/m/%s-%s.mp3'%(k,hashlib.sha1(d).hexdigest()[:8]);open('/home/claude/site'+_n[k],'wb').write(d)
assert len(_n)>9,_n;print(len(_n),'songs')
s=s[:_m.start()]+'const BGM='+repr(_n)+';\n'+s[_m.end():]
open(O+'index.html','w').write(s)
F='kind name who version when boss mode weapon result seconds dots_left tries hits ended_by perfect blocks early late no_press red_hit slow_percent screen feel'.split()
open(O+'__forms.html','w').write('<!DOCTYPE html><html><body><form name="playtest" data-netlify="true" hidden><input type="hidden" name="form-name" value="playtest">'+''.join(f'<input type="text" name="{x}">' for x in F)+'<textarea name="note"></textarea></form></body></html>')
open(O+'version.txt','w').write(re.search(r"PTV='(v\d+)'",s).group(1)+'\n')
open(O+'app.webmanifest','w').write('{"name":"Deep Toll","short_name":"Deep Toll","start_url":".","display":"fullscreen","orientation":"portrait","background_color":"#04222a","theme_color":"#04222a","icons":[{"src":"icon.png","sizes":"512x512","type":"image/png"}]}')
z=zipfile.ZipFile('/home/claude/Deep Toll website.zip','w',zipfile.ZIP_DEFLATED)
for r,_,fs in os.walk(O):
    for x in fs:z.write(os.path.join(r,x),os.path.relpath(os.path.join(r,x),O))
z.close();print(sorted(os.listdir(O)),os.path.getsize('/home/claude/Deep Toll website.zip')//1024,'KB')
