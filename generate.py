#!/usr/bin/env python3
"""Render cover.png (1280x640), the Resolui link-preview card. Fails without touching the old file."""
import base64,io,json,os,re,pathlib,sys,time,urllib.request
from PIL import Image
from playwright.sync_api import sync_playwright
HERE=pathlib.Path(__file__).resolve().parent
A=HERE/'assets'
REPO='Aymendjmax/Resol-ui-motion-sound-skill'

def uri(p,m): return f'data:{m};base64,'+base64.b64encode(p.read_bytes()).decode()
def svg(p):
    s=re.sub(r'<!--.*?-->','',p.read_text(),flags=re.S)
    h,t=s.strip().split('>',1); return re.sub(r'\s(width|height|class|style)="[^"]*"','',h)+'>'+t
L=lambda n:svg(A/f'icons/{n}.svg')
B=lambda n:uri(A/f'brands/{n}.svg','image/svg+xml')
def render(out,stars,name='Aymendjmax'):
    """stars=None hides the number (GitHub API unreachable)."""
    count='' if stars is None else f'{stars/1000:.1f}k' if stars>=1000 else str(stars)
    def tile(src,x,y,s,blur=0,rot=0,op=1,inv=False):
        return f'<div class="g tile" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;filter:blur({blur}px);transform:rotate({rot}deg);opacity:{op}"><img src="{src}" style="{"filter:invert(1)" if inv else ""}"></div>'
    bars=''.join(f'<i style="height:{h}px;{"background:#F2A33A" if 13<=k<=19 else ""}"></i>' for k,h in enumerate([8,14,10,22,16,30,20,12,26,18,9,15,24,44,62,50,36,28,18,12,20,14,9,16,11,7]))
    F=''.join(f"@font-face{{font-family:Sora;font-weight:{w};src:url({uri(A/f'fonts/sora-latin-{w}-normal.woff2','font/woff2')})}}" for w in (400,600,700))
    H=f'''<!doctype html><meta charset=utf-8><style>{F}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1280px;height:640px;overflow:hidden;background:#100D1F;color:#F2EFF5;font-family:Sora,Inter,sans-serif;position:relative}}
div{{position:absolute}}.orb{{border-radius:50%;filter:blur(90px)}}
.g{{background:linear-gradient(145deg,#ffffff1c,#ffffff08);border:1px solid #ffffff26;border-radius:24px;box-shadow:inset 0 1px 0 #ffffff30,0 24px 50px #0006;backdrop-filter:blur(22px)}}
.tile{{display:flex;align-items:center;justify-content:center;border-radius:28%}}.tile img{{width:56%;height:56%}}
.m{{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace}}svg{{display:block}}
</style><body>
<div class=orb style="left:690px;top:40px;width:520px;height:520px;background:#5A3FD6;opacity:.42"></div>
<div class=orb style="left:930px;top:330px;width:360px;height:360px;background:#F2A33A;opacity:.28"></div>
<div class=orb style="left:-200px;top:-220px;width:460px;height:460px;background:#3A2C86;opacity:.45"></div>
<div style="inset:0;background-image:radial-gradient(#ffffff14 1px,transparent 1.5px);background-size:28px 28px;-webkit-mask-image:linear-gradient(90deg,transparent 35%,#000)"></div>

<img src="{uri(A/'resolui-logo-dark.svg','image/svg+xml')}" style="position:absolute;left:64px;top:52px;height:64px">
<div style="left:64px;top:188px;font-size:54px;line-height:1.12;font-weight:700;letter-spacing:-1.5px;width:600px">Give silent video<br>a <span style="color:#F2A33A">voice</span></div>
<div style="left:66px;top:352px;width:500px;font-size:21px;line-height:1.6;color:#B9B3D3">An AI skill that designs soft, frame-synced sound. Every sound is synthesized, no samples.</div>
<div class=g style="left:64px;top:496px;height:92px;width:330px;border-radius:99px">
 <img src="{uri(A/'author-avatar.png','image/png')}" style="position:absolute;left:11px;top:11px;width:68px;height:68px;border-radius:50%;object-fit:cover">
 <div style="left:96px;top:19px;font-size:13px;color:#A9A6B2;white-space:nowrap">Developed by</div>
 <div style="left:96px;top:41px;font-size:23px;font-weight:600;white-space:nowrap">{name}</div>
</div>

{tile(B('antigravity-color'),640,44,66,4,-12,.7)}
{tile(B('cursor'),1196,150,120,5,14,.7,True)}

<div class=g style="left:1000px;top:44px;height:68px;width:216px;border-radius:99px;display:flex;align-items:center;justify-content:center;gap:14px">
 <img src="{B('github')}" style="width:30px;height:30px;filter:invert(1)">
 <span style="width:1px;height:28px;background:#ffffff30"></span>
 <span style="width:30px;height:30px;color:#FFBE0B" class=st>{L('star')}</span>
 <b style="font-size:27px">{count}</b>
</div>

<div class="g m" style="left:712px;top:160px;width:410px;height:272px;transform:perspective(1100px) rotateY(-11deg) rotateX(4deg);font-size:15px;background:linear-gradient(145deg,#2a2450e6,#17132be6)">
 <div style="left:24px;top:20px;display:flex;gap:8px"><i style="width:11px;height:11px;border-radius:9px;background:#ff6b6b"></i><i style="width:11px;height:11px;border-radius:9px;background:#F2A33A"></i><i style="width:11px;height:11px;border-radius:9px;background:#63d297"></i></div>
 <div style="left:110px;top:15px;color:#A9A6B2;font-size:13px">resolui/</div>
 <div style="left:24px;top:56px;line-height:2;white-space:pre"><span style="color:#F2A33A">◆</span> SKILL.md
  <span style="color:#A9A6B2">palettes/</span>
  <span style="color:#A9A6B2">references/</span>
  <span style="color:#A9A6B2">scripts/</span></div>
 <div style="left:24px;top:192px;width:360px;height:64px;display:flex;align-items:center;gap:8px" class=w>{bars}</div>
</div>
<style>.w i{{width:6px;border-radius:6px;background:#8d7cf0}}.st svg{{width:100%;height:100%;fill:#FFBE0B}}</style>

<div class="g m" style="left:668px;top:470px;height:62px;padding:0 24px;display:flex;align-items:center;gap:12px;font-size:15px;white-space:nowrap;background:#0b0917d9">
 <span style="color:#F2A33A">$</span>npx skills add Aymendjmax/Resol-ui-motion-sound-skill</div>

{tile(B('claudecode-color'),622,190,100,0,-8)}
{tile(B('codex-color'),1110,268,104,0,9)}
{tile(B('cursor'),862,88,80,0,7,1,True)}
{tile(B('antigravity-color'),1044,532,86,0,-6)}
{tile(B('claude-color'),566,566,84,6,18,.55)}
{tile(B('gemini-color'),1204,500,92,7,-15,.6)}
</body>'''
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH')); g=b.new_page(viewport={'width':1280,'height':640})
        g.set_content(H); g.evaluate('document.fonts.ready')
        if not g.evaluate('[...document.images].every(i=>i.complete&&i.naturalWidth>0)'): raise RuntimeError('an image failed to load')
        png=g.screenshot(); b.close()
    validate(png)
    tmp=pathlib.Path(str(out)+'.tmp'); tmp.write_bytes(png); os.replace(tmp,out)

def validate(png):
    im=Image.open(io.BytesIO(png)); im.load()
    if im.format!='PNG' or im.size!=(1280,640): raise ValueError(f'bad image: {im.format} {im.size}')
    if len(png)<50_000 or len(im.convert('RGB').getcolors(1280*640) or range(10**6))<1000: raise ValueError('image looks blank')

def stars():
    """Read a fresh star count instead of a possibly cached REST response."""
    h={
        'User-Agent':'resolui-social-cover',
        'Accept':'application/vnd.github+json',
        'Cache-Control':'no-cache',
        'Pragma':'no-cache',
        'X-GitHub-Api-Version':'2022-11-28',
    }
    if os.environ.get('GITHUB_TOKEN'): h['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
    url='https://api.github.com/repos/'+REPO
    last=None
    for attempt in range(3):
        # The unique query string bypasses intermediary caches that can serve an old count.
        req=urllib.request.Request(f'{url}?cover_refresh={time.time_ns()}',headers=h)
        try:
            with urllib.request.urlopen(req,timeout=30) as response:
                n=json.load(response)['stargazers_count']
            if isinstance(n,int) and n>=0: return n
            last=ValueError('bad star count')
        except Exception as exc:
            last=exc
        time.sleep(2 ** attempt)
    raise RuntimeError(f'could not read a fresh star count: {last}')

if __name__=='__main__':
    n=int(os.environ['STARS']) if os.environ.get('STARS') else stars()
    render(HERE/'cover.png',n); print('stars:',n)
    tmp=pathlib.Path(str(HERE/'.stars')+'.tmp'); tmp.write_text(f'{n}\n'); os.replace(tmp,HERE/'.stars')
