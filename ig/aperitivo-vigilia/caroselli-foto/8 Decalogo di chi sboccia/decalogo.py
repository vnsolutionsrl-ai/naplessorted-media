"""Carosello «Le leggi del napoletano · La Vigilia di Natale»."""
import sys
sys.path.insert(0, '/home/claude/mappa')
from zone_carousels import PAPER, TILES, lights, CSS as BASECSS, RED, INK, MUT

GREEN = '#3E8E5A'; BLUE = '#1F6E8C'
RUB = '<div class="rub">DOVE I LOCALS SBOCCIANO LA VIGILIA</div>'

ARTS = [
    ('Il gruppo «Aperitivo 24» si sveglia ogni anno il 23.', 'In quaranta dicono «ci sto». Se ne presentano sei.'),
    ('«Oggi mi tengo leggero» dura fino alla prima friggitoria.', 'Il cenone è alle nove. La frittatina è adesso.'),
    ('Alle cinque si brinda, alle otto si è a tavola.', 'Le otto di mammà sono le sette e cinquantacinque.'),
    ('Ti vesti per il cenone, ma ti vede mezza città.', 'La zia vedrà un vestito già passato per Chiaia.'),
    ('Al bancone non arrivi: il bicchiere viaggia sopra le teste.', 'Arriva mezzo pieno. L’altra metà ha fatto gli auguri.'),
    ('Fai gli auguri a gente vista l’ultima volta al liceo.', '«Stai sempre uguale!» Nessuno dei due ricorda il nome.'),
    ('C’è sempre l’amico col regalino. Tu non l’hai preso.', 'Gli offri il giro e dici che il pacco arriva.'),
    ('Da casa arriva la chiamata: manca una cosa.', 'Il limone. Sempre il limone. E il fruttivendolo ha chiuso.'),
    ('L’amico astemio guida, e decide lui quando si va.', 'Alle sette e mezza accende la macchina senza dire niente.'),
    ('Il 24 è la prova generale del 31.', 'Stessi amici, stessa piazza, stesso brindisi.'),
]
ACC = [RED, BLUE, GREEN]
N = 2 + len(ARTS) // 2


def nb(t):
    w = t.rsplit(' ', 1)
    return w[0] + '&nbsp;' + w[1] if len(w) == 2 else t


def pager(i):
    return f'<div class="pgr">{i}/{N}</div>'


def cover():
    return f'''<section class="pg">{PAPER}{lights()}
{RUB}
<div class="ctit"><p class="eb">Aperitivo del 24 dicembre</p>
<h1>Il decalogo<br><i>di chi sboccia</i></h1>
<p class="csub">la Vigilia, articolo per articolo</p></div>
<div class="seal"><span>ART.</span><b>1–10</b></div>
{TILES}</section>'''


def law(i, k):
    cards = ''
    for j in range(2):
        n = k * 2 + j
        a, b = [nb(x) for x in ARTS[n]]
        acc = ACC[n % 3]
        cards += f'<div class="card" style="transform:rotate({-1.2 if j == 0 else 1}deg)"><div class="art" style="color:{acc}">Art. {n + 1}</div><h2>{a}</h2><p>{b}</p></div>'
    return f'''<section class="pg">{PAPER}{lights()}
{RUB}{pager(i)}
<div class="cards">{cards}</div>
{TILES}</section>'''


def final():
    return f'''<section class="pg">{PAPER}{lights()}
{RUB}{pager(N)}
<div class="fq"><p class="eb">Art. 11</p><h2>Quale legge<br><i>aggiungi tu?</i></h2><p class="fs">E tu dove vuoi brindare ilScrivila nei commenti e tagga l’amico astemio.nbsp;24? Scrivilo nei commenti e tagga l’amico astemio.</p></div>
<div class="save">Salvalo</div>
<div class="site">Visita il nostro sito<br><b>getnaplessorted.com</b></div>
{TILES}</section>'''


CSS = BASECSS + f'''
.rub{{top:190px;transform:none}}
.pgr{{position:absolute;right:50px;top:196px;z-index:6;background:rgba(90,70,50,.12);color:#4a3828;font:700 24px Bric;padding:8px 16px;border-radius:30px}}
.ctit{{position:absolute;left:66px;right:66px;top:340px;z-index:4}}
.ctit .eb{{font:700 30px Bric;color:{RED};letter-spacing:.08em;text-transform:uppercase}}
.ctit h1{{font:400 172px/.9 Inst;letter-spacing:-.015em;margin-top:26px;color:{INK}}} .ctit h1 i{{color:{RED}}}
.csub{{font:700 78px Cav;color:{INK};margin-top:34px;transform:rotate(-1.5deg)}}
.seal{{position:absolute;right:90px;top:1000px;width:190px;height:190px;border-radius:50%;border:5px double {RED};color:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-10deg);z-index:4}}
.seal span{{font:800 24px Bric;letter-spacing:.2em}} .seal b{{font:400 64px/1 Inst}}
.cards{{position:absolute;left:64px;right:64px;top:280px;bottom:150px;z-index:4;display:flex;flex-direction:column;justify-content:center;gap:54px}}
.card{{background:#FFFDF6;border-radius:24px;padding:48px 52px 54px;box-shadow:0 16px 34px rgba(60,35,15,.16);outline:3px dashed rgba(107,90,69,.28);outline-offset:-14px}}
.art{{font:italic 400 70px/1 Inst}}
.card h2{{font:400 74px/1.03 Inst;color:{INK};margin-top:16px}}
.card p{{font:600 44px/1.28 Bric;color:#4a3828;margin-top:20px}}
.fq{{position:absolute;left:66px;right:66px;top:300px;z-index:4}}
.fq .eb{{font:italic 400 64px Inst;color:{RED}}}
.fq h2{{font:400 132px/.92 Inst;margin-top:10px}} .fq h2 i{{color:{RED}}}
.fs{{font:600 44px/1.3 Bric;color:#4a3828;margin-top:30px;max-width:900px}}
.save{{position:absolute;left:66px;top:900px;z-index:4;background:{RED};color:#fff;font:700 40px Bric;padding:16px 38px;border-radius:44px;box-shadow:0 6px 14px rgba(80,20,10,.25)}}
.site{{position:absolute;left:66px;top:1030px;z-index:4;font:600 34px/1.4 Bric;color:{INK}}} .site b{{font:700 50px Bric}}
'''

if __name__ == '__main__':
    body = cover() + ''.join(law(k + 2, k) for k in range(len(ARTS) // 2)) + final()
    open('/home/claude/mappa/leggi.html', 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
    from playwright.sync_api import sync_playwright
    import os
    os.makedirs('/home/claude/mappa/decalogo', exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        pg.goto('file:///home/claude/mappa/leggi.html'); pg.wait_for_timeout(1500)
        for i, s in enumerate(pg.query_selector_all('section.pg')):
            s.screenshot(path=f'/home/claude/mappa/decalogo/slide {i + 1:02d}.jpg', type='jpeg', quality=92)
        b.close()
    print('ok', N)
