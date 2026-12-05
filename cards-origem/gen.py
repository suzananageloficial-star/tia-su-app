import asyncio, pathlib
D=pathlib.Path(__file__).parent
cards=[
 dict(f="01-suzana-nagel",who="Suzana Nagel",sub="Controle Sob Medida",
  prize="1 Configuração do Claude para o seu negócio",
  desc="Torne o seu trabalho mais leve.",extra="WhatsApp 51 99824-4952 · @suzananagel.oficial"),
 dict(f="02-tia-su",who="Tia Sú",sub="Balões e Personalizados",
  prize="1 Voucher de R$ 60,00",
  desc="Para consumo em produtos da Tia Sú Balões e Personalizados.",extra="5192-0000199 · @tiasu.balõesepersonalizados"),
 dict(f="03-coach-sandra",who="Coach Sandra",sub="Saúde e Emagrecimento",
  prize="1 Sacola do Reset",
  desc="Ativação metabólica, mais energia, foco, hidratação e saciedade.",extra="@aCOACHSandra · WhatsApp 51 98463-6384"),
 dict(f="04-paula-stein",who="Paula Stein",sub="Neurodesenvolvimento",
  prize="1 Mentoria com avaliação",
  desc="Foco e atenção, planejamento e organização.",extra="WhatsApp +55 51 99924-4649 · @paulasteinoficial"),
 dict(f="05-aline-taborda",who="Aline Taborda",sub="Método Pertencer",
  prize="1 Harmonização do Lar",
  desc="Experiência completa Meu Lar, Meu Novo Ciclo – 2027, com atendimento e devolutiva personalizados à distância.",extra="WhatsApp 51 99343-1226 · @aline.tabordaa"),
 dict(f="06-terapeuta-emy-reflexologia",who="Terapeuta Emy",sub="Bem-estar e cuidado",
  prize="1 Sessão de Reflexologia Podal",
  desc="Um momento de cuidado para você.",extra="WhatsApp +55 48 98808-1848 · @terapeutaemy"),
 dict(f="06-terapeuta-emy-escalda-pes-1",who="Terapeuta Emy",sub="Bem-estar e cuidado",
  prize="1 Escalda-pés Artesanal",
  desc="Feito à mão, para um momento de cuidado.",extra="WhatsApp +55 48 98808-1848 · @terapeutaemy"),
 dict(f="06-terapeuta-emy-escalda-pes-2",who="Terapeuta Emy",sub="Bem-estar e cuidado",
  prize="1 Escalda-pés Artesanal",
  desc="Feito à mão, para um momento de cuidado.",extra="WhatsApp +55 48 98808-1848 · @terapeutaemy"),
 dict(f="06-terapeuta-emy-escalda-pes-3",who="Terapeuta Emy",sub="Bem-estar e cuidado",
  prize="1 Escalda-pés Artesanal",
  desc="Feito à mão, para um momento de cuidado.",extra="WhatsApp +55 48 98808-1848 · @terapeutaemy"),
 dict(f="06-terapeuta-emy-escalda-pes-4",who="Terapeuta Emy",sub="Bem-estar e cuidado",
  prize="1 Escalda-pés Artesanal",
  desc="Feito à mão, para um momento de cuidado.",extra="WhatsApp +55 48 98808-1848 · @terapeutaemy"),
 dict(f="06-terapeuta-emy-escalda-pes-5",who="Terapeuta Emy",sub="Bem-estar e cuidado",
  prize="1 Escalda-pés Artesanal",
  desc="Feito à mão, para um momento de cuidado.",extra="WhatsApp +55 48 98808-1848 · @terapeutaemy"),
 dict(f="07-closter-massagem-1",who="Closter",sub="Corpo e Mente",
  prize="1 Massagem Relaxante",
  desc="De presente para você.",val="30/01/2027",extra="WhatsApp +55 51 99789-5986 · @closter.corpoemente"),
 dict(f="07-closter-massagem-2",who="Closter",sub="Corpo e Mente",
  prize="1 Massagem Relaxante",
  desc="De presente para você.",val="30/01/2027",extra="WhatsApp +55 51 99789-5986 · @closter.corpoemente"),
 dict(f="08-marykay-01-rimel",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Rímel",
  desc="+ Nécessaire de plástico.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-02-lapis-de-olho",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Lápis de Olho",
  desc="+ Nécessaire de plástico.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-03-pincel-de-base",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Pincel de Base",
  desc="+ Nécessaire de plástico.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-04-sombra",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Sombra",
  desc="+ Nécessaire de plástico.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-05-creme-de-maos",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Creme de Mãos",
  desc="Cuidado e beleza para você.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-06-gel-de-limpeza",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Gel de Limpeza para o Corpo",
  desc="Cuidado e beleza para você.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-07-autocuidado-1",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Sessão de Auto Cuidado",
  desc="Um momento de cuidado para você.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-08-autocuidado-2",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Sessão de Auto Cuidado",
  desc="Um momento de cuidado para você.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-09-automaquiagem-1",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Sessão de Auto Maquiagem",
  desc="Uma experiência de beleza para você.",extra="WhatsApp +55 51 99354-9338"),
 dict(f="08-marykay-10-automaquiagem-2",who="Mary Kay",sub="Beleza e Autocuidado",
  prize="1 Sessão de Auto Maquiagem",
  desc="Uma experiência de beleza para você.",extra="WhatsApp +55 51 99354-9338"),
]
CSS="""
@page{size:90mm 60mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:90mm;height:60mm}
body{font-family:'Liberation Sans',sans-serif;color:#2a1a10;position:relative;overflow:hidden;
 background:radial-gradient(ellipse at 30% 20%,#fff7ee 0%,#fdeadb 60%,#f8dcc4 100%)}
svg.w{position:absolute;inset:0;width:90mm;height:60mm}
.frame{position:absolute;inset:2.2mm;border:.35mm solid #c8923a;border-radius:2.5mm}
.in{position:absolute;inset:2.2mm;display:flex;flex-direction:column;align-items:center;text-align:center;padding:3mm 5mm 2.2mm}
.k{font-size:2.35mm;letter-spacing:.8mm;color:#b8801f;font-weight:700}
.who{font-family:'Liberation Serif',serif;font-weight:700;font-size:6.6mm;color:#2a1a10;margin-top:1.4mm;line-height:1}
.sub{font-size:2.2mm;letter-spacing:.55mm;text-transform:uppercase;color:#7a5a3a;margin-top:.9mm}
.line{width:22mm;height:.3mm;background:linear-gradient(90deg,transparent,#c8923a,transparent);margin:2mm 0}
.prize{font-family:'Liberation Serif',serif;font-weight:700;font-size:4.3mm;color:#a86f12;line-height:1.12}
.desc{font-size:2.6mm;line-height:1.3;margin-top:1.1mm;color:#3b2a1d;max-width:68mm}
.val{font-size:2.2mm;letter-spacing:.35mm;margin-top:1.1mm;color:#a86f12;font-weight:700}
.extra{font-size:2.3mm;margin-top:1mm;color:#7a5a3a;font-weight:700}
.foot{margin-top:auto;display:flex;align-items:center;gap:2.5mm;width:100%;justify-content:center}
.foot img{height:7.6mm}
.foot .t{border-left:.25mm solid #c8923a;padding-left:2.5mm;text-align:left;font-size:1.95mm;line-height:1.35;letter-spacing:.25mm;color:#2a1a10}
.foot b{font-family:'Liberation Serif',serif;font-size:2.5mm;letter-spacing:0}
"""
SVG="""<svg class=w viewBox="0 0 90 60" preserveAspectRatio="none"><g fill="none" stroke="#e0a94f" stroke-width=".12" opacity=".55">
<path d="M60 0C75 12 85 8 90 20"/><path d="M64 0C78 14 86 12 90 24"/><path d="M68 0C80 16 88 15 90 28"/>
<path d="M0 44C14 38 26 52 40 60"/><path d="M0 48C12 43 22 55 32 60"/><path d="M0 52C10 48 18 57 24 60"/>
<path d="M90 38C80 46 72 54 62 60"/><path d="M90 44C82 50 76 56 70 60"/></g></svg>"""
def html(c):
    ex=f'<div class=extra>{c["extra"]}</div>' if c["extra"] else ""
    return f"""<!doctype html><meta charset=utf-8><style>{CSS}</style>{SVG}<div class=frame></div>
<div class=in><div class=k>VOCÊ GANHOU DA</div>
<div class=who>{c['who']}</div><div class=sub>{c['sub']}</div><div class=line></div>
<div class=prize>{c['prize']}</div><div class=desc>{c['desc']}</div>{ex}<div class=val>VÁLIDO ATÉ {c.get('val','31/01/2027')}</div>
<div class=foot><img src="logo.png"><div class=t><b>Sorteio · 05 | DEZ | 26</b><br>ASMC · Canoas | RS</div></div></div>"""
for c in cards: (D/f"{c['f']}.html").write_text(html(c),encoding='utf-8')
