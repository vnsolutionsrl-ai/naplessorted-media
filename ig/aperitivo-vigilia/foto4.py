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


C = {
    'napoli-chiaia-vomero': dict(name='Chiaia, Posillipo<br><i>e Vomero</i>', fs=104, short='Chiaia, Posillipo e Vomero', sub='Dal lungomare alla collina',
                                 bg=E + 'big_1567202450477-a007e5fa7c8f.jpg', bgpos='30% 70%', q='Dove vuoi brindare il&nbsp;24?',
                                 venues=pick('chiaia', 'Chiaia e Posillipo') + pick('vomero', 'Vomero')),
    'napoli-centro-qs': dict(name='Centro storico<br><i>e Quartieri Spagnoli</i>', short='Centro storico e Quartieri Spagnoli', sub='Si brinda nel cuore di Napoli', fs=88,
                             bg=E + 'big_1652731527727-482230226cb3.jpg', bgpos='50% 60%', q='Dove vuoi brindare il&nbsp;24?',
                             venues=pick('centro', 'Centro storico') + pick('qs', 'Quartieri Spagnoli e Toledo')),
    'nola': dict(name='Nola<br><i>e dintorni</i>', fs=130, short='Nola e dintorni', sub='Il Nolano brinda forte',
                 bg=E + 'big_1762883469122-c15463bbce28.jpg', bgpos='50% 40%', q='Dove vuoi brindare il&nbsp;24?',
                 venues=pick('nola')),
    'fuori-porta': dict(name='Fuori<br><i>porta</i>', fs=130, short='Fuori porta', sub='Dal mare all’Irpinia',
                        bg=E + 'big_1647167444783-8026946a7de1.jpg', bgpos='50% 50%', q='Dove vuoi brindare il&nbsp;24?',
                        venues=pick('pozzuoli', 'Pozzuoli e Campi Flegrei') + pick('cava', 'Vietri sul Mare') + pick('avellino', 'Avellino')),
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
        if k == 'nola':
            z['venues'] = sorted(z['venues'], key=lambda v: (0 if v.get('town', '').startswith('Nola') else 1, v['name'].lower()))
        elif k == 'fuori-porta':
            rk = {'Pozzuoli e Campi Flegrei': 0, 'Vietri sul Mare': 1, 'Avellino': 2}
            z['venues'] = sorted(z['venues'], key=lambda v: rk[v['zs']])
        else:
            z['venues'] = sorted(z['venues'], key=lambda v: (v['zs'], v['name'].lower()))
        print(k, build(z, f'/home/claude/mappa/z12/{k}.html'), [v['name'] for v in z['venues']])
