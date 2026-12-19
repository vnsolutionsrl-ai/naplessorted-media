import random, html as H
F = 'file:///home/claude/mappa/f2/'
P = 'file:///home/claude/foto/'
V = 'file:///home/claude/naplessorted-media/ig/aperitivo-vigilia/foto/'
RED = '#B3261E'; INK = '#24180F'; MUT = '#6B5A45'

PAPER = ('<svg style="position:absolute;inset:0;z-index:0" width="1080" height="1350"><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/>'
         '<feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .22  0 0 0 .16 0"/></filter><rect width="1080" height="1350" fill="#F1E6CF"/><rect width="1080" height="1350" filter="url(#pp)"/></svg>')


def torn(base, seed):
    rnd = random.Random(seed); x = 100.0; edge = []
    while x > 0:
        edge.append(f'{x:.1f}% {base + rnd.uniform(-1.4, 1.4):.2f}%'); x -= rnd.uniform(1.2, 3.0)
    edge.append(f'0% {base}%')
    return 'polygon(0% 0%, 100% 0%, ' + ', '.join(edge) + ')'


def tile(x, y, s):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;z-index:1" width="{s}" height="{s}" viewBox="0 0 100 100">'
            f'<rect width="100" height="100" fill="#FBF6EA"/><circle cx="50" cy="50" r="30" fill="none" stroke="#1F6E8C" stroke-width="5"/>'
            f'<path d="M50 22 C60 40 60 60 50 78 C40 60 40 40 50 22Z" fill="#E0A321"/><path d="M22 50 C40 40 60 40 78 50 C60 60 40 60 22 50Z" fill="#3E8E5A"/>'
            f'<circle cx="50" cy="50" r="7" fill="#1F6E8C"/>'
            f'<path d="M0 0 L16 0 L0 16Z M100 0 L84 0 L100 16Z M0 100 L16 100 L0 84Z M100 100 L84 100 L100 84Z" fill="#E0A321"/>'
            f'<rect width="100" height="100" fill="none" stroke="#e7dcc3" stroke-width="2"/></svg>')


TILES = ''.join(tile(i * 90, 1350 - 90, 90) for i in range(12))


def lights():
    def qp(p0, p1, p2, t):
        return ((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1])
    bulbs = ''
    for s in [((-20, 40), (270, 170), (540, 120)), ((540, 120), (810, 70), (1100, 190))]:
        for i in range(1, 10):
            bx, by = qp(*s, i / 10)
            bulbs += (f'<g transform="translate({bx:.0f} {by:.0f})"><rect x="-5" y="0" width="10" height="9" rx="2" fill="#3a2a1c"/>'
                      f'<ellipse cx="0" cy="22" rx="10" ry="14" fill="#FFD27A"/><ellipse cx="0" cy="22" rx="22" ry="26" fill="#FFC35A" opacity=".35" filter="url(#gl)"/></g>')
    return (f'<svg style="position:absolute;left:0;top:0;z-index:3" width="1080" height="260" viewBox="0 0 1080 260">'
            f'<defs><filter id="gl"><feGaussianBlur stdDeviation="6"/></filter></defs>'
            f'<path d="M-20 40 Q270 170 540 120 Q810 70 1100 190" stroke="#2b1f14" stroke-width="3" fill="none"/>{bulbs}</svg>')


def tape(x, y, w, r):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:46px;background:rgba(236,222,190,.82);transform:rotate({r}deg);box-shadow:0 2px 4px rgba(0,0,0,.12);z-index:6;clip-path:polygon(2% 0,98% 4%,100% 100%,0 96%)"></div>'


def pager(i, n, light=True):
    c = '#fff' if light else '#5a4632'
    sh = 'text-shadow:0 1px 6px rgba(0,0,0,.5);' if light else ''
    return f'<div style="position:absolute;right:56px;top:62px;z-index:6;color:{c};{sh}font:700 22px Bric">{i}/{n}</div>'


RUB = '<div class="rub">WHERE NEAPOLITANS GO OUT</div>'
GLASS = ('<svg width="34" height="40" viewBox="0 0 34 40"><path d="M5 3h24l-3 15c-1 5-5 8-9 8s-8-3-9-8z" fill="#E8762B"/>'
         '<path d="M6 8h22" stroke="#fff" stroke-width="2" opacity=".6"/><path d="M17 26v9M10 37h14" stroke="#B3261E" stroke-width="3" stroke-linecap="round"/></svg>')


def zpol(z):
    if not z.get('pol'):
        return ''
    img, pos, cap = z['pol']
    return (f'<div class="pol" style="left:790px;top:120px;width:230px;padding:12px 12px 52px;transform:rotate(5deg);z-index:5">'
            f'<div class="im" style="width:206px;height:240px;background-image:url(\'{img}\');background-position:{pos}"></div>'
            f'<div class="cap" style="font-size:30px;bottom:8px">{cap}</div></div>')


def cover(c, n):
    pol = ''
    if c.get('pol'):
        img, pos, cap = c['pol']
        pol = (f'<div class="pol"><div class="im" style="background-image:url(\'{img}\');background-position:{pos}"></div><div class="cap">{cap}</div></div>'
               + tape(800, 404, 150, 3))
    return f'''<section class="pg">{PAPER}
<div class="photo" style="background-image:url('{c['bg']}');background-position:{c['bgpos']}"></div><div class="shade"></div>{lights()}
<div class="rub" style="top:200px">WHERE NEAPOLITANS GO OUT</div>{pol}
<div class="tit"><p class="eb">Christmas Eve aperitivo</p><h1>{c['title']}</h1></div>
<div class="stamp"><b>24</b><span>DEC</span></div>
<div class="hand">{c['hand']} <span>&#10141;</span></div>{TILES}
<div class="credit">{c.get('credit','')}</div>
</section>'''


def zone(z, i, n):
    rows = ''
    for k, (name, town, handle) in enumerate(sorted(z['venues'], key=lambda v: v[0].lower()), 1):
        sub = (f'{town} · ' if town else '') + f'<b>@{handle}</b>'
        rows += f'<div class="v"><div class="num">{GLASS}</div><div><div class="vn">{name}</div><div class="vs">{sub}</div></div></div>'
    return f'''<section class="pg">{PAPER}
<div class="hero" style="background-image:url('{z['img']}');background-position:{z['pos']}"></div>
{RUB}{pager(i, n)}
{zpol(z)}<div class="zt"><div class="zn">Christmas Eve aperitivo</div><h2>{z['name']}</h2><div class="zw">{z['where']}</div></div>
<div class="list">{rows}</div>
<div class="hand2">{z['hand']}</div>
<div class="credit" style="color:{MUT}">{z.get('credit','')}</div>
</section>'''


def plan(p, i, n):
    steps = ''
    for k, (when, head, body) in enumerate(p['steps'], 1):
        steps += (f'<div class="st"><div class="dot">{k}</div><div><div class="when">{when}</div>'
                  f'<div class="sh">{head}</div><div class="sb">{body}</div></div></div>')
    pol = ''
    if p.get('pol'):
        img, pos, cap = p['pol']
        pol = (f'<div class="pol" style="left:700px;top:150px;width:300px;transform:rotate(4deg)"><div class="im" style="width:264px;height:330px;background-image:url(\'{img}\');background-position:{pos};background-size:cover"></div><div class="cap" style="font-size:36px">{cap}</div></div>'
               + tape(790, 128, 130, -3))
    return f'''<section class="pg">{PAPER}
<div class="rub" style="top:64px">WHERE NEAPOLITANS GO OUT</div>{pager(i, n, False)}
<div class="ptit" style="max-width:{'600px' if pol else '960px'}"><h2>{p['title']}</h2><p>{p['lead']}</p></div>{pol}
<div class="steps">{steps}</div>{TILES}
</section>'''


def getting(g, i, n):
    items = ''
    for place, how in g['items']:
        items += f'<div class="gi"><div class="gp">{place}</div><div class="gh">{how}</div></div>'
    return f'''<section class="pg">{PAPER}
<div class="rub" style="top:64px">WHERE NEAPOLITANS GO OUT</div>{pager(i, n, False)}
<div class="ptit"><h2>Getting there <i>from Naples</i></h2><p>{g['lead']}</p></div>
<div class="glist">{items}</div>
{TILES}
</section>'''


def final(f, i, n):
    return f'''<section class="pg">{PAPER}{lights()}
{pager(i, n, False)}
<div class="fq"><div class="fz">{f['zones']}</div><h2>{f['q']}</h2><p>{f['sub']}</p></div>
<div class="save">Save it · <span>Salvalo</span></div>
<div class="site">Visit our site · <span>Visita il nostro sito</span><br><b>getnaplessorted.com</b></div>
<div class="stamp" style="left:820px;top:1010px"><b>24</b><span>DEC</span></div>{TILES}
</section>'''


CSS = f'''
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Regular.ttf")}}
@font-face{{font-family:Inst;src:url("{F}InstrumentSerif-Italic.ttf");font-style:italic}}
@font-face{{font-family:Bric;src:url("{F}BricolageGrotesque[opsz,wdth,wght].ttf");font-weight:200 800}}
@font-face{{font-family:Cav;src:url("{F}Caveat[wght].ttf");font-weight:400 700}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#777}}
.pg{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Bric;color:{INK}}}
.photo{{position:absolute;left:0;top:0;width:1080px;height:800px;z-index:2;clip-path:{torn(93, 7)};background-size:cover;background-repeat:no-repeat;filter:saturate(1.06) contrast(1.04)}}
.shade{{position:absolute;left:0;top:0;width:1080px;height:800px;z-index:2;clip-path:{torn(93, 7)};background:linear-gradient(rgba(20,10,5,.3),transparent 30%)}}
.rub{{position:absolute;left:56px;top:56px;z-index:6;background:{RED};color:#fff;font:700 22px Bric;letter-spacing:.06em;padding:12px 22px;border-radius:40px;transform:rotate(-2deg);box-shadow:0 4px 10px rgba(0,0,0,.2)}}
.tit{{position:absolute;left:66px;top:792px;z-index:4;color:{INK}}}
.tit h1{{font:400 112px/.92 Inst;letter-spacing:-.01em;margin-top:14px}} .tit h1 i{{color:{RED}}}
.tit .eb{{font:700 34px Bric;color:{RED};letter-spacing:.01em}}
.pol{{position:absolute;left:712px;top:430px;width:330px;background:#fff;padding:18px 18px 70px;box-shadow:0 14px 30px rgba(40,25,10,.35);transform:rotate(5deg);z-index:5}}
.pol .im{{width:294px;height:294px;background-size:cover;background-repeat:no-repeat}}
.pol .cap{{position:absolute;left:0;right:0;bottom:12px;text-align:center;font:700 40px Cav;color:#2b1f14}}
.stamp{{position:absolute;left:850px;top:1000px;width:150px;height:150px;border-radius:50%;border:4px dashed {RED};color:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-12deg);z-index:4;background:rgba(241,230,207,.6)}}
.stamp b{{font:400 66px/1 Inst}} .stamp span{{font:800 15px Bric;letter-spacing:.2em}}
.hand{{position:absolute;left:66px;top:1150px;z-index:4;font:700 46px Cav;color:{RED};transform:rotate(-1.5deg)}} .hand span{{font-family:Bric;font-weight:700}}
.credit{{position:absolute;right:24px;bottom:100px;z-index:4;font:500 20px Bric;color:#6B5A45;opacity:.85}}
.hero{{position:absolute;left:0;top:0;width:1080px;height:520px;z-index:2;clip-path:{torn(95, 11)};background-size:cover;background-repeat:no-repeat;filter:saturate(1.06) contrast(1.04) sepia(.08)}}
.hero::after{{content:'';position:absolute;inset:0;background:linear-gradient(rgba(20,12,6,.25),transparent 30%,transparent 40%,rgba(20,12,6,.85))}}
.zt{{position:absolute;left:56px;right:56px;bottom:870px;z-index:4;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.45)}}
.zn{{font:700 30px Bric;letter-spacing:.04em;color:#FFE08A}}
.zt h2{{font:400 80px/.98 Inst;margin-top:4px}}
.zw{{font:600 30px Bric;margin-top:8px;opacity:.95}}
.list{{position:absolute;left:56px;right:56px;top:556px;z-index:3}}
.v{{display:flex;align-items:center;gap:26px;height:122px;border-bottom:2px dashed rgba(107,90,69,.28)}}
.v:last-child{{border-bottom:0}}
.num{{flex:none;width:68px;height:68px;border-radius:50%;background:#FBF4E3;border:3px solid {RED};color:#fff;display:flex;align-items:center;justify-content:center;font:400 44px/1 Inst;box-shadow:0 4px 10px rgba(80,20,10,.25)}}
.vn{{font:700 38px/1.1 Bric;letter-spacing:-.01em}}
.vs{{margin-top:6px;font:500 29px/1.25 Bric;color:{MUT}}} .vs b{{color:{RED};font-weight:700}}
.hand2{{position:absolute;left:56px;bottom:44px;z-index:3;font:700 42px Cav;color:{RED};transform:rotate(-1deg)}}
.ptit{{position:absolute;left:66px;top:170px;z-index:4}}
.ptit h2{{font:400 96px/.95 Inst}} .ptit h2 i{{color:{RED}}}
.ptit p{{margin-top:22px;font:500 32px/1.35 Bric;color:#3C2C1E}}
.steps{{position:absolute;left:66px;right:66px;top:500px;z-index:4}}
.st{{display:flex;gap:28px;margin-bottom:60px}}
.dot{{flex:none;width:76px;height:76px;border-radius:50%;border:4px solid {RED};color:{RED};display:flex;align-items:center;justify-content:center;font:400 46px/1 Inst;background:#FBF4E3}}
.when{{font:700 34px Cav;color:{RED}}}
.sh{{font:700 38px/1.1 Bric;margin-top:2px}}
.sb{{font:500 32px/1.35 Bric;color:#3C2C1E;margin-top:8px;max-width:820px}}
.glist{{position:absolute;left:66px;right:66px;top:400px;z-index:4}}
.gi{{background:#fffdf7;border-radius:6px;padding:30px 38px;margin-bottom:26px;box-shadow:0 8px 20px rgba(40,25,10,.14);border-left:10px solid {RED}}}
.gp{{font:400 58px/1 Inst}}
.gh{{font:500 32px/1.35 Bric;color:#3C2C1E;margin-top:10px}}
.fq{{position:absolute;left:66px;right:66px;top:330px;z-index:4}}
.fz{{font:700 40px Cav;color:{RED}}}
.fq h2{{font:400 104px/.95 Inst;margin-top:10px}}
.fq p{{font:500 34px Bric;color:#3C2C1E;margin-top:28px}}
.save{{position:absolute;left:66px;top:800px;z-index:4;background:{RED};color:#fff;font:700 38px Bric;padding:18px 34px;border-radius:50px;box-shadow:0 6px 14px rgba(80,20,10,.25)}}
.save span{{font-weight:500;opacity:.9}}
.site{{position:absolute;left:66px;top:930px;z-index:4;font:500 30px/1.4 Bric;color:#3C2C1E}} .site b{{font:700 46px Bric;color:{INK}}}
'''


def build(c, out):
    n = 6
    body = cover(c['cover'], n) + zone(c['z1'], 2, n) + zone(c['z2'], 3, n) + plan(c['plan'], 4, n) + getting(c['get'], 5, n) + final(c['final'], 6, n)
    open(out, 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')


C = {}
FW = P  # wiki thumbnails live in foto/
C['salerno'] = dict(
    cover=dict(bg=P + 'big_1636731963203-3a6b6c0da317.jpg', bgpos='50% 55%', title='Salerno,<br><i>Cava &amp; Vietri</i>',
               pol=(V + '09-cava-vietri_barmiramare.jpg', '50% 30%', 'Bar Miramare, Vietri'),
               hand='10 places for the 24th', credit='Polaroid: Bar Miramare, Vietri sul Mare'),
    z1=dict(num=5, name='Salerno', where='Corso Vittorio Emanuele · around the Duomo',
            img=P + 'big_1636649457294-51cd9a476e17.jpg', pos='50% 60%', hand='Swipe for Cava &amp; Vietri &#10141;',
            venues=[('Cercopiteco', 'Largo Dogana Regia', 'barcercopiteco'), ('Dòmo il Vinaino', '', 'domo_il_vinaino'),
                    ('Mondo Aperitivi', '', 'mondo_aperitivi'), ('Utopia Hostaria 0.65', '', 'utopia_0.65'),
                    ('Passo Duomo', 'Piazza Alfano I', 'passoduomosalerno')]),
    z2=dict(num=9, name='Cava de’ Tirreni<br>&amp; Vietri sul Mare', where='Corso Umberto I, under the arcades',
            img=P + 'big_1647167444783-8026946a7de1.jpg', pos='50% 50%', hand='All three in one go &#10141;',
            venues=[('Barabocchio', 'Cava', 'barabocchio'), ('In Vino Veritas', 'Cava', 'invinoveritascava_'),
                    ('Morhum', 'Cava', 'morhum'), ('Art Retrò', 'Cava', 'artretro_cava'),
                    ('Bar Miramare', 'Vietri', 'bar_miramare_vietri')]),
    plan=dict(title='Three towns, <i>one line</i>', lead='One railway links all three, so a single afternoon and evening covers the lot.',
              steps=[('Afternoon', 'Start in Cava', 'Corso Umberto I runs under the arcades of the old town.'),
                     ('Before sunset', 'Hop to Vietri', 'The train from Cava to Vietri sul Mare takes 4 minutes. The sun sets around 4.40pm.'),
                     ('Evening', 'Finish in Salerno', 'Vietri to Salerno is under 10 minutes by train. Get off at Duomo-Via Vernieri for the old town.')]),
    get=dict(lead='All by train, no car needed.', hand='One more swipe &#10141;',
             items=[('Salerno', 'Direct trains from Napoli Centrale, from about 35 minutes.'),
                    ('Cava de’ Tirreni &amp; Vietri sul Mare', 'Metropolitano trains from Napoli Piazza Garibaldi stop at both, about an hour to Cava.'),
                    ('Getting back', 'Look up your last train back for the 24th on trenitalia.com before the first glass.')]),
    final=dict(zones='Salerno · Cava · Vietri', q='Cava, Vietri or Salerno: where’s your glass?', sub='Tag who you’re toasting with.'),
)
C['caserta'] = dict(
    cover=dict(bg=P + 'big_1767460775240-59eeeaaaf56e.jpg', bgpos='50% 40%', title='Caserta,<br><i>Aversa &amp; around</i>',
               pol=(P + 'big_1717317948909-e899c36b32b2.jpg', '50% 50%', 'Reggia di Caserta'),
               hand='10 places for the 24th', credit=''),
    z1=dict(num=7, name='Caserta', where='Piazza Vanvitelli · Corso Trieste',
            img=P + 'big_1767461227394-1824a94f146c.jpg', pos='50% 45%', hand='Swipe for Aversa &amp; around &#10141;',
            venues=[('Mazzini Glamour', '', 'mazziniglamour_loungebar'), ('Maktub Arabic Room', '', 'maktubarabicroom'),
                    ('Vieux Carrè', '', 'vieux_carre'), ('Monkey Wine', '', 'monkeywinecaserta'),
                    ('Hide Speakeasy', '', 'hide.speakeasy')]),
    z2=dict(num=8, name='Aversa, Giugliano<br>&amp; Frattamaggiore', where='Via Seggio in Aversa',
            img=P + 'big_1564090654281-eb1db56d15fc.jpg', pos='50% 62%', hand='Aversa to Caserta in one go &#10141;',
            pol=(FW + 'w_aversa.png', '50% 40%', 'Aversa'),
            venues=[('Macas', 'Aversa', 'macas_aversa'), ('Bonsai Cocktail Bar', 'Aversa', 'bonsai.cocktailbar'),
                    ('Principi', 'Aversa', 'principi_aversa'), ('Makerè', 'Giugliano', 'makereloungebar'),
                    ('Parentesi', 'Frattamaggiore', 'parentesiconceptbar')]),
    plan=dict(title='Aversa first, <i>Caserta last</i>', lead='Aversa and Caserta sit on the same railway line out of Naples.',
              steps=[('Afternoon', 'Start in Aversa', 'Begin around Via Seggio, in the old centre.'),
                     ('Early evening', 'Train to Caserta', 'Direct trains from Aversa to Caserta take 20 to 30 minutes.'),
                     ('Evening', 'Piazza Vanvitelli', 'Finish around the square and Corso Trieste.')]),
    get=dict(lead='Both are a short regional train ride away.', hand='One more swipe &#10141;',
             items=[('Aversa', 'Direct trains from Napoli Centrale, about 25 minutes.'),
                    ('Caserta', 'Direct trains from Napoli Centrale, about 45 minutes.'),
                    ('Getting back', 'Look up your last train back for the 24th on trenitalia.com before the first glass.')]),
    final=dict(zones='Caserta · Aversa · Giugliano · Frattamaggiore', q='Aversa first, or straight to Piazza Vanvitelli?', sub='Tag who you’re toasting with.'),
)
C['nola'] = dict(
    cover=dict(bg=V + '10-avellino_sanalife.jpg', bgpos='0% 55%;background-size:118% auto', title='Nola<br><i>&amp; Avellino</i>',
               hand='10 places for the 24th', credit='Photo: Sana Life Lounge Bar, Avellino'),
    z1=dict(num=6, name='Nola &amp; around', where='Piazza Duomo · Corso Tommaso Vitale',
            img=P + 'big_1762883469122-c15463bbce28.jpg', pos='50% 40%', hand='Swipe for Avellino &#10141;',
            pol=(FW + 'w_nola.png', '62% 35%', 'Nola'),
            venues=[('Don Guido Brasa &amp; Tapas', 'San Vitaliano', 'donguidoristorante'), ('Otoro', 'Nola', 'otoro_ishi_nola'),
                    ('Yuri', 'Nola, Piazza Duomo', 'yuriexperience'), ('Casa Caldarelli', 'Nola', 'casacaldarelli'),
                    ('Hugò Hubriacheria', 'Pomigliano d’Arco', 'hugo_hubriacheria')]),
    z2=dict(num=10, name='Avellino', where='Corso Vittorio Emanuele',
            img=P + 'big_1778054629304-59cc69f2fe17.jpg', pos='50% 80%', hand='Good to know &#10141;',
            pol=(FW + 'w_avellino_crop.png', '50% 30%', 'Avellino'),
            venues=[('Bros', '', 'bros.avellino'), ('Casa Yummi', '', 'casa.yummi'),
                    ('Il Conte e la Baronessa', '', 'ilconteelabaronessa'), ('Uanm Spritzeria', '', 'uanmspritzeria'),
                    ('Sana Life Lounge Bar', '', 'sanalife_loungebar_avellino')]),
    plan=dict(title='Two trips, <i>pick one</i>', lead='Nola and Avellino are separate outings from Naples.',
              pol=(V + '06-nola_donguido.jpg', '50% 30%', 'Don Guido'),
              steps=[('From midday · Nola', 'Christmas Eve brunch', 'Don Guido in San Vitaliano runs a Christmas Eve brunch from midday.'),
                     ('Afternoon · Nola', 'The centre', 'Piazza Duomo and Corso Tommaso Vitale.'),
                     ('Or · Avellino', 'Corso Vittorio Emanuele', 'The city’s main street. Keep an eye on the last bus back to Naples.')]),
    get=dict(lead='One train, one bus.', hand='One more swipe &#10141;',
             items=[('Nola, San Vitaliano, Pomigliano', 'Circumvesuviana, Baiano line. Works have changed the route out of Naples, so check the current service on eavsrl.it.'),
                    ('Avellino', 'AIR Campania buses from the Metropark terminal at Napoli Centrale, about an hour.'),
                    ('Getting back', 'On the 24th last year the final bus from Avellino to Naples left at 6pm. Check this year’s on aircampania.it.')]),
    final=dict(zones='Nola · Avellino', q='Nola or Avellino: where’s your toast on the 24th?', sub='Tag who you’re toasting with.'),
)

if __name__ == '__main__':
    for k, c in C.items():
        build(c, f'/home/claude/mappa/zona_{k}.html')
    print('ok')
