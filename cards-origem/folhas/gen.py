import pathlib,glob
D=pathlib.Path(__file__).parent; R=D.parent
cards=sorted(p.name for p in R.glob('[0-9]*.png'))
cols,rows,w,h=3,3,90,60; per=cols*rows
W,H=297,210; ox=(W-cols*w)/2; oy=(H-rows*h)/2
pages=[]
for i in range(0,len(cards),per):
    chunk=cards[i:i+per]; out=''
    for k,f in enumerate(chunk):
        r,c=divmod(k,cols)
        out+=f'<img src="../{f}" style="left:{ox+c*w}mm;top:{oy+r*h}mm">'
    for c in range(cols+1):
        x=ox+c*w
        out+=f'<i style="left:{x}mm;top:{oy-7}mm;width:0;height:4mm;border-left:.2mm solid #000"></i><i style="left:{x}mm;top:{oy+rows*h+3}mm;width:0;height:4mm;border-left:.2mm solid #000"></i>'
    for r in range(rows+1):
        y=oy+r*h
        out+=f'<i style="top:{y}mm;left:{ox-7}mm;height:0;width:4mm;border-top:.2mm solid #000"></i><i style="top:{y}mm;left:{ox+cols*w+3}mm;height:0;width:4mm;border-top:.2mm solid #000"></i>'
    pages.append(f'<section>{out}</section>')
html=f"""<!doctype html><meta charset=utf-8><style>@page{{size:297mm 210mm;margin:0}}*{{margin:0;padding:0}}
section{{position:relative;width:297mm;height:210mm;page-break-after:always;overflow:hidden}}
img{{position:absolute;width:90mm;height:60mm;display:block}}i{{position:absolute;display:block}}</style>{''.join(pages)}"""
(D/'folhas.html').write_text(html,encoding='utf-8')
print(len(cards),'cards',len(pages),'paginas')
