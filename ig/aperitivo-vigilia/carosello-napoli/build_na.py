import random
F = 'file:///home/claude/vig/f/'
V = 'file:///home/claude/naplessorted-media/ig/aperitivo-vigilia/foto/'
P = 'file:///home/claude/vig/p/'
RED = '#B3261E'; INK = '#24180F'; MUT = '#6B5A45'

Z = [
 ('1', 'Chiaia', 'Piazza dei Martiri · Via Carlo Poerio · lungomare',
  [(V+'01-chiaia_barrilnapoli.jpg', '40% 50%', 'Barril'), (V+'01-chiaia_flanagans_napoli.jpg', '45% 50%', "Flanagan’s")],
  'chaletciro_official lantiquario_napoli pacunapoli mostobirrerie miranapoli1958 grandtour.cocktail_boutique grandhotelvesuvio flanagans_napoli puteca_winebar barrilnapoli'),
 ('2', 'Vomero', 'Piazza Vanvitelli · Via Scarlatti · Via Luca Giordano',
  [(V+'02-vomero_riversobistrot.jpg', '50% 45%', 'Riverso Bistrot'), (V+'02-vomero_elevencocktailbar.jpg', '50% 50%', 'Eleven')],
  'archivio_storico_napoli riotconceptstore swig.bar vineriabandita fonoteca_napoli tassoalcolico_official elevencocktailbar_napoli riversobistrot made.cocktailbar flamingotropicaltiki'),
 ('3', 'Centro storico', 'Piazza Bellini · Port’Alba · Via Mezzocannone',
  [(V+'03-centro-storico_botanicalnapoli.jpg', '50% 4%', 'Botanical'), (V+'03-centro-storico_winecafedamario.jpg', '50% 30%', 'Wine Café da Mario')],
  'kestenapoli primomaggio_bellini ba_bar_house peppespritznapoli alkymya_bellini nickenoranapoli spazionea pepivintage botanicalnapoli winecafedamario'),
 ('4', 'Quartieri Spagnoli', 'Le traverse di Via Toledo',
  [(P+'rifugio.jpg', '60% 40%', 'Il Rifugio'), (V+'04-quartieri-spagnoli_exsalumeria.jpg', '72% 28%;background-size:135%', 'Ex Salumeria')],
  'il_rifugio_winebar luministnapoli exsalumeria spuzzule_winery jallinus_cocktail_bistro daboequartierispagnoli quostro.na apiciospritz ilgrillo_quartierispagnoli speranzellawinebar'),
]
PAPER = ('<svg style="position:absolute;inset:0;z-index:0" width="1080" height="1350"><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/>'
         '<feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .22  0 0 0 .16 0"/></filter><rect width="1080" height="1350" fill="#F1E6CF"/><rect width="1080" height="1350" filter="url(#pp)"/></svg>')


def tile(x, y, s):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;z-index:1" width="{s}" height="{s}" viewBox="0 0 100 100">'
            f'<rect width="100" height="100" fill="#FBF6EA"/><circle cx="50" cy="50" r="30" fill="none" stroke="#1F6E8C" stroke-width="5"/>'
            f'<path d="M50 22 C60 40 60 60 50 78 C40 60 40 40 50 22Z" fill="#E0A321"/><path d="M22 50 C40 40 60 40 78 50 C60 60 40 60 22 50Z" fill="#3E8E5A"/>'
            f'<circle cx="50" cy="50" r="7" fill="#1F6E8C"/>'
            f'<path d="M0 0 L16 0 L0 16Z M100 0 L84 0 L100 16Z M0 100 L16 100 L0 84Z M100 100 L84 100 L100 84Z" fill="#E0A321"/>'
            f'<rect width="100" height="100" fill="none" stroke="#e7dcc3" stroke-width="2"/></svg>')


TILES = ''.join(tile(i * 72, 1350 - 72, 72) for i in range(16))


def tape(x, y, w, r):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:42px;background:rgba(236,222,190,.85);transform:rotate({r}deg);'
            f'box-shadow:0 2px 4px rgba(0,0,0,.12);z-index:6;clip-path:polygon(2% 0,98% 4%,100% 100%,0 96%)"></div>')


def pol(x, y, w, h, img, pos, cap, rot):
    return (f'<div class="pol" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">'
            f'<div class="im" style="height:{h}px;background-image:url(\'{img}\');background-position:{pos}"></div>'
            f'<div class="cap">{cap}</div></div>' + tape(x + w // 2 - 70, y - 22, 140, rot * -1.5))


def slide(z):
    n, name, where, photos, handles = z
    hs = handles.split()
    assert len(hs) == 10, (name, len(hs))
    if len(photos) == 2:
        (a, pa, ca), (b, pb, cb) = photos
        ph = pol(70, 330, 440, 380, a, pa, ca, -3) + pol(570, 345, 440, 380, b, pb, cb, 2.5)
    else:
        a, pa, ca = photos[0]
        ph = pol(250, 320, 580, 400, a, pa, ca, -2)
    items = ''.join(f'<li><span>{i+1}</span>@{h}</li>' for i, h in enumerate(hs))
    return f'''<section class="pg">{PAPER}
<div class="rub">WHERE NEAPOLITANS GO OUT</div><div class="pager">{int(n)+1}/6</div>
<h1><i>{n.zfill(2)}</i> {name}</h1><div class="wh">{where}</div>
{ph}
<ol class="list">{items}</ol>
{TILES}</section>'''



import random as _r
_rnd=_r.Random(7); _x=100.0; _e=[]
while _x>0:
    _e.append(f'{_x:.1f}% {93+_rnd.uniform(-1.4,1.4):.2f}%'); _x-=_rnd.uniform(1.2,3.0)
_e.append('0% 93%')
TORN='polygon(0% 0%, 100% 0%, '+', '.join(_e)+')'

COVER = f"""<section class="pg">{PAPER}
<div class="hero" style="clip-path:{TORN};background-image:url('{P}plebiscito.jpg')"></div>
<div class="rub" style="top:58px">WHERE NEAPOLITANS GO OUT</div>
<div class="pager" style="color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.45)">1/6</div>
<div class="ct"><h2>L’aperitivo<br>della <i>Vigilia</i></h2><p>a Napoli, zona per zona</p></div>
<div class="stamp"><b>24</b><span>DIC</span></div>
<div class="hand" style="top:1145px">40 locali in 4 zone · scorri &#10141;</div>
{TILES}</section>"""

FINAL = f"""<section class="pg">{PAPER}
<div class="rub">WHERE NEAPOLITANS GO OUT</div><div class="pager">6/6</div>
{pol(300, 170, 480, 420, P+'s_1564090654281-eb1db56d15fc.jpg', '50% 40%', 'Cin cin!', -2.5)}
<div class="q">In quale zona<br>brindi il <i>24</i>?</div>
<div class="save"><svg width="46" height="56" viewBox="0 0 24 30"><path d="M3 2h18v26l-9-7-9 7z" fill="none" stroke="#B3261E" stroke-width="2.6" stroke-linejoin="round"/></svg>Salvalo per la Vigilia</div>
<div class="site">Visita il nostro sito<br><b>getnaplessorted.com</b></div>
{TILES}</section>"""

CSS = f'''
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Regular.ttf")}}
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Italic.ttf");font-style:italic}}
@font-face{{font-family:Bric;src:url("{F}BricolageGrotesque[opsz,wdth,wght].ttf");font-weight:200 800}}
@font-face{{font-family:Cav;src:url("{F}Caveat[wght].ttf");font-weight:400 700}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#777}}
.pg{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Bric;color:{INK}}}
.rub{{position:absolute;left:60px;top:58px;z-index:4;background:{RED};color:#fff;font:700 21px Bric;letter-spacing:.06em;padding:11px 20px;border-radius:30px;box-shadow:0 4px 10px rgba(0,0,0,.18)}}
.pager{{position:absolute;right:60px;top:64px;z-index:4;font:400 34px Inst;color:#5a4632}}
h1{{position:absolute;left:60px;top:128px;z-index:4;font:400 104px/1 Inst;letter-spacing:-.01em;white-space:nowrap}}
h1 i{{color:{RED}}}
.wh{{position:absolute;left:62px;top:248px;z-index:4;font:600 30px/1.25 Bric;color:{MUT};font-stretch:92%}}
.pol{{position:absolute;background:#fff;padding:16px 16px 0;box-shadow:0 14px 30px rgba(40,25,10,.32);z-index:5}}
.pol .im{{background-size:cover;background-repeat:no-repeat;filter:saturate(1.05) contrast(1.03)}}
.pol .cap{{height:66px;display:flex;align-items:center;justify-content:center;font:700 40px Cav;color:#2b1f14}}
.list{{position:absolute;left:60px;right:60px;top:810px;z-index:4;list-style:none;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(5,80px);column-gap:28px}}
.list li{{display:flex;align-items:center;gap:14px;font:700 31px Bric;font-stretch:88%;letter-spacing:-.01em;white-space:nowrap;border-bottom:2px dotted rgba(107,90,69,.35)}}
.list li span{{flex:none;width:42px;height:42px;border-radius:50%;background:{RED};color:#fff;display:flex;align-items:center;justify-content:center;font:400 26px Inst}}
.hero{{position:absolute;left:0;top:0;width:1080px;height:760px;z-index:2;background-size:auto 100%;background-position:42% 50%;background-repeat:no-repeat}}
.ct{{position:absolute;left:60px;top:770px;z-index:4}}
.ct h2{{font:400 128px/.92 Inst;letter-spacing:-.01em}} .ct h2 i{{color:{RED}}}
.ct p{{margin-top:22px;font:600 42px/1.2 Bric;color:#3C2C1E;font-stretch:90%}}
.stamp{{position:absolute;left:830px;top:900px;width:170px;height:170px;border-radius:50%;border:5px dashed {RED};color:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-12deg);z-index:4;background:rgba(241,230,207,.7)}}
.stamp b{{font:400 76px/1 Inst}} .stamp span{{font:800 18px Bric;letter-spacing:.2em}}
.hand{{position:absolute;left:60px;z-index:4;font:700 48px Cav;color:{RED};transform:rotate(-1.5deg)}}
.q{{position:absolute;left:60px;right:60px;top:690px;z-index:4;text-align:center;font:400 104px/.98 Inst}} .q i{{color:{RED}}}
.save{{position:absolute;left:0;right:0;top:960px;z-index:4;display:flex;align-items:center;justify-content:center;gap:18px;font:800 44px Bric;color:{RED};font-stretch:92%}}
.site{{position:absolute;left:0;right:0;top:1065px;z-index:4;text-align:center;font:600 36px/1.35 Bric;color:#3C2C1E}} .site b{{font-weight:800;font-size:46px;color:{INK}}}
'''

html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + COVER + ''.join(slide(z) for z in Z) + FINAL + '</body></html>'
open('/home/claude/vig/napoli.html', 'w').write(html)
print('ok')
