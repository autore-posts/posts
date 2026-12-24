import pathlib
G="#C9A24B";C="#F4F1EA";B="#111111";M="#B8B2A7";L="#333333"
CSS=f"""@font-face{{font-family:'Space Grotesk';src:url('SpaceGrotesk.ttf') format('truetype');font-weight:300 700}}
*{{box-sizing:border-box}}body{{margin:0;background:{B}}}
.f{{width:1080px;height:1350px;padding:88px 96px;background:{B};color:{C};font-family:'Inter',sans-serif;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.tag{{background:{G};color:{B};font-family:'Space Grotesk';font-weight:700;font-size:28px;letter-spacing:3px;padding:12px 22px;border-radius:6px}}
.n{{font-size:28px;color:{M};font-weight:600}}
.foot{{display:flex;justify-content:space-between;align-items:center;font-size:28px;color:{M}}}
.sg{{font-family:'Space Grotesk';font-weight:700}}
.k{{font-family:'Space Grotesk';font-weight:600;font-size:30px;letter-spacing:2px;color:{M};text-transform:uppercase}}
.h{{font-family:'Space Grotesk';font-weight:700;font-size:80px;line-height:1.02;letter-spacing:-1.5px;margin:0}}
.g{{color:{G}}}.m{{color:{M}}}
.p{{font-size:38px;line-height:1.38;margin:0}}
.src{{font-size:24px;color:{M}}}
.num{{font-family:'Space Grotesk';font-weight:700;color:{G};font-size:34px;letter-spacing:2px}}
.glow{{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(201,162,75,.16),rgba(201,162,75,0) 65%);pointer-events:none}}
"""
def page(n,body,foot=None):
    foot=foot or '<span>@autorecontabilidade</span><span>arraste &rarr;</span>'
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="f">{body["bg"] if "bg" in body else ""}<div class="top"><span class="tag">AUTORE NEWS</span><span class="n">{n}</span></div>{body["main"]}<div class="foot">{foot}</div></div></body></html>'

def tile(mes,dia,on):
    bd=G if on else "#2A2A2A"; hd=G if on else "#3A3A3A"; tx=B if on else M; num=C if on else "#5A5650"
    strike='' if on else f'<div style="position:absolute;left:-14px;right:-14px;top:50%;height:8px;background:{M};transform:rotate(-18deg);border-radius:4px;opacity:.9"></div>'
    return f'''<div style="position:relative;width:250px;border-radius:22px;overflow:visible;{'box-shadow:0 30px 80px rgba(201,162,75,.25)' if on else ''}">
<div style="background:{hd};color:{tx};text-align:center;font-family:'Space Grotesk';font-weight:700;font-size:40px;letter-spacing:6px;padding:16px 0;border-radius:22px 22px 0 0">{mes}</div>
<div style="background:#1B1B1B;border:3px solid {bd};border-top:none;border-radius:0 0 22px 22px;text-align:center;font-family:'Space Grotesk';font-weight:700;font-size:150px;line-height:1;padding:26px 0 30px;color:{num}">{dia}</div>{strike}</div>'''

# 1 capa
s1={"bg":'<div class="glow" style="width:900px;height:900px;right:-330px;top:120px"></div>',
"main":f'''<div style="display:flex;align-items:center;gap:34px;margin-top:10px">{tile("JAN","01",False)}
<svg width="90" height="40" viewBox="0 0 90 40"><path d="M2 20h76M62 4l18 16-18 16" stroke="{G}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>{tile("MAR","01",True)}</div>
<div style="display:flex;flex-direction:column;gap:26px">
<span class="k">Comunicado Receita/CGIBS &middot; 23/12/2026</span>
<h1 class="h" style="font-size:96px">Reforma adiada.</h1>
<h2 class="h" style="font-size:66px;line-height:1.08;color:{C}">E agora, o que a sua empresa do <span class="g">Simples</span> faz?</h2>
<p class="p m" style="font-size:34px">4 respostas rápidas: nota, guia, prazos e híbrido.</p></div>'''}
f1='<span class="sg" style="font-size:52px;color:#F4F1EA">autore<span class="g">.</span></span><span>arraste para o lado &rarr;</span>'

# 2 nota
row=lambda a,b,st="": f'<div style="display:flex;justify-content:space-between;font-size:30px;padding:14px 0;border-bottom:2px dashed #CFC8BA;{st}"><span>{a}</span><span style="font-weight:600">{b}</span></div>'
s2={"main":f'''<div style="display:flex;flex-direction:column;gap:18px"><span class="num">01 &middot; NOTA FISCAL</span>
<h1 class="h" style="font-size:72px">Pode emitir <span class="g">como hoje.</span></h1></div>
<div style="position:relative;align-self:center;width:760px;transform:rotate(-2deg)">
<div style="background:{C};color:{B};padding:40px 48px 34px;border-radius:14px 14px 0 0;box-shadow:0 40px 90px rgba(0,0,0,.6)">
<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid {B};padding-bottom:14px;margin-bottom:6px"><span class="sg" style="font-size:36px">NOTA FISCAL</span><span style="font-size:24px;font-weight:600">SIMPLES NACIONAL</span></div>
{row("Serviço prestado","R$ 1.000,00")}{row("Tributos do Simples","no DAS")}{row("CBS","&mdash;","color:#8A8478")}{row("IBS","&mdash;","color:#8A8478;border-bottom:none")}
</div>
<svg width="760" height="26" viewBox="0 0 760 26" preserveAspectRatio="none" style="display:block"><path d="{"M0 0 " + " ".join(f"L{i*20+10} 24 L{i*20+20} 0" for i in range(38)) + " Z"}" fill="{C}"/></svg>
<div style="position:absolute;right:-26px;top:262px;transform:rotate(-10deg);border:7px solid {G};color:{G};border-radius:16px;padding:14px 26px;text-align:center;background:rgba(17,17,17,.88)">
<div class="sg" style="font-size:44px;letter-spacing:3px">DISPENSADO</div><div class="sg" style="font-size:30px;letter-spacing:2px">ATÉ 28/02/2027</div></div></div>
<div style="display:flex;flex-direction:column;gap:16px"><p class="p">No Simples <b>&ldquo;puro&rdquo;</b>, não precisa destacar <b class="g">CBS e IBS</b> na nota até 28/02.</p>
<span class="src">Fora do Simples, o destaque segue como teste, sem pagar. Fonte: comunicado conjunto Receita/CGIBS, 23/12/2026.</span></div>'''}

# 3 guia
chip=lambda t,on=False: f'<span style="font-family:Space Grotesk;font-weight:700;font-size:34px;padding:16px 28px;border-radius:999px;{"background:"+G+";color:"+B if on else "border:3px solid "+L+";color:"+C}">{t}</span>'
s3={"bg":'<div class="glow" style="width:800px;height:800px;left:-260px;top:300px"></div>',
"main":f'''<div style="display:flex;flex-direction:column;gap:18px"><span class="num">02 &middot; A GUIA</span>
<h1 class="h" style="font-size:72px">Janeiro e fevereiro: <span class="g">tudo no DAS.</span></h1></div>
<div style="display:flex;align-items:center;gap:30px">
<div style="display:flex;flex-direction:column;gap:18px">{chip("JAN")}{chip("FEV")}</div>
<svg width="120" height="60" viewBox="0 0 120 60"><path d="M4 30h100M86 10l22 20-22 20" stroke="{G}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div style="flex:1;background:{G};color:{B};border-radius:28px;padding:40px 44px"><div class="sg" style="font-size:120px;line-height:.9;letter-spacing:-2px">DAS</div><div style="font-size:30px;font-weight:600;margin-top:14px">guia única, como sempre</div></div></div>
<div style="border-top:2px solid {L};padding-top:36px;display:flex;flex-direction:column;gap:14px">
<span class="sg g" style="font-size:44px">A novidade de 2027: competência</span>
<p class="p">O Simples deixa o regime de caixa. A receita conta pela <b>emissão da nota</b>, não pelo recebimento.</p>
<span class="src">Res. CGSN 196/2026</span></div>'''}

# 4 calendario jan 2027 (1/1 = sexta)
cells=['']*5+[str(d) for d in range(1,32)]
while len(cells)%7: cells.append('')
def cell(d):
    if not d: return '<div></div>'
    i=int(d); st="font-size:30px;height:60px;display:flex;align-items:center;justify-content:center;font-weight:600;"
    if i==20: return f'<div style="{st}"><span style="width:62px;height:62px;border-radius:50%;background:{G};color:{B};display:flex;align-items:center;justify-content:center;font-family:Space Grotesk;font-weight:700;font-size:32px;box-shadow:0 0 0 8px rgba(201,162,75,.2)">20</span></div>'
    rng=4<=i<=29
    return f'<div style="{st}color:{C if rng else "#6A665E"};{"border-bottom:4px solid #6B5A2E" if rng else ""}">{d}</div>'
cal=''.join(cell(d) for d in cells)
s4={"main":f'''<div style="display:flex;flex-direction:column;gap:18px"><span class="num">03 &middot; PRAZOS</span>
<h1 class="h" style="font-size:72px">Marque o dia <span class="g">20/01.</span></h1></div>
<div style="background:#181818;border:2px solid {L};border-radius:26px;padding:24px 36px 20px">
<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:12px"><span class="sg" style="font-size:40px">Janeiro 2027</span><span style="font-size:24px;color:{M}"><span style="display:inline-block;width:34px;height:4px;background:#6B5A2E;vertical-align:middle;margin-right:10px"></span>04 a 29: opção Simples/Simei</span></div>
<div style="display:grid;grid-template-columns:repeat(7,1fr);font-size:22px;color:{M};font-weight:700;letter-spacing:2px;text-align:center;padding:6px 0 8px">{"".join(f"<div>{x}</div>" for x in ["DOM","SEG","TER","QUA","QUI","SEX","SÁB"])}</div>
<div style="display:grid;grid-template-columns:repeat(7,1fr);row-gap:4px">{cal}</div></div>
<div style="display:flex;flex-direction:column;gap:20px">
<div style="display:flex;gap:22px;align-items:baseline"><span class="sg g" style="font-size:36px;min-width:96px">20/01</span><p class="p" style="font-size:32px">DAS de dezembro, com o saldo do regime de caixa.</p></div>
<div style="display:flex;gap:22px;align-items:baseline"><span class="sg g" style="font-size:36px;min-width:96px">20/01</span><p class="p" style="font-size:32px">PGDAS-D: receita de dez/2026 em &ldquo;Receitas Anteriores à Opção&rdquo; (quem entra no Simples em 2027).</p></div></div>'''}

# 5 hibrido
lock=f'''<svg width="210" height="250" viewBox="0 0 210 250"><path d="M50 110V75a55 55 0 0 1 110 0v35" stroke="{G}" stroke-width="20" fill="none" stroke-linecap="round"/><rect x="15" y="105" width="180" height="140" rx="26" fill="{G}"/><circle cx="105" cy="165" r="20" fill="{B}"/><rect x="96" y="170" width="18" height="44" rx="8" fill="{B}"/></svg>'''
it=lambda a,b: f'<div style="display:flex;flex-direction:column;gap:6px;padding:24px 0;border-top:2px solid {L}"><span class="sg g" style="font-size:38px">{a}</span><span class="p" style="font-size:32px">{b}</span></div>'
s5={"bg":'<div class="glow" style="width:820px;height:820px;right:-300px;top:40px"></div>',
"main":f'''<div style="display:flex;justify-content:space-between;align-items:center;gap:30px">
<div style="display:flex;flex-direction:column;gap:18px"><span class="num">04 &middot; SIMPLES HÍBRIDO</span><h1 class="h" style="font-size:70px">Optou por pagar CBS/IBS <span class="g">fora do DAS?</span></h1></div>{lock}</div>
<div>{it("Não dá para desistir agora","O prazo acabou em 20/12. A próxima janela é em março de 2027.")}{it("Janeiro e fevereiro","Ainda sem orientação oficial para esse grupo.")}</div>
<div style="background:{G};color:{B};border-radius:24px;padding:34px 40px;display:flex;justify-content:space-between;align-items:center;gap:20px">
<span class="sg" style="font-size:40px;line-height:1.15">A Autore avisa assim que sair.<br><span style="font-weight:500;font-size:30px">Salve e mande para o sócio.</span></span>
<svg width="70" height="90" viewBox="0 0 70 90"><path d="M6 6h58v78L35 64 6 84z" fill="{B}"/></svg></div>'''}
f5='<span>@autorecontabilidade</span><span>Fonte: Receita/CGIBS, 23/12/2026</span>'

for i,(s,f) in enumerate([(s1,f1),(s2,None),(s3,None),(s4,None),(s5,f5)],1):
    pathlib.Path(f"simples-{i}.html").write_text(page(f"{i}/5",s,f))
