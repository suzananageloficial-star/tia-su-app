import pathlib
D=pathlib.Path(__file__).parent
BG="radial-gradient(ellipse at 30% 20%,#fff7ee 0%,#fdeadb 60%,#f8dcc4 100%)"
SVG='''<svg class=w viewBox="0 0 60 60" preserveAspectRatio="none"><g fill="none" stroke="#e0a94f" stroke-width=".12" opacity=".55">
<path d="M38 0C48 8 56 6 60 14"/><path d="M42 0C51 10 57 9 60 17"/><path d="M45 0C53 11 58 11 60 20"/>
<path d="M0 46C9 42 17 54 27 60"/><path d="M0 50C8 47 14 56 20 60"/><path d="M60 40C53 47 47 54 41 60"/></g></svg>'''
CARD_CSS="""
.card{width:60mm;height:60mm;position:relative;overflow:hidden;background:%s;font-family:'Liberation Sans',sans-serif;color:#2a1a10}
.card svg.w{position:absolute;inset:0;width:60mm;height:60mm}
.frame{position:absolute;inset:2.2mm;border:.35mm solid #c8923a;border-radius:2.5mm}
.in{position:absolute;inset:2.2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:3mm}
.in img{width:36mm}
.line{width:22mm;height:.3mm;background:linear-gradient(90deg,transparent,#c8923a,transparent);margin:3mm 0 2.6mm}
.date{font-family:'Liberation Serif',serif;font-weight:700;font-size:4.2mm;letter-spacing:.2mm}
.hr{font-size:2.1mm;letter-spacing:.5mm;margin-top:.9mm;color:#7a5a3a}
.loc{font-family:'Liberation Serif',serif;font-weight:700;font-size:4.6mm;margin-top:2.6mm;color:#a86f12;line-height:1}
.addr{font-size:2.1mm;letter-spacing:.35mm;margin-top:.9mm;line-height:1.35}
"""%BG
CARD='''<div class=card>'''+SVG+'''<div class=frame></div><div class=in><img src="logo.png">
<div class=line></div><div class=date>05 | DEZEMBRO | 26</div><div class=hr>SÁBADO · 13H ÀS 19H</div>
<div class=loc>ASMC</div><div class=addr>CANOAS | RS<br>RUA NERCI PEREIRA FLORES, 179<br>SEDE SOCIAL</div></div></div>'''
# card único 6x6
(D/"card-sacola-6x6.html").write_text(f"""<!doctype html><meta charset=utf-8><style>@page{{size:60mm 60mm;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:60mm;height:60mm}}{CARD_CSS}</style>{CARD}""",encoding="utf-8")
# folha A4: 3 colunas x 4 linhas, cards encostados, marcas de corte nas margens
W,H=210,297;cols,rows,s=3,4,60
ox=(W-cols*s)/2; oy=(H-rows*s)/2
cells=''.join(f'<div style="position:absolute;left:{ox+c*s}mm;top:{oy+r*s}mm">{CARD}</div>' for r in range(rows) for c in range(cols))
marks=''
for c in range(cols+1):
    x=ox+c*s
    marks+=f'<i style="left:{x}mm;top:{oy-6}mm;width:0;height:4mm;border-left:.2mm solid #000"></i><i style="left:{x}mm;top:{oy+rows*s+2}mm;width:0;height:4mm;border-left:.2mm solid #000"></i>'
for r in range(rows+1):
    y=oy+r*s
    marks+=f'<i style="top:{y}mm;left:{ox-6}mm;height:0;width:4mm;border-top:.2mm solid #000"></i><i style="top:{y}mm;left:{ox+cols*s+2}mm;height:0;width:4mm;border-top:.2mm solid #000"></i>'
(D/"folha-A4-cards-sacola.html").write_text(f"""<!doctype html><meta charset=utf-8><style>@page{{size:A4;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:210mm;height:297mm;position:relative;background:#fff}}i{{position:absolute;display:block}}{CARD_CSS}</style>{cells}{marks}""",encoding="utf-8")
