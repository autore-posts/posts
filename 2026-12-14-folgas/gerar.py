D=['SEG','TER','QUA','QUI','SEX','SÁB','DOM']
def week(off, light=True, offcls='folga'):
    out='<div class="week">'
    for i,d in enumerate(D):
        if i in off: out+=f'<div class="d {offcls}"><div class="l">{d}</div><div class="s">FOLGA</div></div>'
        else: out+=f'<div class="d {"trabL" if light else "trab"}"><div class="l">{d}</div><div class="s">8h24</div></div>'
    return out+'</div>'
def page(cls,body,n=None):
    num=f'<div class="num">{n}/7</div>' if n else ''
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body class="{cls}">{num}{body}</body></html>'
S={}
# 1 CAPA
cal='<div class="week">'+''.join(f'<div class="d {"folgaR" if i<6 else "off"}"><div class="l">{d}</div><div class="s">{"TRABALHA" if i<6 else "FOLGA"}</div></div>' for i,d in enumerate(D))+'</div>'
S[1]=page('dark',f'''
<div class="pad" style="top:140px"><div class="who"><img src="avatar.png"><div><div class="n">Levi Cabral</div><div class="h">@levicabrals</div></div></div></div>
<div class="pad" style="top:330px"><span class="tag">A PARTIR DE QUARTA, 16/12</span></div>
<div class="pad" style="top:430px;opacity:.85">{cal}</div>
<div class="pad" style="top:520px;height:6px;background:#fff;transform:rotate(-5deg);border-radius:3px;opacity:.95"></div>
<div class="pad" style="top:680px"><h1 style="font-size:84px">Essa escala acaba.</h1>
<h1 style="font-size:140px;color:#ff3b30;margin-top:6px">Qual vai ser<br>a sua?</h1></div>
<div class="pad" style="top:1110px;font-size:38px;line-height:1.35;color:#d0d4d9">4 modelos prontos de escala + <b style="color:#fff">a regra do domingo que quase ninguém conhece</b> →</div>
''')
S[2]=page('light',f'''
<div class="pad" style="top:330px"><div class="k">EC 141/2026</div><div class="t">O que muda em 16 de dezembro</div></div>
<div class="pad p" style="top:560px">
<p style="margin-bottom:28px">🟡 No máximo <b>42 horas</b> por semana (eram 44)</p>
<p style="margin-bottom:28px">🟡 <b>2 folgas remuneradas</b> por semana</p>
<p style="margin-bottom:28px">🟡 Uma delas, de preferência, no <b>domingo</b></p>
<p style="margin-bottom:28px">🟡 <b>Sem redução</b> de salário</p>
<p>⏳ 40 horas só em <b>dezembro de 2027</b></p></div>
<div class="foot">@levicabrals</div>''',2)
S[3]=page('light',f'''
<div class="pad" style="top:300px"><div class="k">MODELO 1 · ESCRITÓRIO E INDÚSTRIA</div><div class="t">Segunda a sexta.<br>Folga sábado e domingo.</div></div>
<div class="pad" style="top:640px">{week([5,6])}</div>
<div class="pad p" style="top:860px"><b>08:00 às 17:24</b>, com 1h de almoço<br>5 dias × 8h24 = <mark><b>42h</b></mark> ✅</div>
<div class="foot">@levicabrals</div>''',3)
S[4]=page('light',f'''
<div class="pad" style="top:300px"><div class="k">MODELO 2 · COMÉRCIO QUE ABRE SÁBADO</div><div class="t">Terça a sábado.<br>Folga domingo e segunda.</div></div>
<div class="pad" style="top:640px">{week([0,6])}</div>
<div class="pad p" style="top:860px"><b>09:00 às 18:24</b>, com 1h de almoço<br>5 dias × 8h24 = <mark><b>42h</b></mark> ✅</div>
<div class="foot">@levicabrals</div>''',4)
def tab(rows,weeks):
    h='<table><tr><th></th>'+''.join(f'<th>SEMANA {i+1}</th>' for i in range(weeks))+'</tr>'
    for p,cells in rows:
        h+=f'<tr><td class="p0">{p}</td>'+''.join(f'<td class="c">{c}</td>' for c in cells)+'</tr>'
    return h+'</table>'
dom='<b>DOM</b>'
S[5]=page('light',f'''
<div class="pad" style="top:230px"><div class="k">MODELO 3 · LOJA ABERTA TODO DIA</div><div class="t">3 funcionários,<br>revezamento de 3 semanas</div></div>
<div class="pad" style="top:540px;left:86px;right:86px">{tab([('A',[f'qua + {dom}','seg + qua','seg + qua']),('B',['seg + qui',f'qui + {dom}','ter + qui']),('C',['ter + sex','ter + sex',f'sex + {dom}'])],3)}</div>
<div class="pad p" style="top:950px;font-size:34px">Dias de folga de cada um. Todo mundo trabalha 5 dias (42h), nunca mais de 6 dias seguidos, e <b>sempre tem gente na loja</b>.</div>
<div class="foot">@levicabrals</div>''',5)
S[6]=page('light',f'''
<div class="pad" style="top:190px"><div class="k">A REGRA DO DOMINGO</div><div class="t">Trabalha no comércio aos domingos?</div></div>
<div class="pad p" style="top:430px;font-size:36px">A folga tem que cair no domingo pelo menos <mark><b>1 vez a cada 3 semanas</b></mark>.<br><span class="src">Lei 10.101/2000, art. 6º</span></div>
<div class="pad p" style="top:630px;font-size:36px">Para <b>mulheres</b>, o revezamento é <mark><b>a cada 2 semanas</b></mark>.<br><span class="src">CLT, art. 386</span></div>
<div class="pad" style="top:830px;left:86px;right:86px"><div class="k" style="margin-left:10px;margin-bottom:0">MODELO 4 · EQUIPE DE 2</div>{tab([('A',[f'{dom} + qua','seg + qui']),('B',['seg + qui',f'{dom} + qua'])],2)}</div>
<div class="foot">@levicabrals</div>''',6)
S[7]=page('dark',f'''
<div class="pad" style="top:200px"><div class="k" style="color:#ff3b30">CUIDADO</div><div class="t" style="color:#fff">Isso pega muita empresa</div></div>
<div class="pad" style="top:440px;font-size:36px;line-height:1.38;color:#e4e6ea">
<p style="margin-bottom:30px">❌ <b>Seg a sex + meio período no sábado:</b> acabou, a não ser com acordo coletivo.</p>
<p style="margin-bottom:30px">⚠️ <b>12x36:</b> só com acordo por escrito. Mês com 16 plantões passa das 42h.</p>
<p style="margin-bottom:30px">⚠️ Os <b>24 minutos</b> além das 8h <b>não são hora extra</b> até dez/2027 (regra provisória do STF).</p>
<p style="color:#8b95a1;font-size:30px">O STF julga essas regras até terça (15/12). Se mudar algo, eu posto aqui.</p></div>
<div class="pad" style="top:1110px"><span class="tag" style="font-size:34px">SALVA E MANDA PRO SEU CHEFE 😅</span></div>
<div class="foot" style="color:#8b95a1">@levicabrals</div>''',7)
for k,v in S.items(): open(f'slide-{k}.html','w').write(v)
