#!/usr/bin/env python3
"""Conta questões por subtópico nas matérias específicas (regra do João, 13/12/2026).

Uso: python3 equipe/ferramentas/conta_subtopicos.py [conteudo.json]
Imprime cada subtópico de Conhecimentos do Cargo (Analista de RH e Técnico Parlamentar)
com a contagem atual, e marca os que estão abaixo de 30 (do mais vazio para o mais cheio).
"""
import json, sys, collections

CONC = 'Câmara de Cristalina — Analista de RH'
ESPECIFICAS = ('mmat_38', 'mTP')
META = 30

arq = sys.argv[1] if len(sys.argv) > 1 else 'conteudo.json'
d = json.load(open(arq, encoding='utf-8'))
tops, mats, cnt = {}, {}, collections.Counter()
for p in d:
    if (p.get('concurso') or {}).get('name') != CONC:
        continue
    for m in p.get('materias', []):
        mats[m['ref']] = m['name']
    for t in p.get('topicos', []):
        ex = tops.setdefault(t['ref'], dict(t, subtopicos=list(t.get('subtopicos', []))))
        refs = {s['ref'] for s in ex['subtopicos']}
        ex['subtopicos'] += [s for s in t.get('subtopicos', []) if s['ref'] not in refs]
    for q in p.get('questoes', []):
        cnt[(q.get('topicoRef'), q.get('subtopicoRef') or '')] += 1

abaixo = []
for mref in ESPECIFICAS:
    print(f'\n## {mats.get(mref, mref)}')
    for t in [t for t in tops.values() if t['materiaRef'] == mref]:
        print(f"  {t['ref']} · {t['nome']} (sem subtópico: {cnt[(t['ref'], '')]})")
        for s in t['subtopicos']:
            n = cnt[(t['ref'], s['ref'])]
            marca = '  <30' if n < META else ''
            print(f"     {s['ref']:16} {n:3}  {s['nome']}{marca}")
            if n < META:
                abaixo.append((n, mref, t['ref'], s['ref'], s['nome']))

abaixo.sort()
falta = sum(META - n for n, *_ in abaixo)
print(f'\nSubtópicos abaixo de {META}: {len(abaixo)} · faltam {falta} questões para todos chegarem a {META}')
for n, mref, tref, sref, nome in abaixo:
    print(f'  {n:3}  {mats.get(mref, mref)} · {tref} · {sref} · {nome}')
