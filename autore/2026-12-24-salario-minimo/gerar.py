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

# ---------- Autore News: salário mínimo 2027 ----------
row=lambda a,b,st="": f'<div style="display:flex;justify-content:space-between;font-size:32px;padding:16px 0;border-bottom:2px dashed #CFC8BA;{st}"><span>{a}</span><span style="font-weight:600">{b}</span></div>'
zig=lambda w: f'<svg width="{w}" height="26" viewBox="0 0 {w} 26" preserveAspectRatio="none" style="display:block"><path d="{"M0 0 " + " ".join(f"L{i*20+10} 24 L{i*20+20} 0" for i in range(w//20)) + " Z"}" fill="{C}"/></svg>'

# 1 capa
s1={"bg":'<div class="glow" style="width:950px;height:950px;right:-360px;top:60px"></div>',
"main":f'''<div style="display:flex;flex-direction:column;gap:6px;margin-top:20px">
<div style="position:relative;align-self:flex-start"><span class="sg" style="font-size:96px;color:#5A5650;letter-spacing:-2px">R$ 1.621</span>
<div style="position:absolute;left:-12px;right:-12px;top:52%;height:9px;background:{M};transform:rotate(-6deg);border-radius:4px"></div></div>
<div style="display:flex;align-items:center;gap:26px"><svg width="70" height="70" viewBox="0 0 70 70"><path d="M35 4v58M14 42l21 22 21-22" stroke="{G}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<span style="background:rgba(201,162,75,.14);color:{G};font-family:'Space Grotesk';font-weight:700;font-size:34px;padding:10px 20px;border-radius:999px">+ R$ 122 &middot; 7,53%</span></div>
<span class="sg g" style="font-size:190px;line-height:1;letter-spacing:-5px">R$ 1.743</span></div>
<div style="display:flex;flex-direction:column;gap:24px">
<span class="k">Decreto 13.219/2026 &middot; DOU 23/12</span>
<h1 class="h" style="font-size:84px">É oficial: o novo salário mínimo.</h1>
<p class="p m" style="font-size:34px">Vale a partir de 1º/01/2027. Veja o que muda na folha e no MEI.</p></div>'''}
f1='<span class="sg" style="font-size:52px;color:#F4F1EA">autore<span class="g">.</span></span><span>arraste para o lado &rarr;</span>'

# 2 numeros
stat=lambda lab,val,sub,big=False: f'''<div style="background:{G if big else "#181818"};color:{B if big else C};border:{"none" if big else "2px solid "+L};border-radius:26px;padding:{"40px 44px" if big else "30px 36px"};display:flex;justify-content:space-between;align-items:center;gap:20px">
<div style="display:flex;flex-direction:column;gap:6px"><span class="sg" style="font-size:30px;letter-spacing:2px;{"" if big else "color:"+M}">{lab}</span><span style="font-size:26px;{"font-weight:600" if big else "color:"+M}">{sub}</span></div>
<span class="sg" style="font-size:{"110px" if big else "76px"};letter-spacing:-2px;line-height:1;{"" if big else "color:"+G}">{val}</span></div>'''
s2={"main":f'''<div style="display:flex;flex-direction:column;gap:18px"><span class="num">01 &middot; OS NÚMEROS</span>
<h1 class="h" style="font-size:72px">Quanto vale <span class="g">em 2027.</span></h1></div>
<div style="display:flex;flex-direction:column;gap:22px">
{stat("MENSAL","R$ 1.743","a partir de 1º/01/2027",True)}
{stat("DIÁRIO","R$ 58,10","valor do dia")}
{stat("POR HORA","R$ 8,30","divisor 210")}</div>
<span class="src">Em 2026 o mínimo é R$ 1.621. O Orçamento previa R$ 1.741; o decreto fixou R$ 1.743.</span>'''}

# 3 folha (holerite)
s3={"bg":'<div class="glow" style="width:800px;height:800px;left:-300px;top:380px"></div>',
"main":f'''<div style="display:flex;flex-direction:column;gap:18px"><span class="num">02 &middot; SUA FOLHA</span>
<h1 class="h" style="font-size:70px">Já na folha de <span class="g">janeiro.</span></h1></div>
<div style="position:relative;align-self:center;width:780px;transform:rotate(-1.5deg)">
<div style="background:{C};color:{B};padding:38px 48px 30px;border-radius:14px 14px 0 0;box-shadow:0 40px 90px rgba(0,0,0,.6)">
<div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid {B};padding-bottom:14px;margin-bottom:6px"><span class="sg" style="font-size:36px">HOLERITE</span><span style="font-size:24px;font-weight:600">COMPETÊNCIA 01/2027</span></div>
{row("Salário base","R$ 1.743,00")}{row("Reajuste (era R$ 1.621,00)","+ R$ 122,00")}{row("FGTS 8% (empresa)","R$ 139,44")}<div style="height:96px"></div>
</div>{zig(780)}
<div style="position:absolute;right:-20px;bottom:-6px;transform:rotate(-6deg);border:7px solid {G};color:{G};border-radius:16px;padding:12px 24px;text-align:center;background:rgba(17,17,17,.9)">
<div class="sg" style="font-size:38px;letter-spacing:3px">PAGO EM FEV</div><div class="sg" style="font-size:26px;letter-spacing:2px">ATÉ O 5º DIA ÚTIL</div></div></div>
<div style="display:flex;flex-direction:column;gap:16px"><p class="p">Quem ganha o mínimo recebe o novo valor no salário de janeiro.</p>
<span class="src">No RJ, confira também o piso estadual e o da convenção da categoria: vale o maior.</span></div>'''}

# 4 MEI
das=lambda a,b,c: f'<div style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-top:2px solid {L}"><div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:32px;font-weight:600">{a}</span><span style="font-size:24px;color:{M}">{b}</span></div><span class="sg g" style="font-size:56px;letter-spacing:-1px">{c}</span></div>'
s4={"main":f'''<div style="display:flex;flex-direction:column;gap:18px"><span class="num">03 &middot; MEI</span>
<h1 class="h" style="font-size:72px">O DAS também <span class="g">sobe.</span></h1></div>
<div style="background:#181818;border:2px solid {L};border-radius:26px;padding:30px 40px">
<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:22px">
<div style="display:flex;flex-direction:column;gap:4px"><span class="sg" style="font-size:34px">INSS (5% do mínimo)</span><span style="font-size:24px;color:{M}">base de todo DAS-MEI</span></div>
<div style="display:flex;align-items:baseline;gap:16px"><span class="sg" style="font-size:36px;color:#5A5650;text-decoration:line-through">81,05</span><span class="sg" style="font-size:60px;color:{C}">R$ 87,15</span></div></div>
{das("Comércio ou indústria","+ R$ 1 de ICMS","R$ 88,15")}{das("Serviços","+ R$ 5 de ISS","R$ 92,15")}{das("Comércio e serviços","+ R$ 1 ICMS + R$ 5 ISS","R$ 93,15")}</div>
<div style="display:flex;flex-direction:column;gap:14px"><p class="p" style="font-size:34px">O novo valor começa no DAS de <b class="g">janeiro/2027</b>, que vence em fevereiro.</p>
<span class="src">O DAS de dezembro, pago em janeiro, ainda usa o mínimo de 2026.</span></div>'''}

# 5 hora 40h + CTA
s5={"bg":'<div class="glow" style="width:820px;height:820px;right:-300px;top:120px"></div>',
"main":f'''<div style="display:flex;flex-direction:column;gap:18px"><span class="num">04 &middot; FIQUE DE OLHO</span>
<h1 class="h" style="font-size:68px">A hora muda de novo <span class="g">em dezembro.</span></h1></div>
<div style="display:flex;align-items:stretch;justify-content:space-between;gap:20px">
<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;background:#181818;border:2px solid {L};border-radius:26px;padding:32px 34px"><span class="k" style="font-size:24px">Até 15/12/2027</span><div class="sg" style="font-size:84px;margin-top:8px">R$ 8,30</div><span style="font-size:26px;color:{M}">divisor 210 &middot; 42h</span></div>
<svg width="80" height="40" viewBox="0 0 80 40" style="align-self:center;flex:none"><path d="M2 20h66M52 4l18 16-18 16" stroke="{G}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;background:#181818;border:3px solid {G};border-radius:26px;padding:32px 34px;box-shadow:0 30px 80px rgba(201,162,75,.2)"><span class="k g" style="font-size:24px">A partir de 16/12/2027</span><div class="sg g" style="font-size:84px;margin-top:8px">R$ 8,72</div><span style="font-size:26px;color:{M}">divisor 200 &middot; 40h</span></div></div>
<p class="p" style="font-size:32px">Com a jornada de 40h, o salário do mês é o mesmo, mas a <b>hora</b> fica mais cara. Isso pesa em hora extra e em quem ganha por hora.</p>
<div style="background:{G};color:{B};border-radius:24px;padding:32px 40px;display:flex;justify-content:space-between;align-items:center;gap:20px">
<span class="sg" style="font-size:38px;line-height:1.15">Vai fechar a folha de janeiro?<br><span style="font-weight:500;font-size:28px">Fale com a Autore antes. Chama no direct.</span></span>
<svg width="70" height="90" viewBox="0 0 70 90"><path d="M6 6h58v78L35 64 6 84z" fill="{B}"/></svg></div>'''}
f5='<span>@autorecontabilidade</span><span>Fonte: Decreto 13.219/2026</span>'

for i,(s,f) in enumerate([(s1,f1),(s2,None),(s3,None),(s4,None),(s5,f5)],1):
    pathlib.Path(f"minimo-{i}.html").write_text(page(f"{i}/5",s,f))
