import pathlib
R="#ff3b30";Y="#ffd60a";GR="#8b95a1"
CSS=f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:'Inter';overflow:hidden;position:relative}}
.dark{{background:#000;color:#fff}}.light{{background:#fff;color:#111}}
.pad{{position:absolute;left:96px;right:96px}}
.who{{display:flex;align-items:center;gap:26px}}.who img{{width:116px;height:116px;border-radius:50%}}
.who .n{{font-weight:700;font-size:40px;letter-spacing:-.5px}}.who .h{{font-size:34px;color:{GR};margin-top:4px}}
.tag{{display:inline-block;background:{R};color:#fff;font-weight:800;font-size:30px;letter-spacing:1.5px;padding:12px 22px;border-radius:10px}}
.tagY{{background:{Y};color:#111}}
h1{{font-weight:800;letter-spacing:-2px;line-height:1.02}}
.t{{font-weight:800;font-size:72px;letter-spacing:-2px;line-height:1.04}}
.p{{font-size:38px;line-height:1.36}}
.src{{font-size:25px;color:{GR}}}
.num{{position:absolute;top:56px;right:96px;font-size:26px;color:#b0b6bd;font-weight:600}}
.foot{{position:absolute;bottom:56px;left:0;right:0;text-align:center;font-size:30px;color:{GR}}}
mark{{background:{Y};color:#111;padding:0 6px;border-radius:4px}}
.mes{{font-weight:800;font-size:200px;letter-spacing:-8px;line-height:.85}}
.card{{border-radius:22px;padding:34px 38px}}
.cl{{background:#eceef1}}.cd{{background:#1d1d1f}}
.big{{font-weight:800;font-size:120px;letter-spacing:-4px;line-height:1}}
"""
def page(cls,n,body):
    num=f'<div class="num">{n}/7</div>' if n>1 else ''
    foot='<div class="foot">@levicabrals</div>' if n>1 else ''
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{num}{body}{foot}</body></html>'
months="JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()

# 1 capa: barra de 2026 carregando
bar=''.join(f'<div style="flex:1;height:96px;border-radius:12px;background:{R if i<11 else "#2a2a2a"};display:flex;align-items:flex-end;justify-content:center;padding-bottom:12px;font-weight:800;font-size:17px;letter-spacing:1px;color:{"#fff" if i<11 else "#777"}">{m}</div>' for i,m in enumerate(months))
s1=f'''<div class="pad" style="top:140px"><div class="who"><img src="avatar.png"><div><div class="n">Levi Cabral</div><div class="h">@levicabrals</div></div></div></div>
<div class="pad" style="top:340px"><span class="tag">RETROSPECTIVA 2026</span></div>
<div class="pad" style="top:440px"><div style="display:flex;gap:8px">{bar}</div>
<div style="display:flex;justify-content:space-between;margin-top:18px;font-size:30px;color:{GR};font-weight:600"><span>2026 carregando...</span><span style="color:#fff;font-weight:800">99%</span></div></div>
<div class="pad" style="top:730px"><h1 style="font-size:92px">Ser empresário<br>no Brasil em 2026</h1>
<h1 style="font-size:132px;color:{R};margin-top:10px">foi assim:</h1></div>
<div class="pad" style="top:1140px;font-size:38px;line-height:1.35;color:#d0d4d9">Imposto novo, lei nova, data nova.<br><b style="color:#fff">E no fim, um pedido pra você</b> &rarr;</div>'''

def mes(cls,n,m,kick,title,body,src,extra=''):
    return page(cls,n,f'''<div class="pad" style="top:150px"><span class="tag {'tagY' if cls=='dark' else ''}">{kick}</span></div>
<div class="pad" style="top:250px"><div class="mes" style="color:{R}">{m}</div></div>
<div class="pad" style="top:470px"><div class="t">{title}</div></div>
<div class="pad" style="top:{extra or 710}px">{body}<div class="src" style="margin-top:26px">{src}</div></div>''')

s2=mes("light",2,"JAN","COMEÇOU ASSIM","Dividendo deixou de ser 100% isento.",
f'''<div class="card cl" style="display:flex;align-items:center;gap:34px"><div class="big" style="color:{R}">10%</div><div class="p" style="font-size:34px">de IR na fonte quando o mesmo sócio recebe <b>mais de R$ 50 mil no mês</b> da mesma empresa.</div></div>
<p class="p" style="margin-top:34px;color:#333">E do outro lado, quem ganha até <mark><b>R$ 5 mil</b></mark> ficou isento de IR. Os dois vieram na mesma lei.</p>''',"Lei 15.270/2025, em vigor desde 1º/01/2026")

s3=mes("dark",3,"OUT","UM RESPIRO","O MEI finalmente ganhou espaço.",
f'''<div style="display:flex;gap:18px;align-items:stretch">
<div class="card cd" style="flex:1"><div style="font-size:26px;color:{GR};font-weight:700;letter-spacing:1px">TETO HOJE</div><div class="big" style="font-size:84px;color:#777;text-decoration:line-through">81 mil</div></div>
<div class="card" style="flex:1;background:{Y};color:#111"><div style="font-size:26px;font-weight:700;letter-spacing:1px">TETO 2027</div><div class="big" style="font-size:84px">110 mil</div></div></div>
<p class="p" style="margin-top:34px;color:#d0d4d9">Até <b style="color:#fff">2 empregados</b> e perdão do INSS atrasado. <b style="color:#fff">Detalhe:</b> o teto novo ainda depende do Orçamento de 2027 ser sancionado.</p>''',"LC 238/2026, sancionada em 21/10/2026")

s4=mes("light",4,"NOV","A CONTA CHEGOU","Ajuste fiscal no colo da empresa.",
f'''<div style="display:flex;flex-direction:column;gap:18px">
<div class="card cl p" style="font-size:32px;padding:28px 34px"><b style="color:{R}">Lucro Presumido:</b> quem fatura acima de <b>R$ 5 milhões</b> paga mais IRPJ e CSLL sobre o que passar disso.</div>
<div class="card cl p" style="font-size:32px;padding:28px 34px"><b style="color:{R}">Benefício fiscal:</b> o corte nos incentivos federais dobrou, de 10% para <b>20%</b>.</div>
<div class="card cl p" style="font-size:32px;padding:28px 34px"><b style="color:{R}">Simples:</b> nota de serviço no padrão nacional virou obrigatória em 1º/11.</div></div>''',"LC 239/2026 (24/11) e Emissor Nacional da NFS-e",extra=630)

s5=mes("dark",5,"DEZ","1ª QUINZENA","Caiu a escala 6x1. E a LCI perdeu a isenção.",
f'''<div style="display:flex;flex-direction:column;gap:18px">
<div class="card cd" style="display:flex;align-items:center;gap:30px"><div class="big" style="font-size:96px;color:{Y}">42h</div><div class="p" style="font-size:33px;color:#d0d4d9">por semana e <b style="color:#fff">duas folgas</b>, sem reduzir salário. Valendo desde 16/12.</div></div>
<div class="card cd" style="display:flex;align-items:center;gap:30px"><div class="big" style="font-size:96px;color:{Y}">5%</div><div class="p" style="font-size:33px;color:#d0d4d9">de IR em <b style="color:#fff">LCI, LCA, CRI, CRA e FII</b> para quem aplicar a partir de 2027.</div></div></div>''',"EC 141/2026 e Lei 15.588/2026 (16/12)",extra=680)

# 6 reforma: dois "post-its"
s6=page("light",6,f'''<div class="pad" style="top:150px"><span class="tag">2ª QUINZENA</span></div>
<div class="pad" style="top:250px"><div class="mes" style="color:{R}">DEZ</div></div>
<div class="pad" style="top:470px"><div class="t">A reforma que ia, não ia, e foi pra março.</div></div>
<div class="pad" style="top:700px;display:flex;gap:26px">
<div class="card cl" style="flex:1;transform:rotate(-2deg)"><div style="font-weight:800;font-size:30px;color:{GR};letter-spacing:1px">18/12</div><div style="font-weight:800;font-size:46px;line-height:1.1;margin-top:10px">STF mantém janeiro, por 7 a 3.</div></div>
<div class="card" style="flex:1;background:{Y};transform:rotate(2deg)"><div style="font-weight:800;font-size:30px;letter-spacing:1px">21/12</div><div style="font-weight:800;font-size:46px;line-height:1.1;margin-top:10px">Acordo homologado: CBS só em 1º/03.</div></div></div>
<div class="pad" style="top:1040px"><p class="p" style="color:#333">Três dias. Duas datas. E o empresário no meio, refazendo o planejamento.</p><div class="src" style="margin-top:14px">STF (18/12) e decisão de Dias Toffoli (21/12), que ainda vai ao plenário</div></div>''')

opts=["Sobrevivi","Cansei","Cresci","Socorro"]
chips=''.join(f'<span style="font-weight:800;font-size:38px;padding:18px 28px;border-radius:999px;{"background:"+Y+";color:#111" if i==0 else "border:4px solid #333;color:#fff"}">{o}</span>' for i,o in enumerate(opts))
s7=page("dark",7,f'''<div class="pad" style="top:200px"><span class="tag">AGORA É COM VOCÊ</span></div>
<div class="pad" style="top:320px"><h1 style="font-size:96px">Resume o seu 2026</h1><h1 style="font-size:128px;color:{R};margin-top:6px">em uma<br>palavra.</h1></div>
<div class="pad" style="top:880px;display:flex;flex-wrap:wrap;gap:16px">{chips}</div>
<div class="pad" style="top:1100px"><p class="p" style="color:#d0d4d9">Comenta aqui embaixo. E me segue: <b style="color:#fff">2027 vai precisar de contador do lado.</b></p></div>''')

for i,h in enumerate([page("dark",1,s1),s2,s3,s4,s5,s6,s7],1):
    pathlib.Path(f"retro-{i}.html").write_text(h)
