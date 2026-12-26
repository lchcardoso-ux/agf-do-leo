#!/usr/bin/env python3
"""Atualiza dados.js com preço, P/L, DY, proventos e desdobramentos. Usa só a biblioteca padrão do Python.
Uso: python atualizar.py            busca nos sites e grava dados.js
O GitHub roda este arquivo sozinho (ver .github/workflows/atualizar.yml)."""
import datetime, html, json, os, re, sys, time, urllib.parse, urllib.request
from html.parser import HTMLParser

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, 'dados.js')
FUND = 'https://www.fundamentus.com.br/'
DDM = 'https://www.dadosdemercado.com.br/acoes/%s/dividendos'
HOJE = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).date()


def baixar(url, cod='utf-8'):
    erro = None
    for tentativa in range(3):
        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/150.0 Safari/537.36',
                'Accept': 'text/html', 'Accept-Language': 'pt-BR,pt;q=0.9'})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode(cod, 'replace')
        except Exception as e:
            erro = e
            time.sleep(4 * (tentativa + 1))
    raise erro


class Tabelas(HTMLParser):
    """Lê todas as linhas de tabela como listas de textos."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.linhas, self.cel, self.fora = [], None, 0

    def handle_starttag(self, t, a):
        if t in ('script', 'style'):
            self.fora += 1
        elif t == 'tr':
            self.linhas.append([])
        elif t in ('td', 'th') and self.linhas:
            self.linhas[-1].append('')
            self.cel = True

    def handle_endtag(self, t):
        if t in ('script', 'style'):
            self.fora = max(0, self.fora - 1)
        elif t in ('td', 'th', 'tr'):
            self.cel = None

    def handle_data(self, d):
        if self.cel and not self.fora:
            self.linhas[-1][-1] += d


def linhas(h):
    p = Tabelas()
    p.feed(h)
    return [[re.sub(r'\s+', ' ', c).strip() for c in l] for l in p.linhas]


def num(s):
    s = re.sub(r'[*%\sR$]', '', s or '').replace('.', '').replace(',', '.')
    try:
        return float(s)
    except ValueError:
        return None


def iso(s):
    m = re.fullmatch(r'(\d\d)/(\d\d)/(\d{4})', s or '')
    return '-'.join(m.groups()[::-1]) if m else None


def ler_indicadores(h):
    v = {}
    for l in linhas(h):
        for a, b in zip(l, l[1:]):
            v.setdefault(a.lstrip('?').strip(), b)
    dy = num(v.get('Div. Yield'))
    return {'preco': num(v.get('Cotação')), 'pl': num(v.get('P/L')),
            'dy': None if dy is None else round(dy / 100, 5), 'data': iso(v.get('Data últ cot'))}


def ler_fundamentus(h):
    r = []
    for l in linhas(h):
        if len(l) >= 5 and iso(l[0]) and num(l[1]) is not None:
            t = 'J' if l[2].startswith('JRS') else 'D' if l[2].startswith('DIV') else 'R' if 'REST' in l[2] and 'CAP' in l[2] else None
            if t:
                r.append({'d': iso(l[0]), 't': t, 'v': num(l[1]) / (num(l[4]) or 1), **({'p': iso(l[3])} if iso(l[3]) else {})})
    return r


def ler_ddm(h):
    """Devolve proventos (já ajustados) e desdobramentos/bonificações [data, fator]."""
    ev, aj = [], []
    for l in linhas(h):
        if len(l) < 5 or not iso(l[0]):
            continue
        razao = re.fullmatch(r'(\d+):(\d+)', l[2])
        if razao:
            a, b = map(int, razao.groups())
            aj.append([iso(l[0]), 1 + a / b if l[1].startswith('Bonif') else b / a])
        else:
            t = {'JCP': 'J', 'Dividendo': 'D', 'Amortização': 'R'}.get(l[1])
            if t and num(l[2]) is not None:
                ev.append({'d': iso(l[0]), 't': t, 'v': num(l[2]), **({'p': iso(l[4])} if iso(l[4]) else {})})
    return ev, aj


def ajustar(evs, ajustes):
    for e in evs:
        for d, f in ajustes:
            if e['d'] <= d:
                e['v'] /= f
    return evs


def soma(evs, ano):
    return sum(e['v'] for e in evs if e['d'][:4] == str(ano))


def atualizar_acao(cod, base, reg, ano_fim, fim_novo, pagina):
    """Uma falha em qualquer fonte preserva o que já havia."""
    a, avisos = dict(reg or {}), []
    a.update({k: base[k] for k in ('nome', 'setor', 'ri', 'nota') if base.get(k)})
    a['ativa'] = bool(base.get('ativa'))
    data = None
    try:
        i = ler_indicadores(pagina('detalhes', cod))
        if not i['preco'] or i['pl'] is None or i['dy'] is None:
            raise ValueError('indicadores não encontrados na página')
        a.update(preco=i['preco'], pl=i['pl'], dy=i['dy'])
        data = i['data']
    except Exception as e:
        avisos.append(f'{cod}: indicadores mantidos ({e})')
    try:
        ddm, aj = ler_ddm(pagina('ddm', cod))
        aj = [x for x in aj if x[0] >= '2018-01-01']
        fun = ler_fundamentus(pagina('proventos', cod))
        if not fun and not ddm:
            raise ValueError('nenhum provento encontrado')
        ajustar(fun, aj)
        velhos = a.get('eventos') or []
        ja = {x[0] for x in a.get('ajustes', [])}
        ajustar(velhos, [x for x in aj if x[0] not in ja])
        corte = str(ano_fim) if velhos else '2017'
        chaves = {(e['d'], e['t']) for e in fun}
        novos = fun + [e for e in ddm if (e['d'], e['t']) not in chaves and (velhos or not fun or e['d'] > max(x['d'] for x in fun))]
        evs = [e for e in velhos if e['d'][:4] <= corte] + [e for e in novos if e['d'][:4] > corte]
        evs.sort(key=lambda e: e['d'], reverse=True)
        for e in evs:
            e['v'] = round(e['v'], 6)
        dif = [y for y in range(2018 if not velhos else fim_novo, fim_novo + 1)
               if abs(soma(evs, y) - soma(ddm, y)) > max(.012, .03 * soma(evs, y))]
        if not velhos:
            a['divergencia'] = dif
        elif fim_novo > ano_fim and dif:
            a['divergencia'] = sorted(set(a.get('divergencia', [])) | set(dif))
        a.update(eventos=evs, ajustes=aj)
    except Exception as e:
        avisos.append(f'{cod}: proventos mantidos ({e})')
    return a, data, avisos


# ---- classificação, igual à da página (usada só na mensagem automática) ----
def lin(x, p):
    if x <= p[0][0]:
        return p[0][1]
    for (a, b), (c, d) in zip(p, p[1:]):
        if x <= c:
            return b + (d - b) * (x - a) / (c - a)
    return p[-1][1]


def classificar(a, r, fim):
    ev = [e for e in a.get('eventos', []) if '2018' <= e['d'][:4] <= str(fim)]
    if not ev or a.get('preco') is None:
        return None
    n = fim - int(min(e['d'] for e in ev)[:4]) + 1
    med = sum(e['v'] for e in ev) / n
    pt, na = med / r, len({e['d'] for e in ev}) / n
    pa, jp = a['preco'] / pt, sum(e['v'] for e in ev if e['t'] == 'J') / n / med
    pl, dy = a['pl'], a['dy'] / r
    nota = (.4 * lin(pa, [(.6, 10), (.8, 9), (1, 7), (1.1, 5), (1.3, 2), (1.5, 0)]) + .25 * lin(dy, [(0, 0), (.5, 3), (.8, 5.5), (1, 8), (1.5, 10)])
            + .2 * (0 if pl <= 0 else lin(pl, [(0, 5), (4, 9), (6, 10), (10, 8), (15, 5), (20, 2), (25, 0)]))
            + .1 * lin(na, [(0, 0), (1, 4), (2, 7), (4, 9), (6, 10)]) + .05 * lin(jp, [(0, 10), (1, 6)]))
    trava = pa > 1 or dy < .8 or pl <= 0 or pl > 20
    q = int(nota * 10 + .5) / 10
    return pt, q, 'N' if q < 5.5 else 'C' if q >= 7.5 and not trava else 'M'


def mensagem(d):
    r, br = d['rent'], lambda x, k=2: f'{x:,.{k}f}'.replace(',', '_').replace('.', ',').replace('_', '.')
    g = {'C': [], 'M': [], 'N': []}
    for cod, a in d['acoes'].items():
        c = classificar(a, r, d['anoFim']) if a.get('ativa') else None
        if c:
            g[c[2]].append((-c[1], f"*{cod}* R$ {br(a['preco'])} | teto R$ {br(c[0])} | nota {br(c[1], 1)}"))
    t = f"*AGF do Leo* {HOJE:%d/%m/%Y}\nRentabilidade mínima: {br(r * 100, 1)}% a.a.\n"
    for k, tit in (('C', '🟢 COMPRAR'), ('M', '🟡 MONITORAR'), ('N', '🔴 NÃO COMPRAR')):
        t += f'\n{tit}\n' + ('\n'.join(x for _, x in sorted(g[k])) or 'Nenhuma') + '\n'
    return t


def pagina_web(tipo, cod):
    time.sleep(.8)
    if tipo == 'ddm':
        return baixar(DDM % cod.lower())
    return baixar(FUND + (f'detalhes.php?papel={cod}' if tipo == 'detalhes' else f'proventos.php?papel={cod}&tipo=2'), 'iso-8859-1')


def main(pagina=pagina_web):
    cart = json.load(open(os.path.join(AQUI, 'carteira.json'), encoding='utf-8'))
    ant = {'acoes': {}, 'anoFim': HOJE.year - 1}
    if os.path.exists(SAIDA):
        ant = json.loads(open(SAIDA, encoding='utf-8').read().split('=', 1)[1].rstrip().rstrip(';'))
    # O ano anterior entra na média a partir de 30 de abril.
    fechado = HOJE.year - 1 if (HOJE.month, HOJE.day) >= (4, 30) else HOJE.year - 2
    fim = ant['anoFim']
    novo = max(fim, fechado)
    acoes, datas, avisos = {}, [], []
    for base in cart['acoes']:
        cod = base['codigo'].upper()
        a, data, av = atualizar_acao(cod, base, ant['acoes'].get(cod), fim, novo, pagina)
        avisos += av
        if a.get('preco') is not None and a.get('eventos'):
            acoes[cod] = a
        if data:
            datas.append(data)
        print(cod, a.get('preco'), a.get('pl'), a.get('dy'), len(a.get('eventos', [])), a.get('divergencia', []), flush=True)
    print('\n'.join(avisos))
    if len(datas) < len(cart['acoes']) / 2:
        sys.exit('Menos da metade das ações foi lida: nada foi gravado. O site segue com os dados anteriores.')
    d = {'rent': cart.get('rentabilidadeMinima', 6) / 100, 'meta': cart.get('metaPorEmpresa', 1000), 'anoFim': novo,
         'indicadoresEm': max(datas), 'proventosEm': HOJE.isoformat(), 'avisos': avisos, 'acoes': acoes}
    with open(SAIDA, 'w', encoding='utf-8') as f:
        f.write('window.DADOS=' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + ';\n')
    url = os.environ.get('AVISO_URL', '')
    if url and HOJE.weekday() == 0:
        try:
            baixar(url.replace('{texto}', urllib.parse.quote(mensagem(d))))
            print('Mensagem semanal enviada.')
        except Exception as e:
            print('A mensagem semanal falhou:', type(e).__name__)


if __name__ == '__main__':
    main()
