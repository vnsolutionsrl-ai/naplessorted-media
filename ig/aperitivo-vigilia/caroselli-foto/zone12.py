import sys
sys.path.insert(0, '/home/claude/mappa')
from zone_carousels import PAPER, torn, tile, TILES, lights, tape, CSS as BASECSS, RED, INK, MUT, F

P = 'file:///home/claude/foto/'
V = 'file:///home/claude/naplessorted-media/ig/aperitivo-vigilia/foto/'
BLUE = '#1F6E8C'; GREEN = '#3E8E5A'; GOLD = '#E0A321'
ACC = [RED, BLUE, GREEN]

RUB = ''


def pager(i, n, light=True):
    return ''  # comando fisso: niente numerazione delle slide
    bg = 'background:rgba(20,12,6,.55);color:#fff' if light else 'background:rgba(90,70,50,.12);color:#4a3828'
    return f'<div style="position:absolute;right:50px;top:50px;z-index:6;{bg};font:700 24px Bric;padding:8px 16px;border-radius:30px">{i}/{n}</div>'


def glasses(acc):
    return f'''<svg width="420" height="360" viewBox="0 0 420 360">
<g transform="rotate(-14 150 200)"><path d="M95 60h110l-10 95c-4 34-26 52-45 52s-41-18-45-52z" fill="#FFF6E2" stroke="{INK}" stroke-width="6"/>
<path d="M104 110h92l-5 45c-4 28-22 44-41 44s-37-16-41-44z" fill="#F4B740"/>
<circle cx="130" cy="140" r="5" fill="#fff" opacity=".8"/><circle cx="160" cy="165" r="4" fill="#fff" opacity=".8"/><circle cx="145" cy="120" r="3" fill="#fff" opacity=".8"/>
<path d="M150 207v90M110 300h80" stroke="{INK}" stroke-width="7" stroke-linecap="round"/></g>
<g transform="rotate(14 270 200)"><path d="M215 60h110l-10 95c-4 34-26 52-45 52s-41-18-45-52z" fill="#FFF6E2" stroke="{INK}" stroke-width="6"/>
<path d="M224 110h92l-5 45c-4 28-22 44-41 44s-37-16-41-44z" fill="#E8762B"/>
<circle cx="255" cy="150" r="5" fill="#fff" opacity=".8"/><circle cx="285" cy="128" r="4" fill="#fff" opacity=".8"/>
<path d="M270 207v90M230 300h80" stroke="{INK}" stroke-width="7" stroke-linecap="round"/></g>
<g fill="{acc}"><path d="M210 0l8 26 26 8-26 8-8 26-8-26-26-8 26-8z"/><path d="M60 30l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/><path d="M360 40l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/></g>
</svg>'''


def cover(z, n):
    return f'''<section class="pg">{PAPER}
<div class="photo" style="background-image:url('{z['bg']}');background-position:{z['bgpos']}"></div><div class="shade"></div>{lights_soft()}{f'<div class="credit" style="top:640px;bottom:auto;right:28px;color:#fff;text-shadow:0 1px 4px rgba(0,0,0,.6);font-size:18px">{z["credit"]}</div>' if z.get('credit') else ''}

<div class="tit"><p class="eb">L’aperitivo della Vigilia</p><h1 style="font-size:{z.get('fs',112)}px">{z['name']}</h1><p class="sub">{z['sub']}</p></div>
{TILES}
</section>'''


def vphoto(v, z, i, n):
    img, pos = v['foto']
    fit = v.get('fit', 'cover')
    bg = f"background-image:url('{img}');background-position:{pos};background-size:{fit}"
    extra = f'<div class="vnote">{v["note"]}</div>' if v.get('note') else ''
    town = ''
    eb = v['town'] if v.get('town') else z['short']
    return f'''<section class="pg">{PAPER}
<div class="vimg" style="{bg};{v.get('bgc','')}"></div>
{pager(i, n)}
<div class="vbox"><p class="eb">{eb}</p><h2 style="font-size:{min(100, fsz(v['name']))}px">{v['name']}</h2>
<div class="vrow"><div class="tag">@{v['h']}</div>{extra}</div></div>
<div class="cred">Foto: @{v['h']}</div>{TILES}
</section>'''


def spritz(acc):
    return f'''<svg width="420" height="360" viewBox="0 0 420 360">
<path d="M140 70h140l-14 230c-1 14-12 22-26 22h-60c-14 0-25-8-26-22z" fill="#FFF6E2" stroke="{INK}" stroke-width="6"/>
<path d="M146 140h128l-10 158c-1 10-9 16-19 16h-70c-10 0-18-6-19-16z" fill="#E8762B"/>
<rect x="170" y="170" width="34" height="34" rx="6" fill="#fff" opacity=".55" transform="rotate(12 187 187)"/><rect x="216" y="215" width="30" height="30" rx="6" fill="#fff" opacity=".5" transform="rotate(-10 231 230)"/>
<circle cx="262" cy="112" r="44" fill="#F4B740" stroke="{INK}" stroke-width="6"/><path d="M262 76v72M226 112h72M237 87l50 50M287 87l-50 50" stroke="#E8762B" stroke-width="4"/>
<path d="M190 40l40 230" stroke="{acc}" stroke-width="10" stroke-linecap="round"/>
<g fill="{acc}"><path d="M70 60l6 18 18 6-18 6-6 18-6-18-18-6 18-6z"/><path d="M350 180l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/></g></svg>'''


def bottle(acc):
    return f'''<svg width="420" height="360" viewBox="0 0 420 360">
<path d="M190 20h40v60c0 10 30 30 30 70v170c0 12-8 20-20 20h-60c-12 0-20-8-20-20V150c0-40 30-60 30-70z" fill="#2F5D3A" stroke="{INK}" stroke-width="6"/>
<rect x="186" y="14" width="48" height="40" rx="6" fill="#E0A321" stroke="{INK}" stroke-width="5"/>
<rect x="172" y="190" width="76" height="80" rx="8" fill="#FFF6E2" stroke="{INK}" stroke-width="4"/><text x="210" y="240" text-anchor="middle" font-family="Inst" font-size="38" fill="{acc}">24</text>
<path d="M220 110c6 20 8 40 6 70" stroke="#fff" stroke-width="6" opacity=".35" stroke-linecap="round"/>
<g fill="{acc}"><path d="M110 70l7 22 22 7-22 7-7 22-7-22-22-7 22-7z"/><path d="M320 60l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/><path d="M330 250l5 15 15 5-15 5-5 15-5-15-15-5 15-5z"/></g></svg>'''


ILL = [glasses, spritz, bottle]


def lights_soft(op=1.0):
    return f'<div style="position:absolute;inset:0;z-index:3;opacity:{op};pointer-events:none">' + lights().replace('opacity=".35"', 'opacity=".2"') + '</div>'


def fsz(name):
    import re
    L = len(re.sub('&[a-z]+;', 'x', name))
    return 118 if L <= 14 else 100 if L <= 17 else 84 if L <= 21 else 72


def vcard(v, z, i, n, k):
    acc = ACC[k % 3]
    return f'''<section class="pg">{PAPER}{lights()}
{pager(i, n, False)}
<div class="gl">{ILL[k % 3](acc)}</div>
<div class="cbox"><p class="eb" style="color:{acc}">{z['short']}</p><h2 style="font-size:{fsz(v['name'])}px">{v['name']}</h2>{f'<p class="vt">{v["town"]}</p>' if v.get('town') else ''}
<div class="tag" style="background:{acc}">@{v['h']}</div>{f'<div class="vnote">{v["note"]}</div>' if v.get('note') else ''}</div>
<div class="hand3" style="color:{acc}">{z['sub']}</div>{TILES}
</section>'''


def final(z, i, n, pol=None, sub='Tagga chi brinda con te.'):
    pol = pol or z.get('pol', 'file:///home/claude/foto/enh3/brindisi.jpg')
    return f'''<section class="pg">{PAPER}{lights_soft(.7)}
{pager(i, n, False)}
<div class="fq"><div class="fz">{z['short']}</div><h2>{z['q']}</h2><p>{sub}</p></div>
<div class="save">Salvalo</div>
<div class="site">Visita il nostro sito<br><b>getnaplessorted.com</b></div>
<div class="fpol"><div class="im" style="background-image:url('{pol}')"></div></div>{TILES}
</section>'''


CSS = BASECSS + f'''
.tit .sub{{font:700 52px Cav;color:{RED};margin-top:18px;transform:rotate(-1deg)}}
.vimg{{position:absolute;left:0;top:0;width:1080px;height:980px;z-index:2;clip-path:{torn(95, 23)};background-repeat:no-repeat;filter:saturate(1.05) contrast(1.03)}}
.vimg::after{{content:'';position:absolute;inset:0;background:linear-gradient(rgba(20,12,6,.35),transparent 22%)}}
.vbox{{position:absolute;left:66px;right:66px;top:985px;z-index:4}} .vrow{{display:flex;align-items:center;gap:22px;margin-top:16px}} .vrow .tag{{margin-top:0}} .vrow .vt{{margin-top:0}}
.vbox .eb,.cbox .eb{{font:700 30px Bric;color:{RED};letter-spacing:.01em}}
.vbox h2{{font:400 96px/.95 Inst;margin-top:8px}}
.vt{{font:600 32px Bric;color:{MUT};margin-top:12px}}
.tag{{display:inline-block;margin-top:22px;background:{RED};color:#fff;font:700 34px Bric;padding:12px 28px;border-radius:40px;box-shadow:0 5px 12px rgba(80,20,10,.22)}}
.vnote{{font:600 30px Bric;color:{RED};margin-top:14px}}
.cred{{position:absolute;right:40px;top:880px;z-index:5;font:600 22px Bric;color:#fff;background:rgba(20,12,6,.55);padding:6px 14px;border-radius:20px}}
.gl{{position:absolute;left:330px;top:290px;z-index:3;transform:scale(1.15);transform-origin:50% 0}}
.cbox{{position:absolute;left:90px;right:90px;top:700px;z-index:4;text-align:center;background:#FFFDF6;border-radius:22px;padding:44px 40px 50px;box-shadow:0 16px 34px rgba(60,35,15,.18);transform:rotate(-1.2deg);outline:3px dashed rgba(179,38,30,.35);outline-offset:-16px}}
.cbox h2{{font:400 118px/.95 Inst;margin-top:10px}}
.hand3{{position:absolute;left:0;right:0;bottom:118px;text-align:center;z-index:4;font:700 48px Cav;transform:rotate(-1.5deg)}}
.save{{top:820px}} .site{{top:950px;font:600 34px/1.4 Bric}} .site b{{font:700 50px Bric}}
'''


CSS += f'''
.photo,.shade{{height:750px}}
.rub{{transform:none}}
.tit{{top:775px}}
.vimg{{height:1000px}}
.vbox{{top:auto;bottom:150px}}
.vbox .eb{{font:700 26px Bric;letter-spacing:.08em;text-transform:uppercase}}
.vrow .vnote{{margin-top:0;font:600 28px Bric;color:{RED}}}
.cred{{right:32px;top:884px;font:600 20px Bric;color:rgba(255,255,255,.85);background:rgba(0,0,0,.35);padding:5px 12px;border-radius:16px}}
.fq{{top:250px}}
.fz{{font:700 26px Bric;letter-spacing:.08em;text-transform:uppercase;color:{RED}}}
.save{{top:640px}} .site{{top:760px}}
.fpol{{position:absolute;left:600px;top:700px;width:380px;background:#fff;padding:16px 16px 56px;box-shadow:0 14px 30px rgba(40,25,10,.3);transform:rotate(4deg);z-index:4}}
.fpol .im{{width:348px;height:348px;background-size:cover;background-position:50% 50%}}
'''


def build(z, out):
    vs = z['venues']
    n = len(vs) + 2
    body = cover(z, len(vs))
    k = 0
    for j, v in enumerate(vs):
        if v.get('foto'):
            body += vphoto(v, z, j + 2, n)
        else:
            body += vcard(v, z, j + 2, n, k); k += 1
    body += final(z, n, n)
    open(out, 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
    return n


def order(vs):
    """alfabetico, ma alterna foto e schede per il ritmo"""
    vs = sorted(vs, key=lambda v: v['name'].lower().replace('’', '').replace("'", ''))
    ph = [v for v in vs if v.get('foto')]; no = [v for v in vs if not v.get('foto')]
    out = []
    while ph or no:
        if ph: out.append(ph.pop(0))
        if no: out.append(no.pop(0))
        if no and len(no) > len(ph) * 1: out.append(no.pop(0))
    return out


def V_(name, h, town='', foto=None, **kw):
    d = dict(name=name, h=h, town=town, foto=foto); d.update(kw); return d


Z = {}
Z['chiaia'] = dict(name='Chiaia<br><i>e Posillipo</i>', short='Chiaia e Posillipo', sub='Il lungomare con l’abito della festa',
                   bg=P + 'big_1567202450477-a007e5fa7c8f.jpg', bgpos='30% 70%', q='Lungomare o Posillipo: dove alzi il calice?',
                   venues=[V_('Chalet Ciro', 'chaletciro_official', 'Mergellina'), V_('L’Antiquario', 'lantiquario_napoli'),
                           V_('Pacù', 'pacunapoli', 'Posillipo', (V + '01-chiaia_pacunapoli_inverno.jpg', '50% 50%')),
                           V_('Mosto', 'mostobirrerie'), V_('Mirà', 'miranapoli1958'),
                           V_('GrandTour Cocktail Boutique', 'grandtour.cocktail_boutique', 'Santa Lucia'),
                           V_('Grand Hotel Vesuvio', 'grandhotelvesuvio', 'Lungomare'),
                           V_('Flanagan’s', 'flanagans_napoli', 'Chiaia', (V + '01-chiaia_flanagans_napoli.jpg', '50% 50%')),
                           V_('Puteca Vineria Naturale', 'puteca_winebar'),
                           V_('Barril', 'barrilnapoli', 'Chiaia', (V + '01-chiaia_barrilnapoli.jpg', '50% 50%'))])
Z['vomero'] = dict(name='Vomero', short='Vomero', sub='Un brindisi di qualità', fs=130,
                   bg=P + 'big_1777403810593-7063e60f5618.jpg', bgpos='50% 50%', q='Vomero: dove brindi il&nbsp;24?',
                   venues=[V_('Archivio Storico', 'archivio_storico_napoli'), V_('Riot Concept Store', 'riotconceptstore'),
                           V_('Swig Bar', 'swig.bar', '', (V + '02-vomero_swig.bar.jpg', '50% 55%')), V_('Vineria Bandita', 'vineriabandita'), V_('Fonoteca', 'fonoteca_napoli'),
                           V_('Tasso Alcolico', 'tassoalcolico_official', '', (V + '02-vomero_tassoalcolico.jpg', '50% 50%')),
                           V_('Eleven Cocktail Bar', 'elevencocktailbar_napoli', '', (V + '02-vomero_elevencocktailbar.jpg', '50% 50%')),
                           V_('Riverso Bistrot', 'riversobistrot', '', (V + '02-vomero_riversobistrot.jpg', '50% 45%')),
                           V_('Made Cocktail Bar', 'made.cocktailbar'), V_('Flamingo Tropical Tiki Bar', 'flamingotropicaltiki')])
Z['centro'] = dict(name='Centro<br><i>storico</i>', short='Centro storico', sub='L’aperitivo autentico',
                   bg=P + 'big_1652731294937-742b3487354b.jpg', bgpos='50% 55%', q='Centro storico: dove brindi il&nbsp;24?',
                   venues=[V_('Kestè', 'kestenapoli'),
                           V_('Primo Maggio', 'primomaggio_bellini', 'Piazza Bellini', (V + '03-centro-storico_primomaggio_bellini.jpg', '50% 50%')),
                           V_('Ba-Bar House', 'ba_bar_house'), V_('Peppe Spritz', 'peppespritznapoli', 'Piazza Bellini'),
                           V_('Alkymya', 'alkymya_bellini', 'Piazza Bellini'), V_('Nick&amp;Nora', 'nickenoranapoli'),
                           V_('Spazio Nea', 'spazionea'), V_('Pepi Vintage', 'pepivintage'),
                           V_('Botanical Bar', 'botanicalnapoli', '', (V + '03-centro-storico_botanicalnapoli.jpg', '50% 50%')),
                           V_('Wine Café da Mario', 'winecafedamario', '', (V + '03-centro-storico_winecafedamario.jpg', '50% 40%'))])
Z['qs'] = dict(name='Quartieri Spagnoli<br><i>e Toledo</i>', short='Quartieri Spagnoli e Toledo', sub='Si brinda nel cuore di Napoli', fs=96,
               bg=P + 'big_1652731527727-482230226cb3.jpg', bgpos='50% 60%', q='Quartieri Spagnoli: dove brindi il&nbsp;24?',
               venues=[V_('Il Rifugio Wine Bar', 'il_rifugio_winebar', '', (P + 'rifugio_crop.jpg', '50% 30%'), note='Lo Spritz Maradona'),
                       V_('Luminist Café &amp; Bistrot', 'luministnapoli'),
                       V_('Ex Salumeria', 'exsalumeria', '', (V + '04-quartieri-spagnoli_exsalumeria.jpg', '50% 50%')),
                       V_('Spuzzulè Winery', 'spuzzule_winery'), V_('Jallinus Cocktail Bistrò', 'jallinus_cocktail_bistro'),
                       V_('Daboe', 'daboequartierispagnoli'), V_('Quostro', 'quostro.na'),
                       V_('A’piciò Spritz', 'apiciospritz', '', (V + '04-quartieri-spagnoli_apiciospritz.jpg', '50% 50%')),
                       V_('Il Grillo Wine Bar', 'ilgrillo_quartierispagnoli'), V_('Speranzella Wine Bar', 'speranzellawinebar')])
Z['pozzuoli'] = dict(name='Pozzuoli<br><i>e Campi Flegrei</i>', short='Pozzuoli e Campi Flegrei', sub='Non si ferma mai', fs=104,
                     bg=P + 'big_1743590296528-fea382f29f2f.jpg', bgpos='60% 55%', q='Campi Flegrei: dove brindi il&nbsp;24?',
                     venues=[V_('Maison Toledo', 'maisontoledopozzuoli', 'Pozzuoli'), V_('Cantieri Flegrei', 'cantieriflegreipozzuoli', 'Pozzuoli'),
                             V_('La Barreria', 'labarreriabar', 'Pozzuoli'), V_('Vagalume', 'vagalumenapoli'),
                             V_('Cycas', 'cycascafe', 'Bacoli'), V_('Mar Limone', 'mar_limone'), V_('Terrazza Ventidue', 'terrazzaventidue'),
                             V_('The Sign', 'thesign_pozzuoli', 'Pozzuoli'), V_('Spinoff', 'spinoffpozzuoli', 'Pozzuoli', (V + '05-pozzuoli_spinoffpozzuoli.jpg', '50% 55%')),
                             V_('UMD', 'umd.bar', 'Pozzuoli', (V + '05-pozzuoli_umd.bar.jpg', '50% 35%'))])
Z['sorrento'] = dict(name='Sorrento', short='Sorrento', sub='Una chicca per festeggiare', fs=130,
                     bg=P + 'big_1601385640761-f4977dee62f0.jpg', bgpos='30% 60%', q='Sorrento: dove brindi il&nbsp;24?',
                     venues=[V_('Shot Bar', 'shot_bar_sorrento'), V_('SHUB', 'shubsorrento'), V_('Bar Syrenuse', 'barsyrenuse', 'Piazza Tasso'),
                             V_('Bellavista Cocktail Bar', 'bellavistacocktailbar'), V_('D’Anton', 'dantonsorrento'), V_('Prosit', 'prosit_sorrento'),
                             V_('Zazà', 'zaza_sorrento'), V_('Lounge Bar Tasso', 'loungebar_tasso'), V_('La Pergola', 'lapergolasorrento')])
Z['salerno'] = dict(name='Salerno', short='Salerno', sub='La porta della Costiera', fs=130,
                    bg=P + 'big_1636731963203-3a6b6c0da317.jpg', bgpos='50% 55%', q='Salerno: dove brindi il&nbsp;24?',
                    venues=[V_('The Black Monday', 'theblackmondayspeakeasy'), V_('Dòmo il Vinaino', 'domo_il_vinaino'),
                            V_('Mondo Aperitivi', 'mondo_aperitivi'), V_('Bar Isoletta', 'isolettabarsalerno'),
                            V_('Passo Duomo', 'passoduomosalerno'), V_('Utopia Hostaria 0.65', 'utopia_0.65'),
                            V_('Bar Cercopiteco', 'barcercopiteco'), V_('Soul Cocktail Bar', 'soulsalerno'),
                            V_('Bocconcì', 'bocconcisalerno'), V_('Drinko Piteco', 'drinkopiteco_', 'Salerno', (V + '05-salerno_drinkopiteco_.jpg', '50% 50%')),
                            V_('Suscettibile', 'suscettibilesa', 'Salerno', (V + '05-salerno_suscettibilesa.jpg', '62% 50%'))])
Z['cava'] = dict(name='Cava de’ Tirreni<br><i>e Vietri</i>', short='Cava de’ Tirreni e Vietri', sub='Dai portici al mare', fs=104,
                 bg=P + 'big_1647167444783-8026946a7de1.jpg', bgpos='50% 50%', q='Cava o Vietri: dove brindi il&nbsp;24?',
                 venues=[V_('Barabocchio', 'barabocchio', 'Cava'), V_('In Vino Veritas', 'invinoveritascava_', 'Cava'),
                         V_('Morhum', 'morhum', 'Cava'), V_('Art Retrò', 'artretro_cava', 'Cava'), V_('Gran Caffè Gisò', 'grancaffegiso', 'Cava'),
                         V_('Borgozeroventi', 'borgozeroventi', 'Cava'), V_('Bar Atelier', 'baratelier.cavadetirreni', 'Cava'),
                         V_('Il Moro', 'ilmoroclub', 'Cava'),
                         V_('Bar Miramare', 'bar_miramare_vietri', 'Vietri sul Mare', (V + '09-cava-vietri_barmiramare.jpg', '50% 35%')),
                         V_('Eco del Mare', 'ecodelmare_vietri', 'Vietri sul Mare')])
Z['caserta'] = dict(name='Caserta', short='Caserta', sub='Un inizio di serata da re', fs=130,
                    bg=P + 'big_1767460775240-59eeeaaaf56e.jpg', bgpos='50% 40%', q='Caserta: dove brindi il&nbsp;24?',
                    venues=[V_('Mazzini Glamour', 'mazziniglamour_loungebar'), V_('Maktub', 'maktubarabicroom'), V_('Vieux Carrè', 'vieux_carre', 'Caserta', (V + '07-caserta_vieux_carre.jpg', '50% 10%')),
                            V_('Monkey Wine', 'monkeywinecaserta'), V_('Hide Speakeasy', 'hide.speakeasy'), V_('MiXtura', 'mixtura_caserta'),
                            V_('Baretto99', 'baretto99'), V_('Serao', 'bar_serao_caserta'), V_('Amaro', 'amarocaserta'), V_('Tarumbò', 'tarumbobar'),
                            V_('Frank Bar', 'frankbar.caserta', 'Caserta', (V + '07-caserta_frankbar.caserta.jpg', '50% 45%'))])
Z['aversa'] = dict(name='Aversa, Giugliano<br><i>e Frattamaggiore</i>', short='Aversa, Giugliano e Frattamaggiore',
                   sub='La terra della mozzarella alza il calice', fs=88,
                   bg=P + 'big_1564090654281-eb1db56d15fc.jpg', bgpos='50% 62%', q='Aversa, Giugliano o Fratta: dove&nbsp;brindi?',
                   venues=[V_('Macas', 'macas_aversa', 'Aversa'), V_('Accordi Sound Experience', 'accordi_sound_experience', 'Giugliano'),
                           V_('Makerè', 'makereloungebar', 'Giugliano'), V_('Terrazza Sentimento', 'terrazzasentimento.aversa', 'Aversa'),
                           V_('Bonsai Cocktail Bar', 'bonsai.cocktailbar', 'Aversa'), V_('Parentesi Concept Bar', 'parentesiconceptbar', 'Frattamaggiore'),
                           V_('Principi', 'principi_aversa', 'Aversa'), V_('Diplomatico Wine Bar', 'diplomaticowinebar', 'Frattamaggiore', (V + '08-aversa_diplomaticowinebar.jpg', '50% 45%')),
                           V_('Il Mantice', 'il_mantice', 'Frattamaggiore'), V_('Oro Nero', 'oroneroaversa', 'Aversa'),
                           V_('LUX Lounge Bar', 'luxloungebar.aversa', 'Aversa', (V + '08-aversa_luxloungebar.aversa.jpg', '50% 48%'))])
Z['nola'] = dict(name='Nola<br><i>e dintorni</i>', short='Nola e dintorni', sub='Il Nolano brinda forte',
                 bg=P + 'big_1762883469122-c15463bbce28.jpg', bgpos='50% 40%', q='Nolano: dove brindi il&nbsp;24?',
                 venues=[V_('Hugò Hubriacheria', 'hugo_hubriacheria', 'Pomigliano d’Arco'),
                         V_('Don Guido', 'donguidoristorante', 'San Vitaliano', (V + '06-nola_donguido.jpg', '50% 50%'), fit='contain', bgc='background-color:#14110d', note='Brunch della Vigilia dalle 12'),
                         V_('Otoro Ishi', 'otoro_ishi_nola', 'Nola', (V + '06-nola_otoro_ishi_nola.jpg', '50% 30%'), note='Il 24 brunch della Vigilia'), V_('Casa Caldarelli', 'casacaldarelli', 'Nola'),
                         V_('Azalè', 'azale.socialbistrot', 'Pomigliano d’Arco'),
                         V_('La Botteria', 'labotterianola', 'Nola', (V + '06-nola_labotterianola.jpg', '50% 45%')),
                         V_('Ritorno al Bar', 'ritorno_albar', 'Acerra'), V_('Mabirò', 'mabiro_pomigliano', 'Pomigliano d’Arco'),
                         V_('B-Club', 'bclubnola', 'Nola'), V_('Kadavé', 'kadaveofficial', 'Sant’Anastasia', (V + '06-nola_kadaveofficial.jpg', '50% 62%')),
                         V_('Yuri', 'yuriexperience', 'Nola, piazza Duomo', (V + '06-nola_yuriexperience.jpg', '50% 45%'))])
Z['avellino'] = dict(name='Avellino', short='Avellino', sub='L’Irpinia stappa la serata', fs=130,
                     bg=P + 'big_1778054629304-59cc69f2fe17.jpg', bgpos='50% 80%', q='Avellino: dove brindi il&nbsp;24?',
                     venues=[V_('Bros', 'bros.avellino'), V_('Casa Yummi', 'casa.yummi'), V_('Il Conte e la Baronessa', 'ilconteelabaronessa'),
                             V_('Uanm! Spritzeria', 'uanmspritzeria'), V_('Godot Art Bistrot', 'godotartbistrot'), V_('Nael', 'naelavellino'),
                             V_('Sana Life', 'sanalife_loungebar_avellino', '', (V + '10-avellino_sanalife.jpg', '50% 50%')),
                             V_('Garofalo Wine', 'garofalowine'), V_('Nolure', 'nolureloungebar'), V_('Dwine Vineria', 'dwineavellino')])

if __name__ == '__main__':
    ks = sys.argv[1:] or list(Z)
    for k in ks:
        z = Z[k]; z['venues'] = order(z['venues'])
        print(k, build(z, f'/home/claude/mappa/z12/{k}.html'))
