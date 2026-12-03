"""Gera as 5 paginas de links (link na bio). py -X utf8 gerar.py  -> <slug>/index.html + index.html raiz."""
import os, html
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)

IC = {  # icones genericos desenhados aqui (traço simples)
 "yt": '<svg viewBox="0 0 24 24"><rect x="2.5" y="5.5" width="19" height="13" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor"/></svg>',
 "ig": '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor"/></svg>',
 "tt": '<svg viewBox="0 0 24 24"><path d="M14 3.5v11a3.5 3.5 0 1 1-3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/><path d="M14 3.5c.4 2.6 2.2 4.3 5 4.6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>',
 "sp": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M7.5 9.6c3.2-1 6.6-.7 9.2.8M8.1 12.6c2.6-.7 5.3-.5 7.4.7M8.7 15.4c2-.5 4-.3 5.6.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
 "book": '<svg viewBox="0 0 24 24"><path d="M5 4.5h9.5a3 3 0 0 1 3 3v12h-10a2.5 2.5 0 0 1-2.5-2.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M5 17a2.5 2.5 0 0 1 2.5-2.5h10" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 "kit": '<svg viewBox="0 0 24 24"><path d="M4 8l8-4.5L20 8v8l-8 4.5L4 16z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M4 8l8 4.5L20 8M12 12.5v8" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 "bell": '<svg viewBox="0 0 24 24"><path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 1.5h-15z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M10 20.5a2 2 0 0 0 4 0" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 "pdf": '<svg viewBox="0 0 24 24"><path d="M6 3.5h8l4 4v13H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 3.5v4h4M9 13h6M9 16.5h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
}
ARROW = '<svg class="ar" viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

CONTAS = [
 dict(slug="legendsnerdsbr", lang="pt-BR", titulo="Legends Nerds BR", handle="@legendsnerdsbr",
      bio="Lutas, teorias e curiosidades do universo nerd.", chips=["Anime", "Dragon Ball", "Yu-Gi-Oh", "Marvel"],
      mono="LN", tema="papel", destaque=("yt", "Vídeos completos no YouTube", "Lutas inteiras, teorias e curiosidades", "https://www.youtube.com/@legendsnerdsbr"),
      links=[("ig", "Instagram", "@legendsnerdsbr", "https://www.instagram.com/legendsnerdsbr/"),
             ("tt", "TikTok", "@legendsnerds_br", "https://www.tiktok.com/@legendsnerds_br")],
      rodape="Comenta seu personagem e crie sua lenda."),
 dict(slug="legendsnerds", lang="en", titulo="Legends Nerds", handle="@legendsnerds",
      bio="Fights, theories and lore from the nerd universe.", chips=["Anime", "Dragon Ball", "Yu-Gi-Oh", "Marvel"],
      mono="LN", tema="noite", destaque=("yt", "Full videos on YouTube", "Whole fights, theories and lore", "https://www.youtube.com/@legendsnerdstv"),
      links=[("ig", "Instagram", "@legendsnerds", "https://www.instagram.com/legendsnerds/"),
             ("tt", "TikTok", "@legends.nerds", "https://www.tiktok.com/@legends.nerds")],
      rodape="Comment your character, create your legend."),
 dict(slug="psicovibes", lang="pt-BR", titulo="PsicoVibes", handle="@psicovibes1998",
      bio="Psicologia do término, do ex e da mente masculina.", chips=["Término", "Contato zero", "Autoestima"],
      foto="../img/psicovibes.jpg", tema="vinho",
      ebook=("../img/ebook.jpg", "A Mente Sombria Vol. 2", "Quando ela te procura: o plano de 7 dias pra se reconstruir sem joguinho.", "R$ 19,90", "Quero o guia", "https://pay.kiwify.com.br/tXx7Mns"),
      destaque=("yt", "Vídeo novo toda semana", "Assista no YouTube", "https://www.youtube.com/@PsicoVibes-n8q"),
      links=[("sp", "Spotify", "Ouça no carro ou na academia", "https://open.spotify.com/show/3v9RYAOCmR3d105s5mHtwy"),
             ("ig", "Instagram", "@psicovibes1998", "https://www.instagram.com/psicovibes1998/"),
             ("tt", "TikTok", "@psicovibes_yt", "https://www.tiktok.com/@psicovibes_yt")],
      rodape="Conteúdo informativo, não substitui acompanhamento psicológico."),
 dict(slug="joaoagents", lang="en", titulo="João Agents", handle="@joao.alves.gabriel_ai",
      bio="I build real AI agents with Claude Code. Screen, errors and results, no hype.", chips=["Claude Code", "AI agents", "Automation"],
      foto="../img/joaoagents.png", pixel=True, tema="terminal",
      destaque=("kit", "AI Agent Office Kit", "Build a 3D office of AI agents. $19, one time", "https://lendasgringo.gumroad.com/l/myeirv"),
      links=[("yt", "YouTube", "Full videos", "https://www.youtube.com/@joaoagents"),
             ("bell", "Join the waitlist", "Get the next kit first", "https://gojira1998.github.io/joaoagents/en/#waitlist"),
             ("ig", "Instagram", "@joao.alves.gabriel_ai", "https://www.instagram.com/joao.alves.gabriel_ai/"),
             ("tt", "TikTok", "@joaogabriel.ai", "https://www.tiktok.com/@joaogabriel.ai")],
      rodape="25 agents, one visual office."),
 dict(slug="joaoagentsbr", lang="pt-BR", titulo="João Agents IA BR", handle="@gojira.ai.1998",
      bio="Automação de verdade com IA. Mostro a tela, o erro e o resultado, sem guru.", chips=["Agentes de IA", "Claude Code", "YouTube com IA"],
      mono="JA", tema="claro",
      destaque=("yt", "Vídeos no YouTube", "Agentes, automação e renda com IA", "https://www.youtube.com/@joaoagentsiabr"),
      links=[("pdf", "PDF: do nicho ao canal monetizado", "O método inteiro, em ordem", "https://gojira1998.github.io/joaoagents/#pdf-youtube"),
             ("ig", "Instagram", "@gojira.ai.1998", "https://www.instagram.com/gojira.ai.1998/"),
             ("tt", "TikTok", "@gojira.ia_", "https://www.tiktok.com/@gojira.ia_")],
      rodape="Sem guru: tela, erro e resultado."),
]

TEMAS = {
 "papel": dict(fontes="family=Anton&family=Inter:wght@400;500;600;700", tit="'Anton',sans-serif", txt="'Inter',sans-serif",
    css="""--bg:#f2ede3;--ink:#121212;--sub:#5d574e;--ac:#e8341c;--card:#fffdf8;--line:#121212;
    body{background:radial-gradient(1200px 600px at 50% -10%,#fff9ef 0,transparent 60%),repeating-linear-gradient(0deg,rgba(0,0,0,.025) 0 1px,transparent 1px 4px),var(--bg)}
    .av{background:var(--ac);color:#fff;border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink);transform:rotate(-4deg);border-radius:22px}
    .av b{color:var(--ink)}
    h1{font-size:46px;letter-spacing:.5px;text-transform:uppercase;line-height:.95}
    .chip{border:2px solid var(--ink);background:var(--card)}
    .btn{background:var(--card);border:2.5px solid var(--ink);box-shadow:5px 5px 0 var(--ink);border-radius:14px}
    .btn:hover{transform:translate(-2px,-2px);box-shadow:7px 7px 0 var(--ink)}
    .btn.hero{background:var(--ac);color:#fff}.btn.hero .ds{color:#ffe2dc}
    .ic{background:var(--ink);color:var(--bg)}.btn.hero .ic{background:#fff;color:var(--ac)}
    .stamp{display:block}"""),
 "noite": dict(fontes="family=Anton&family=Inter:wght@400;500;600;700", tit="'Anton',sans-serif", txt="'Inter',sans-serif",
    css="""--bg:#0d0d10;--ink:#f3ede2;--sub:#a39d93;--ac:#ff4423;--card:#17171c;--line:#2a2a31;
    body{background:radial-gradient(900px 520px at 80% -5%,rgba(255,68,35,.28),transparent 60%),radial-gradient(700px 500px at -10% 110%,rgba(255,180,60,.12),transparent 60%),var(--bg)}
    .av{background:linear-gradient(140deg,#ff4423,#ff9a2e);color:#0d0d10;border-radius:22px;box-shadow:0 0 0 3px var(--bg),0 0 0 5px var(--ac),0 18px 50px rgba(255,68,35,.45)}
    h1{font-size:56px;letter-spacing:1px;text-transform:uppercase;line-height:.95}
    .chip{border:1px solid var(--line);background:rgba(255,255,255,.03)}
    .btn{background:var(--card);border:1px solid var(--line);border-radius:16px}
    .btn:hover{border-color:var(--ac);transform:translateY(-2px);box-shadow:0 12px 30px rgba(255,68,35,.18)}
    .btn.hero{background:linear-gradient(120deg,#ff4423,#ff7a2e);border:0;color:#0d0d10}.btn.hero .ds{color:#3a0f06}
    .ic{background:rgba(255,255,255,.06);color:var(--ac)}.btn.hero .ic{background:#0d0d10;color:#ff7a2e}"""),
 "vinho": dict(fontes="family=Playfair+Display:ital,wght@0,700;1,600&family=Inter:wght@400;500;600", tit="'Playfair Display',serif", txt="'Inter',sans-serif",
    css="""--bg:#4a0f1f;--ink:#fff6f2;--sub:#f3c9cf;--ac:#ff8fa3;--card:rgba(255,255,255,.08);--line:rgba(255,255,255,.18);
    body{background:radial-gradient(800px 500px at 50% -10%,#c2344f 0,transparent 65%),radial-gradient(600px 600px at 110% 100%,#8d1e3a 0,transparent 60%),linear-gradient(180deg,#6b1428,#3b0a17)}
    .av{box-shadow:0 0 0 4px rgba(255,255,255,.15),0 20px 60px rgba(0,0,0,.45)}
    h1{font-size:46px;font-weight:700}
    h1 i{font-style:italic;color:var(--ac);font-weight:600}
    .chip{border:1px solid var(--line);background:rgba(255,255,255,.06)}
    .btn{background:var(--card);border:1px solid var(--line);border-radius:18px;backdrop-filter:blur(6px)}
    .btn:hover{background:rgba(255,255,255,.14);transform:translateY(-2px)}
    .btn.hero{background:#fff6f2;color:#4a0f1f}.btn.hero .ds{color:#8d1e3a}
    .ic{background:rgba(255,255,255,.12);color:#fff}.btn.hero .ic{background:#4a0f1f;color:#ff8fa3}"""),
 "terminal": dict(fontes="family=Space+Grotesk:wght@500;700&family=JetBrains+Mono:wght@400;600", tit="'Space Grotesk',sans-serif", txt="'JetBrains Mono',monospace",
    css="""--bg:#0a0e13;--ink:#e6f1ee;--sub:#86a39b;--ac:#3ef0b4;--card:#0f151c;--line:#1d2a33;
    body{background:linear-gradient(rgba(62,240,180,.05) 1px,transparent 1px) 0 0/100% 28px,radial-gradient(700px 420px at 50% -8%,rgba(62,240,180,.18),transparent 65%),var(--bg)}
    .av{border-radius:22px;box-shadow:0 0 0 2px var(--ac),0 0 40px rgba(62,240,180,.35)}
    h1{font-size:44px;letter-spacing:-1px}
    h1:after{content:"_";color:var(--ac);animation:bl 1s steps(1) infinite}
    @keyframes bl{50%{opacity:0}}
    .bio:before{content:"> ";color:var(--ac)}
    .chip{border:1px solid var(--line);color:var(--ac);background:rgba(62,240,180,.05)}
    .btn{background:var(--card);border:1px solid var(--line);border-radius:12px}
    .btn:hover{border-color:var(--ac);transform:translateY(-2px);box-shadow:0 0 0 1px var(--ac),0 10px 30px rgba(62,240,180,.15)}
    .btn.hero{background:var(--ac);color:#04130d;border:0}.btn.hero .ds{color:#0b4a34}
    .ic{background:rgba(62,240,180,.08);color:var(--ac)}.btn.hero .ic{background:#04130d;color:var(--ac)}"""),
 "claro": dict(fontes="family=Sora:wght@400;600;800&family=Inter:wght@400;500;600", tit="'Sora',sans-serif", txt="'Inter',sans-serif",
    css="""--bg:#f6f7fb;--ink:#0f1222;--sub:#5b6178;--ac:#3b5bff;--card:#fff;--line:#e3e6f0;
    body{background:radial-gradient(700px 420px at 85% -10%,rgba(59,91,255,.16),transparent 60%),radial-gradient(600px 400px at -10% 30%,rgba(255,176,59,.14),transparent 60%),var(--bg)}
    .av{background:var(--ink);color:#fff;box-shadow:0 18px 40px rgba(15,18,34,.25)}
    .av b{color:var(--ac)}
    h1{font-size:38px;font-weight:800;letter-spacing:-1.2px}
    .chip{border:1px solid var(--line);background:#fff}
    .btn{background:var(--card);border:1px solid var(--line);border-radius:16px;box-shadow:0 2px 0 rgba(15,18,34,.04)}
    .btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px rgba(15,18,34,.10);border-color:#c9cff0}
    .btn.hero{background:var(--ink);color:#fff;border:0}.btn.hero .ds{color:#aab3d6}
    .ic{background:#eef1ff;color:var(--ac)}.btn.hero .ic{background:var(--ac);color:#fff}"""),
}

BASE = """*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{min-height:100vh;color:var(--ink);font-family:__TXT__;display:flex;justify-content:center;padding:44px 18px 40px}
main{width:100%;max-width:440px}
header{text-align:center;margin-bottom:26px}
.av{width:104px;height:104px;border-radius:50%;margin:0 auto 18px;display:grid;place-items:center;overflow:hidden;font-family:__TIT__;font-size:40px;letter-spacing:1px}
.av img{width:100%;height:100%;object-fit:cover;display:block}
.av.px img{image-rendering:pixelated}
h1{font-family:__TIT__;margin-bottom:6px}
.hd{color:var(--sub);font-size:14px;font-weight:500;margin-bottom:12px}
.bio{font-size:15.5px;line-height:1.5;max-width:340px;margin:0 auto 14px}
.chips{display:flex;flex-wrap:wrap;gap:7px;justify-content:center}
.chip{font-size:12px;font-weight:600;padding:5px 11px;border-radius:999px;letter-spacing:.2px}
nav{display:flex;flex-direction:column;gap:13px}
.btn{display:flex;align-items:center;gap:14px;padding:14px 16px;color:inherit;text-decoration:none;transition:transform .18s ease,box-shadow .18s ease,background .18s ease,border-color .18s ease}
.btn .ic{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;flex:none}
.btn .ic svg{width:24px;height:24px}
.btn .tx{flex:1;min-width:0}
.btn .tt{font-weight:700;font-size:16px;line-height:1.25}
.btn .ds{font-size:13px;color:var(--sub);margin-top:2px}
.btn .ar{width:20px;height:20px;flex:none;opacity:.7;transition:transform .18s ease}
.btn:hover .ar{transform:translate(2px,-2px);opacity:1}
.btn.hero{padding:18px 18px}
.btn.hero .tt{font-size:17.5px}
.eb{display:flex;gap:16px;align-items:center;padding:16px;border-radius:20px;background:#fff6f2;color:#3b0a17;text-decoration:none;box-shadow:0 20px 50px rgba(0,0,0,.35);transition:transform .2s ease}
.eb:hover{transform:translateY(-3px) rotate(-.3deg)}
.eb img{width:92px;border-radius:8px;box-shadow:0 10px 24px rgba(0,0,0,.35);flex:none;transform:rotate(-3deg)}
.eb .k{font-size:11px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:#c2344f}
.eb .n{font-family:__TIT__;font-size:21px;line-height:1.15;margin:3px 0 5px}
.eb .d{font-size:13px;line-height:1.4;color:#6b3240}
.eb .p{display:inline-flex;align-items:center;gap:8px;margin-top:10px;font-weight:700;font-size:14px;background:#4a0f1f;color:#fff6f2;padding:8px 13px;border-radius:999px}
.sec{font-size:11.5px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:var(--sub);margin:22px 4px 2px}
footer{text-align:center;color:var(--sub);font-size:12.5px;line-height:1.5;margin-top:30px}
footer small{display:block;opacity:.7;margin-top:6px;font-size:11px}
.rv{opacity:0;transform:translateY(10px);animation:rv .55s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes rv{to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.rv{animation:none;opacity:1;transform:none}.btn,.eb{transition:none}}
.btn:focus-visible,.eb:focus-visible{outline:3px solid var(--ac);outline-offset:3px}
"""

def esc(s): return html.escape(s, quote=True)

def btn(item, hero=False, i=0):
    ic, t, d, u = item
    return (f'<a class="btn{" hero" if hero else ""} rv" style="animation-delay:{.12 + i * .07:.2f}s" href="{esc(u)}" target="_blank" rel="noopener">'
            f'<span class="ic">{IC[ic]}</span><span class="tx"><span class="tt">{esc(t)}</span><span class="ds" style="display:block">{esc(d)}</span></span>{ARROW}</a>')

def pagina(c):
    tm = TEMAS[c["tema"]]
    css = BASE.replace("__TXT__", tm["txt"]).replace("__TIT__", tm["tit"])
    tema_css = tm["css"]
    var_line, rest = tema_css.split("\n", 1) if tema_css.strip().startswith("--") else ("", tema_css)
    if c.get("foto"):
        av = f'<div class="av{" px" if c.get("pixel") else ""} rv"><img src="{c["foto"]}" alt="{esc(c["titulo"])}" width="104" height="104"></div>'
    else:
        m = c["mono"]; av = f'<div class="av rv" aria-hidden="true"><span>{m[0]}<b>{m[1:]}</b></span></div>'
    titulo = esc(c["titulo"])
    if c["tema"] == "vinho": titulo = 'Psico<i>Vibes</i>'
    pt = c["lang"].startswith("pt")
    corpo = []
    i = 0
    if c.get("ebook"):
        img, n, d, preco, cta, u = c["ebook"]
        corpo.append(f'<a class="eb rv" style="animation-delay:.12s" href="{esc(u)}" target="_blank" rel="noopener"><img src="{img}" alt="Capa do guia {esc(n)}" width="92">'
                     f'<span><span class="k">Guia em PDF</span><span class="n" style="display:block">{esc(n)}</span><span class="d" style="display:block">{esc(d)}</span>'
                     f'<span class="p">{esc(cta)} · {esc(preco)}</span></span></a>')
        i += 1
        corpo.append(f'<div class="sec rv" style="animation-delay:.18s">{"Onde me acompanhar" if pt else "Follow"}</div>')
    corpo.append(btn(c["destaque"], hero=True, i=i)); i += 1
    for it in c["links"]:
        corpo.append(btn(it, i=i)); i += 1
    chips = "".join(f'<span class="chip">{esc(x)}</span>' for x in c["chips"])
    ano = "2026"
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(c['titulo'])} | links</title>
<meta name="description" content="{esc(c['bio'])}">
<meta property="og:title" content="{esc(c['titulo'])}">
<meta property="og:description" content="{esc(c['bio'])}">
<meta name="theme-color" content="#111">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{tm['fontes']}&display=swap" rel="stylesheet">
<style>:root{{{var_line.strip()}}}
{css}
{rest}</style>
</head>
<body>
<main>
<header>
{av}
<h1 class="rv" style="animation-delay:.04s">{titulo}</h1>
<div class="hd rv" style="animation-delay:.06s">{esc(c['handle'])}</div>
<p class="bio rv" style="animation-delay:.08s">{esc(c['bio'])}</p>
<div class="chips rv" style="animation-delay:.1s">{chips}</div>
</header>
<nav>
{chr(10).join(corpo)}
</nav>
<footer class="rv" style="animation-delay:.5s">{esc(c['rodape'])}<small>© {ano} {esc(c['titulo'])}</small></footer>
</main>
</body>
</html>"""

for c in CONTAS:
    os.makedirs(c["slug"], exist_ok=True)
    open(os.path.join(c["slug"], "index.html"), "w", encoding="utf-8").write(pagina(c))
    print("ok", c["slug"])
idx = "".join(f'<li><a href="{c["slug"]}/">{esc(c["titulo"])}</a></li>' for c in CONTAS)
open("index.html", "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>links</title><meta name="robots" content="noindex"><body style="font-family:system-ui;padding:40px"><ul>{idx}</ul></body></html>')
open(".nojekyll", "w").write("")
