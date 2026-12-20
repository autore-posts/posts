import re,sys,pathlib
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2])
files=[("Main.dc.html","adiamento-1"),("S02-fato.dc.html","adiamento-2"),("S03-homologar.dc.html","adiamento-3"),("S04-atencao.dc.html","adiamento-4"),("P1-amanha.dc.html","adiamento-5")]
ff="@font-face{font-family:'Space Grotesk';src:url('SpaceGrotesk.ttf') format('truetype');font-weight:300 700}"
for f,n in files:
    h=(src/f).read_text()
    h=h.replace('<script src="./support.js"></script>','')
    h=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>','',h)
    h=re.sub(r'<script type="text/x-dc".*?</script>','',h,flags=re.S)
    h=h.replace('{{accent}}','#C9A24B').replace('body{margin:0}','body{margin:0}'+ff)
    assert '{{' not in h
    (out/f"{n}.html").write_text(h)
