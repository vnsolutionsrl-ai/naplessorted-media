"""Caroselli per foto ottenute: solo i locali con foto, raggruppati."""
import sys
sys.path.insert(0, '/home/claude/mappa')
import zone12 as Zm
from zone12 import Z, CSS, cover, vphoto, final, P, V
E = 'file:///home/claude/foto/enh3/'

# usa l'etichetta di zona del singolo locale
_vphoto = vphoto


def vp(v, z, i, n):
    zz = dict(z); zz['short'] = v.get('zs', z['short'])
    return _vphoto(v, zz, i, n)


def pick(key, zs=None):
    out = []
    for v in Z[key]['venues']:
        if v.get('foto'):
            v = dict(v); v['zs'] = zs or Z[key]['short']
            img, pos = v['foto']; v['foto'] = (E + img.split('/')[-1], pos); v.pop('fit', None); v.pop('bgc', None)
            out.append(v)
    return out


Q = 'Dove vuoi brindare il&nbsp;24?'
C = {
    '1-chiaia-posillipo-pozzuoli': dict(name='Chiaia, Posillipo<br><i>e Pozzuoli</i>', fs=104, short='Chiaia, Posillipo e Pozzuoli', sub='Dal lungomare ai Campi Flegrei',
                               bg=E + 'big_1567202450477-a007e5fa7c8f.jpg', bgpos='30% 70%', q=Q,
                               venues=pick('chiaia', 'Chiaia e Posillipo') + pick('pozzuoli', 'Pozzuoli')),
    '2-vomero': dict(name='Vomero', fs=150, short='Vomero', sub='Un brindisi di qualità',
                     bg=E + 'big_vomero_elmo.jpg', bgpos='50% 100%', q=Q, venues=pick('vomero', 'Vomero')),
    '3-centro-storico': dict(name='Centro<br><i>storico</i>', fs=130, short='Centro storico', sub='L’aperitivo autentico',
                             bg=E + 'big_1652731294937-742b3487354b.jpg', bgpos='50% 55%', q=Q, venues=pick('centro', 'Centro storico')),
    '4-quartieri-spagnoli': dict(name='Quartieri Spagnoli<br><i>e Toledo</i>', fs=96, short='Quartieri Spagnoli e Toledo', sub='Si brinda nel cuore di Napoli',
                                 bg=E + 'big_1652731527727-482230226cb3.jpg', bgpos='50% 60%', q=Q, venues=pick('qs', 'Quartieri Spagnoli e Toledo')),
    '5-nola': dict(name='Nola<br><i>e dintorni</i>', fs=130, short='Nola e dintorni', sub='Il Nolano brinda forte',
                   bg='file:///home/claude/foto/big_nola_duomo.jpg', bgpos='50% 30%', credit='Foto: Giuseppe Guida, CC BY-SA 4.0', q=Q, venues=pick('nola')),
    '6-caserta-aversa': dict(name='Caserta<br><i>e Aversa</i>', fs=130, short='Caserta e Aversa', sub='Dalla Reggia alla terra della mozzarella',
                             bg=E + 'big_1767460775240-59eeeaaaf56e.jpg', bgpos='50% 40%', q=Q, venues=pick('caserta', 'Caserta') + pick('aversa', 'Aversa')),
    '7-salerno-vietri-avellino': dict(name='Castellammare, Salerno,<br><i>Vietri e Avellino</i>', fs=84, short='Castellammare, Salerno, Vietri e Avellino', sub='Dalla Costiera all’Irpinia',
                                      bg=E + 'big_1647167444783-8026946a7de1.jpg', bgpos='50% 50%', q=Q,
                                      venues=[dict(name='Lungomare Restaurant', h='lungomarerestaurant', town='Castellammare di Stabia', foto=(E + '10-castellammare_lungomarerestaurant.jpg', '50% 45%'), zs='Castellammare di Stabia')] + pick('salerno', 'Salerno') + pick('cava', 'Vietri sul Mare') + pick('avellino', 'Avellino')),
}


def build(z, out):
    vs = z['venues']; n = len(vs) + 2
    body = cover(z, len(vs))
    for j, v in enumerate(vs):
        body += vp(v, z, j + 2, n)
    body += final(z, n, n)
    open(out, 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
    return n


if __name__ == '__main__':
    for k, z in C.items():
        if k == '5-nola':
            ordine = ['donguidoristorante', 'yuriexperience', 'kadaveofficial', 'labotterianola', 'otoro_ishi_nola']
            z['venues'] = sorted(z['venues'], key=lambda v: ordine.index(v['h']) if v['h'] in ordine else 99)
        elif k in ('1-chiaia-posillipo-pozzuoli', '6-caserta-aversa', '7-salerno-vietri-avellino'):
            pass  # ordine geografico già dato da pick()
        else:
            z['venues'] = sorted(z['venues'], key=lambda v: (v['zs'], v['name'].lower()))
        print(k, build(z, f'/home/claude/mappa/z9/{k}.html'), [v['name'] for v in z['venues']])
