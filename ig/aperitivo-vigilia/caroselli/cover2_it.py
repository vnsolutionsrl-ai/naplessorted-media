import random, math
F = 'file:///home/claude/mappa/f2/'
P = 'file:///home/claude/foto/'
rnd = random.Random(7)

# torn edge for the photo (bottom) as polygon in %
pts = ['0% 0%', '100% 0%']
x = 100.0
edge = []
while x > 0:
    y = 93 + rnd.uniform(-1.6, 1.6)
    edge.append(f'{x:.1f}% {y:.2f}%')
    x -= rnd.uniform(1.2, 3.2)
edge.append('0% 93.5%')
TORN = 'polygon(' + ', '.join(pts + edge) + ')'

# string of warm lights across the top of the photo
def lights():
    W = 1080
    path = f'M-20 40 Q270 170 540 120 Q810 70 1100 190'
    bulbs = ''
    def qp(p0, p1, p2, t):
        return ((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1])
    segs = [((-20, 40), (270, 170), (540, 120)), ((540, 120), (810, 70), (1100, 190))]
    for s in segs:
        for i in range(1, 10):
            bx, by = qp(*s, i / 10)
            bulbs += (f'<g transform="translate({bx:.0f} {by:.0f})"><rect x="-5" y="0" width="10" height="9" rx="2" fill="#3a2a1c"/>'
                      f'<ellipse cx="0" cy="22" rx="10" ry="14" fill="#FFD27A"/><ellipse cx="0" cy="22" rx="22" ry="26" fill="#FFC35A" opacity=".35" filter="url(#gl)"/></g>')
    return (f'<svg style="position:absolute;left:0;top:0;z-index:3" width="1080" height="260" viewBox="0 0 1080 260">'
            f'<defs><filter id="gl"><feGaussianBlur stdDeviation="6"/></filter></defs>'
            f'<path d="{path}" stroke="#2b1f14" stroke-width="3" fill="none"/>{bulbs}</svg>')


def tape(x, y, w, r, c='rgba(236,222,190,.82)'):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:46px;background:{c};transform:rotate({r}deg);box-shadow:0 2px 4px rgba(0,0,0,.12);z-index:6;clip-path:polygon(2% 0,98% 4%,100% 100%,0 96%)"></div>'


PAPER = ('<svg style="position:absolute;inset:0;z-index:0" width="1080" height="1350"><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/>'
         '<feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .22  0 0 0 .16 0"/></filter><rect width="1080" height="1350" fill="#F1E6CF"/><rect width="1080" height="1350" filter="url(#pp)"/></svg>')

# maiolica tile strip (Santa Chiara colours) along the bottom
def tile(x, y, s):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;z-index:1" width="{s}" height="{s}" viewBox="0 0 100 100">'
            f'<rect width="100" height="100" fill="#FBF6EA"/><circle cx="50" cy="50" r="30" fill="none" stroke="#1F6E8C" stroke-width="5"/>'
            f'<path d="M50 22 C60 40 60 60 50 78 C40 60 40 40 50 22Z" fill="#E0A321"/><path d="M22 50 C40 40 60 40 78 50 C60 60 40 60 22 50Z" fill="#3E8E5A"/>'
            f'<circle cx="50" cy="50" r="7" fill="#1F6E8C"/>'
            f'<path d="M0 0 L16 0 L0 16Z M100 0 L84 0 L100 16Z M0 100 L16 100 L0 84Z M100 100 L84 100 L100 84Z" fill="#E0A321"/>'
            f'<rect width="100" height="100" fill="none" stroke="#e7dcc3" stroke-width="2"/></svg>')

tiles = ''.join(tile(i * 90, 1350 - 90, 90) for i in range(12))


import json, re
m = json.load(open('/home/claude/mappa/maps.json'))
mp = m['map1'].replace('font-weight="700" fill="#0D3B63" letter-spacing', 'font-weight="700" fill="#24180F" letter-spacing')
mp = mp.replace(' filter="url(#sh)"', '')
CM = {'#0D3B63': '#B3261E', '#F6C453': '#FFF6E6', '#D6E6F0': '#CDE2E4', '#B9D2E3': '#AFCBCF', '#7FA3BD': '#4E7F86',
      '#FFFDF8': '#FBF4E3', '#EFE6D6': '#E9DCC1', '#C9B99A': '#8A6A45', '#D8CBB2': '#CDBB98', '#E0D3BA': '#8A6A45',
      '#9A8A6E': '#8A6A45', '#6B7C8C': '#6B5A45'}
mp = re.sub(r'#[0-9A-Fa-f]{6}\b', lambda mo: CM.get(mo.group(0).upper(), mo.group(0)), mp)
mp = mp.replace('<svg ', '<svg style="display:block;width:100%;height:auto" ', 1)
mp = open('/home/claude/mappa/map_maiolica.svg').read().replace('<svg ', '<svg style="display:block;width:100%;height:auto" ', 1)  # MAIOLICA
TILEURI=open('/home/claude/mappa/tile_uri.txt').read()
S2 = f"""<section class="pg">{PAPER}
<div class="rub" style="top:64px">WHERE NEAPOLITANS GO OUT</div>
<div class="tit" style="top:140px"><h1 style="font-size:104px">Ten zones, <i>one toast</i></h1>
<p style="font:500 32px/1.35 Bric;margin-top:18px;max-width:900px">Where Campania raises a glass in the street on 24&nbsp;December, before the Vigilia dinner.</p></div>
<div class="sheet" style="background:url(&quot;{TILEURI}&quot;) 0 0/40px 40px;padding:40px"><div class="mapin" style="height:640px;box-shadow:inset 0 0 0 3px #1F4E8C">{mp}</div></div>

<div class="note" style="left:66px;top:1160px">Swipe for where to drink well &#10141;</div>

<div class="pager2">2 / 7</div>
{tiles}</section>"""

html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Regular.ttf")}}
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Italic.ttf");font-style:italic}}
@font-face{{font-family:Bric;src:url("{F}BricolageGrotesque[opsz,wdth,wght].ttf");font-weight:200 800}}
@font-face{{font-family:Cav;src:url("{F}Caveat[wght].ttf");font-weight:400 700}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#777}}
.pg{{width:1080px;height:1350px;position:relative;overflow:hidden}}
.photo{{position:absolute;left:0;top:0;width:1080px;height:800px;z-index:2;clip-path:{TORN};
background:url("{P}vesuvio.jpg") 50% 62%/auto 118% no-repeat;filter:saturate(1.08) contrast(1.04)}}
.shade{{position:absolute;left:0;top:0;width:1080px;height:800px;z-index:2;clip-path:{TORN};background:linear-gradient(rgba(20,10,5,.25),transparent 30%)}}
.rub{{position:absolute;left:66px;top:200px;z-index:4;background:#B3261E;color:#fff;font:700 22px Bric;letter-spacing:.06em;padding:12px 22px;border-radius:40px;transform:rotate(-2deg);box-shadow:0 4px 10px rgba(0,0,0,.2)}}
.tit{{position:absolute;left:66px;top:792px;z-index:4;color:#24180F}}
.tit h1{{font:400 116px/.9 Inst;letter-spacing:-.01em}}
.tit h1 i{{color:#B3261E}}
.tit p{{margin-top:26px;font:600 42px/1.2 Bric;color:#3C2C1E;font-stretch:90%}}
.pol{{position:absolute;left:712px;top:430px;width:330px;background:#fff;padding:18px 18px 70px;box-shadow:0 14px 30px rgba(40,25,10,.35);transform:rotate(5deg);z-index:5}}
.pol .im{{width:294px;height:294px;background:url("{P}brindisi.jpg") 38% 45%/auto 150% no-repeat}}
.pol .cap{{position:absolute;left:0;right:0;bottom:12px;text-align:center;font:700 42px Cav;color:#2b1f14}}
.stamp{{position:absolute;left:850px;top:1000px;width:150px;height:150px;border-radius:50%;border:4px dashed #B3261E;color:#B3261E;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-12deg);z-index:4;background:rgba(241,230,207,.6)}}
.hand{{position:absolute;left:66px;top:1150px;z-index:4;font:700 46px Cav;color:#B3261E;transform:rotate(-1.5deg)}} .hand span{{font-family:Bric;font-weight:700}}
.sheet{{position:absolute;left:62px;top:400px;width:956px;background:#fffdf7;padding:14px;box-shadow:0 14px 30px rgba(40,25,10,.28);transform:rotate(-1.2deg);z-index:5}}
.mapin{{height:700px;overflow:hidden;position:relative}} .mapin svg text{{font-family:Bric!important}} .mapin svg{{margin-top:-40px}}
.note{{position:absolute;left:330px;top:1150px;z-index:7;font:700 46px Cav;color:#B3261E;transform:rotate(-2deg)}}
.pager2{{position:absolute;right:66px;top:76px;font:400 34px Inst;color:#5a4632;z-index:4}}
.stamp b{{font:400 66px/1 Inst}} .stamp span{{font:800 15px Bric;letter-spacing:.2em}}
</style></head><body><section class="pg">{PAPER}
<div class="photo"></div><div class="shade"></div>{lights()}
<div class="rub">DOVE ESCONO I NAPOLETANI</div>
<div class="pol"><div class="im"></div><div class="cap">Cin cin!</div></div>
{tape(800, 404, 150, 3)}
<div class="tit"><h1>Aperitivo<br><i>della Vigilia</i></h1><p>a Napoli e non solo</p></div>
<div class="stamp"><b>24</b><span>DIC</span></div>
<div class="hand">12 zone dove brindare, scorri <span>&#10141;</span></div>{tiles}
</section>{S2}</body></html>'''
open('/home/claude/mappa/cover2_it.html', 'w').write(html)
print('ok')
