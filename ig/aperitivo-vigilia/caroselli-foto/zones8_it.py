import random
F = 'file:///home/claude/mappa/f2/'
P = 'file:///home/claude/foto/'
RED = '#B3261E'; INK = '#24180F'; MUT = '#6B5A45'

Z = [
    ('NAPOLI', [
    ('1', 'Chiaia e Posillipo', 'Il lungomare con l’abito della festa', 'm_1567202450477-a007e5fa7c8f.jpg', '30% 70%'),
    ('2', 'Vomero', 'Un brindisi di qualità', 'm_1777403810593-7063e60f5618.jpg', '50% 4%;background-size:330%'),
    ('3', 'Centro storico', 'L’aperitivo autentico', 'm_1652731294937-742b3487354b.jpg', '50% 55%'),
    ('4', 'Quartieri Spagnoli<br>e Toledo', 'Si brinda nel cuore di Napoli', 'm_1652731527727-482230226cb3.jpg', '50% 60%')]),
    ('SUL MARE', [
    ('5', 'Pozzuoli e Campi Flegrei', 'Non si ferma mai', 'm_1743590296528-fea382f29f2f.jpg', '60% 55%'),
    ('7', 'Castellammare di Stabia', 'Il brindisi davanti al golfo', 'golfo2.jpg', '50% 60%'),
    ('6', 'Salerno', 'La porta della Costiera', 'big_1636731963203-3a6b6c0da317.jpg', '50% 55%'),
    ('8', 'Vietri sul Mare', 'La Costiera comincia qui', 'm_1647167444783-8026946a7de1.jpg', '50% 50%')]),
    ('ENTROTERRA', [
    ('9', 'Caserta', 'Un inizio di serata da re', 'big_1767460775240-59eeeaaaf56e.jpg', '50% 40%'),
    ('10', 'Aversa', 'La mozzarella alza il calice', 'big_1564090654281-eb1db56d15fc.jpg', '50% 62%'),
    ('11', 'Nola e dintorni', 'Il Nolano brinda forte', 'w_nola.png', '75% 45%;background-size:190%'),
    ('12', 'Avellino', 'L’Irpinia stappa la serata', 'w_avellino.png', '22% 38%;background-size:200%')]),
]


def row(z):
    n, name, where, img, pos = z
    pic = (f'<div class="ph" style="background-image:url(\'{P}{img}\');background-position:{pos}"></div>' if img
           else f'<div class="ph empty">{n}</div>')
    return f'<div class="row">{pic}<div class="tx"><div class="nm">{name}</div><div class="wh">{where}</div></div></div>'


rnd = random.Random(7)
x = 100.0; edge = []
while x > 0:
    edge.append(f'{x:.1f}% {96 + rnd.uniform(-1.4, 1.4):.2f}%'); x -= rnd.uniform(1.2, 3.0)
edge.append('0% 96%')
TORN = 'polygon(0% 0%, 100% 0%, ' + ', '.join(edge) + ')'

PAPER = ('<svg style="position:absolute;inset:0;z-index:0" width="1080" height="1350"><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/>'
         '<feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .22  0 0 0 .16 0"/></filter><rect width="1080" height="1350" fill="#F1E6CF"/><rect width="1080" height="1350" filter="url(#pp)"/></svg>')

BODY = ''.join(f'<div class="grp"><div class="gh">{g}</div><div class="gr">' + ''.join(row(z) for z in zs) + '</div></div>' for g, zs in Z)
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Regular.ttf")}}
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Italic.ttf");font-style:italic}}
@font-face{{font-family:Bric;src:url("{F}BricolageGrotesque[opsz,wdth,wght].ttf");font-weight:200 800}}
@font-face{{font-family:Cav;src:url("{F}Caveat[wght].ttf");font-weight:400 700}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#777}}
.pg{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Bric;color:{INK}}}
.hero{{position:absolute;left:0;top:0;width:1080px;height:425px;z-index:2;clip-path:{TORN};
background:url("{P}plebiscito_wide.jpg") 50% 45%/cover no-repeat}}
.hero::after{{content:'';position:absolute;inset:0;background:linear-gradient(transparent 45%,rgba(20,12,6,.55))}}
.rub{{position:absolute;left:56px;top:56px;z-index:4;background:{RED};color:#fff;font:700 21px Bric;letter-spacing:.06em;padding:11px 20px;border-radius:30px;box-shadow:0 4px 10px rgba(0,0,0,.2)}}
.pager{{position:absolute;right:56px;top:62px;z-index:4;color:#fff;font:700 22px Bric;text-shadow:0 1px 6px rgba(0,0,0,.5)}}
h1{{position:absolute;left:56px;top:300px;z-index:4;color:#fff;font:400 100px/.95 Inst;text-shadow:0 3px 18px rgba(0,0,0,.4)}}
h1 i{{color:#FFE08A}}
.cols{{position:absolute;left:56px;right:56px;top:575px;z-index:3}}
.intro{{position:absolute;left:56px;right:56px;top:428px;z-index:3;font:500 30px/1.36 Bric;color:#3C2C1E}} .intro b{{color:{RED};font-weight:700}}
.grp{{margin-bottom:10px}}.gh{{font:800 22px Bric;letter-spacing:.14em;color:{RED};border-bottom:2px dashed rgba(179,38,30,.35);padding-bottom:6px;margin-bottom:4px}}
.gr{{display:grid;grid-template-columns:1fr 1fr;column-gap:30px}}
.row{{display:flex;align-items:center;gap:16px;height:84px}}
.ph{{flex:none;width:70px;height:70px;border-radius:50%;background-size:cover;border:5px solid #fff;box-shadow:0 6px 14px rgba(40,25,10,.25)}}
.ph.empty{{background:{RED};color:#fff;display:flex;align-items:center;justify-content:center;font:400 46px Inst}}
.nm{{font:700 26px/1.1 Bric;letter-spacing:-.01em}} .nm b{{color:{RED};font-weight:800;margin-right:4px}}
.wh{{margin-top:2px;font:500 21px/1.2 Bric;color:#5a4632}}
.hand{{position:absolute;left:56px;bottom:58px;line-height:1.05;z-index:3;font:700 40px Cav;color:{RED}}}
</style></head><body><section class="pg">{PAPER}
<div class="hero"></div>


<div class="intro">La Vigilia a Napoli comincia con l’aperitivo. Qui trovi i locali divisi per zona: scegli quello più vicino a te, divertiti, <b>bevi bene</b>, balla e goditi il momento con chi ti rende felice.</div>
<div class="cols">{BODY}</div>
<div class="hand">Non lasciare a casa l’amico astemio</div>
</section></body></html>'''
open('/home/claude/mappa/zones8_it.html', 'w').write(html)
print('ok')
