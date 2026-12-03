"""Gera as 5 paginas de links (link na bio). py -3.11 -X utf8 gerar.py  -> <slug>/index.html + index.html raiz.
v3 (03/12): estrutura de pagina de venda (estudo Agencia Setup: promessa curta, produto funcionando, oferta com borda
viva, CTA claro) aplicada a cada conta:
  PsicoVibes   = mentalidade masculina (preto, oliva, amarelo das capas, mascote/mente), sem clima de amor.
  Legends Nerds = tela de selecao de personagem: VS animado e grade com Marvel, DC, anime, mangas e games (sprites pixel nossos).
  Joao Agents  = paleta e fontes da JGA, caixas de bonus (kit, lista, PDF) + chamada pra conhecer a JGA.
A versao anterior (camadas e objetos flutuando) esta em gerar_v2.py. Imagens em img/ (img/ln/ = prep_ln_roster.py)."""
import os, html, json
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)

E = lambda s: html.escape(s, quote=True)
IC = {
 "yt": '<svg viewBox="0 0 24 24"><rect x="2.5" y="5.5" width="19" height="13" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor"/></svg>',
 "ig": '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor"/></svg>',
 "tt": '<svg viewBox="0 0 24 24"><path d="M14 3.5v11a3.5 3.5 0 1 1-3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/><path d="M14 3.5c.4 2.6 2.2 4.3 5 4.6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>',
 "sp": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M7.5 9.6c3.2-1 6.6-.7 9.2.8M8.1 12.6c2.6-.7 5.3-.5 7.4.7M8.7 15.4c2-.5 4-.3 5.6.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
 "kit": '<svg viewBox="0 0 24 24"><path d="M4 8l8-4.5L20 8v8l-8 4.5L4 16z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M4 8l8 4.5L20 8M12 12.5v8" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 "bell": '<svg viewBox="0 0 24 24"><path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 1.5h-15z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M10 20.5a2 2 0 0 0 4 0" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 "pdf": '<svg viewBox="0 0 24 24"><path d="M6 3.5h8l4 4v13H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 3.5v4h4M9 13h6M9 16.5h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 "wa": '<svg viewBox="0 0 24 24"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 9.5c.3 2.3 2.2 4.2 4.5 4.6l1.2-1.2 1.8.9c-.2 1-1 1.7-2 1.7A6 6 0 0 1 8.3 9.3c0-1 .7-1.8 1.7-2l.9 1.8z" fill="currentColor"/></svg>',
 "ok": '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
SETA = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
JGA_LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 12L12 36M24 12l12 24M12 36h24" stroke="#E5781B" stroke-width="2.5"/>'
            '<circle cx="24" cy="12" r="5" fill="#F6F5F3"/><circle cx="12" cy="36" r="5" fill="#F6F5F3"/><circle cx="36" cy="36" r="5" fill="#F6F5F3"/></svg>')
JGA_URL = "https://gojira1998.github.io/jga-site/"
WA = "https://wa.me/5531998234864?text="

# JS comum: revela ao rolar, onda no toque, respeita reduzir movimento
JS_BASE = r"""<script>
(()=>{const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(el=>rm?el.classList.add('in'):io.observe(el));
document.querySelectorAll('.bt,.oferta a.cta,.jga a').forEach(b=>b.addEventListener('pointerdown',e=>{if(rm)return;const r=b.getBoundingClientRect(),d=Math.max(r.width,r.height)*2,s=document.createElement('span');s.className='rip';s.style.cssText=`width:${d}px;height:${d}px;left:${e.clientX-r.left-d/2}px;top:${e.clientY-r.top-d/2}px`;b.appendChild(s);setTimeout(()=>s.remove(),650)}));
})();
</script>"""

CSS_BASE = r"""*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;background:var(--bg)}
body{min-height:100vh;min-height:100dvh;color:var(--ink);background:var(--bg);overflow-x:hidden;-webkit-tap-highlight-color:transparent}
img{display:block;max-width:100%}
a{color:inherit}
main{position:relative;z-index:2;width:100%;max-width:460px;margin:0 auto;padding:max(18px,env(safe-area-inset-top)) 18px 44px}
.rv{opacity:0;transform:translateY(22px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0s)}
.rv.in{opacity:1;transform:none}
.bt{position:relative;overflow:hidden;display:flex;align-items:center;gap:14px;padding:14px 16px;text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:var(--r,16px);transition:transform .22s cubic-bezier(.2,.8,.2,1),border-color .22s ease,background .22s ease}
.bt:hover{transform:translateY(-3px);border-color:var(--ac)}
.bt:active{transform:scale(.97);transition-duration:.08s}
.bt .ic{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;flex:none;background:var(--icbg);color:var(--ac)}
.bt .ic svg{width:24px;height:24px}
.bt .tx{flex:1;min-width:0}
.bt .tt{display:block;font-weight:700;font-size:16px;line-height:1.25}
.bt .ds{display:block;font-size:13px;color:var(--sub);margin-top:2px}
.bt .ar{width:20px;height:20px;flex:none;opacity:.7;transition:transform .2s ease}
.bt:hover .ar{transform:translate(3px,-3px);opacity:1}
.lista{display:flex;flex-direction:column;gap:11px}
.rip{position:absolute;border-radius:50%;background:rgba(255,255,255,.35);transform:scale(0);animation:rip .6s ease-out forwards;pointer-events:none}
@keyframes rip{to{transform:scale(1);opacity:0}}
.rot{font-size:12.5px;font-weight:600;color:var(--sub);margin:30px 2px 12px}
footer{text-align:center;color:var(--sub);font-size:12px;line-height:1.55;margin-top:34px}
footer small{display:block;opacity:.7;margin-top:6px;font-size:11px}
:focus-visible{outline:3px solid var(--ac);outline-offset:3px}
/* oferta: borda conica que gira (cartao de venda do estudo) */
.oferta{position:relative;border-radius:22px;padding:2px;isolation:isolate;overflow:hidden}
.oferta:before{content:"";position:absolute;inset:-60%;z-index:-1;background:conic-gradient(from 0deg,transparent 0 55%,var(--ac2) 70%,var(--ac) 80%,transparent 92%);animation:gira 4.5s linear infinite}
@keyframes gira{to{transform:rotate(360deg)}}
.oferta>.in{border-radius:20px;background:var(--of-bg);padding:18px}
.oferta ul{list-style:none;display:grid;gap:8px;margin:14px 0 16px}
.oferta li{display:flex;gap:9px;align-items:flex-start;font-size:14px;line-height:1.4}
.oferta li svg{width:18px;height:18px;flex:none;margin-top:1px;color:var(--ok)}
.cta{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;gap:10px;width:100%;padding:15px 18px;border-radius:14px;font-weight:800;font-size:16px;text-decoration:none;animation:pulso 2.6s ease-in-out infinite}
@keyframes pulso{0%,100%{box-shadow:0 0 0 0 var(--pulso)}50%{box-shadow:0 0 0 10px transparent}}
.fita{overflow:hidden;margin:26px -18px 0;padding:11px 0;-webkit-mask:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
.fita>div{display:flex;width:max-content;animation:corre 26s linear infinite}
.fita span{white-space:nowrap;padding:0 14px}
@keyframes corre{to{transform:translateX(-50%)}}
@media (min-width:960px){main{max-width:1140px;display:grid;grid-template-columns:minmax(0,1fr) 470px;gap:80px;align-items:start;padding:72px 48px 64px}.esq{position:sticky;top:56px}.dir{padding-top:8px}.dir>.rot:first-child{margin-top:0}}
@media (prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}.rv{opacity:1;transform:none}}
"""


def bt(ic, t, d, u, extra=""):
    return (f'<a class="bt rv {extra}" href="{E(u)}" target="_blank" rel="noopener"><span class="ic">{IC[ic]}</span>'
            f'<span class="tx"><span class="tt">{E(t)}</span><span class="ds">{E(d)}</span></span>{SETA}</a>')


def doc(c, fontes, css, corpo, js=""):
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(c['titulo'])} | links</title>
<meta name="description" content="{E(c['bio'])}">
<meta property="og:title" content="{E(c['titulo'])}">
<meta property="og:description" content="{E(c['bio'])}">
<meta name="theme-color" content="{c['cor']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fontes}&display=swap" rel="stylesheet">
<style>{CSS_BASE}
{css}</style>
</head>
<body>
{corpo}
{JS_BASE}
{js}
</body>
</html>"""


# =====================================================================  PSICOVIBES
def psicovibes(c):
    temas = ["Estoicismo", "Disciplina", "Autorrespeito", "Contato zero", "Propósito", "Solidão que constrói", "Autoconhecimento", "Silêncio que fala"]
    fita = "".join(f"<span>{E(t)}</span><span class='x'>✦</span>" for t in temas) * 2
    vids = [("pv_6Q-LgZXwTiM", "6Q-LgZXwTiM", "De novo?"), ("pv_16BqEcRh8To", "16BqEcRh8To", "Ela voltou?"),
            ("pv_bPz2tDOOVDU", "bPz2tDOOVDU", "Procurou?"), ("pv_-cEVLQiCQqs", "-cEVLQiCQqs", "O erro silencioso")]
    tiras = "".join(f'<a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener" class="vd"><img src="../img/{f}.webp" alt="Vídeo: {E(t)}" width="240" height="135" loading="lazy"></a>' for f, v, t in vids)
    ok = IC["ok"]
    css = r"""
:root{--bg:#0C0D0A;--ink:#EEE8DA;--sub:#A8A493;--ac:#FFD23F;--ac2:#9DB05A;--ok:#B7CC6A;--card:#15160F;--line:rgba(238,232,218,.12);--icbg:rgba(157,176,90,.14);--of-bg:#13140E;--pulso:rgba(255,210,63,.45);--r:14px}
body{font-family:'Inter',sans-serif;background:radial-gradient(90% 50% at 50% 0,#22251a 0,transparent 70%),var(--bg)}
body:after{content:"";position:fixed;inset:0;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
.topo{text-align:center;padding-top:10px}
.mente{position:relative;width:152px;height:152px;margin:6px auto 18px}
.mente:before{content:"";position:absolute;inset:-26px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,190,60,.55),transparent);filter:blur(8px);animation:resp 5s ease-in-out infinite}
@keyframes resp{0%,100%{opacity:.55;transform:scale(.94)}50%{opacity:1;transform:scale(1.06)}}
.mente img{position:relative;width:100%;height:100%;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px #0C0D0A,0 0 0 5px var(--ac2),0 24px 50px rgba(0,0,0,.6)}
.marca{font-family:'Anton',sans-serif;font-size:46px;letter-spacing:1px;line-height:1}
.hd{color:var(--sub);font-size:13.5px;margin-top:6px}
h1{font-family:'Anton',sans-serif;font-weight:400;font-size:clamp(40px,11.5vw,54px);line-height:.98;letter-spacing:.3px;text-transform:uppercase;margin:26px 0 0}
h1 em{display:block;font-family:'Fraunces',serif;font-style:italic;font-weight:600;text-transform:none;font-size:.86em;letter-spacing:-.5px;color:var(--ac)}
.bio{font-size:15.5px;line-height:1.55;color:#d9d3c4;max-width:36ch;margin:14px auto 0}
.fita{background:var(--ac);color:#15140b;font:700 13px/1 'Inter',sans-serif;transform:rotate(-2deg)}
.fita .x{padding:0;opacity:.6}
.bt.yt{background:linear-gradient(120deg,#FFD23F,#F4B400);color:#15140b;border:0}
.bt.yt .ds{color:#4b3e05}.bt.yt .ic{background:#15140b;color:#FFD23F}
.oferta{margin-top:30px}
.of-top{display:flex;gap:14px;align-items:center}
.of-top img{width:86px;border-radius:6px;transform:rotate(-5deg);box-shadow:0 14px 28px rgba(0,0,0,.6)}
.k{font-size:12px;font-weight:700;color:var(--ac2)}
.n{font-family:'Anton',sans-serif;font-size:24px;line-height:1.05;margin:3px 0 4px;letter-spacing:.3px}
.d{font-size:13px;color:var(--sub);line-height:1.4}
.preco{display:flex;align-items:baseline;gap:8px;margin-bottom:12px}
.preco b{font-family:'Anton',sans-serif;font-size:34px;color:var(--ac);font-weight:400;white-space:nowrap}
.preco span{font-size:12.5px;color:var(--sub)}
.cta{background:var(--ac);color:#15140b}
.vds{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -18px;padding:0 18px 6px;scrollbar-width:none}
.vds::-webkit-scrollbar{display:none}
.vd{flex:none;width:220px;scroll-snap-align:start;border-radius:12px;overflow:hidden;border:1px solid var(--line);transition:transform .25s ease}
.vd:hover{transform:translateY(-3px)}
.frase{margin:34px 0 0;padding:18px;border-left:3px solid var(--ac2);font-family:'Fraunces',serif;font-style:italic;font-size:19px;line-height:1.35;color:#e7e0cf}
.frase small{display:block;margin-top:8px;font:500 12px 'Inter',sans-serif;color:var(--sub);font-style:normal}
@media (min-width:960px){.topo{text-align:left;padding-top:0}.mente{margin:0 0 22px;width:168px;height:168px}.marca{font-size:40px}
 h1{font-size:92px;margin-top:30px}.bio{font-size:18px;margin:20px 0 0;max-width:42ch}
 .dir .fita{margin:0 0 4px;transform:rotate(-1.5deg)}.vds{margin:0;padding:0 0 6px}}
"""
    img, n, d, preco, cta, u = c["ebook"]
    corpo = f"""<main>
<div class="esq">
<header class="topo">
 <div class="mente rv"><img src="{c['foto']}" alt="PsicoVibes" width="152" height="152" fetchpriority="high"></div>
 <div class="marca rv" style="--d:.06s">PSICOVIBES</div>
 <div class="hd rv" style="--d:.1s">{E(c['handle'])}</div>
 <h1 class="rv" style="--d:.16s">Entenda sua mente.<em>Comande sua vida.</em></h1>
 <p class="bio rv" style="--d:.24s">{E(c['bio'])}</p>
</header>
</div>
<div class="dir">
<div class="fita rv" style="--d:.3s" aria-hidden="true"><div>{fita}</div></div>
<div class="rot rv">Assista e ouça</div>
<div class="lista">
{bt("yt", "Vídeo novo toda semana", "Psicologia e filosofia pro homem, no YouTube", c["yt"], "yt")}
{bt("sp", "Spotify", "Ouça no carro ou na academia", c["sp"])}
</div>
<div class="oferta rv"><div class="in">
 <div class="of-top"><img src="{img}" alt="Capa do guia {E(n)}" width="86" height="122"><div><span class="k">Guia em PDF</span><div class="n">{E(n)}</div><div class="d">{E(d)}</div></div></div>
 <ul><li>{ok}Plano de 7 dias, um passo por dia</li><li>{ok}Pra parar de reagir e voltar a se respeitar</li><li>{ok}PDF no celular, acesso na hora</li></ul>
 <div class="preco"><b>{E(preco)}</b><span>pagamento único, no Pix ou cartão</span></div>
 <a class="cta" href="{E(u)}" target="_blank" rel="noopener">{E(cta)}</a>
</div></div>
<div class="rot rv">Os que mais rodaram no canal</div>
<div class="vds rv">{tiras}</div>
<div class="rot rv">Siga no dia a dia</div>
<div class="lista">
{bt("ig", "Instagram", c["handle"], c["ig"])}
{bt("tt", "TikTok", "@psicovibes_yt", c["tt"])}
</div>
<blockquote class="frase rv">Quem se entende não implora atenção. Escolhe a própria direção.<small>PsicoVibes</small></blockquote>
<footer class="rv">{E(c['rodape'])}<small>© 2026 PsicoVibes</small></footer>
</div>
</main>"""
    return doc(c, "family=Anton&family=Fraunces:ital,wght@1,600&family=Inter:wght@400;500;600;700;800", css, corpo)


# =====================================================================  LEGENDS NERDS
NOMES = {"ironman": "Homem de Ferro|Iron Man", "spiderman": "Homem-Aranha|Spider-Man", "thor": "Thor|Thor",
         "batman": "Batman|Batman", "superman": "Superman|Superman", "mulhermaravilha": "Mulher-Maravilha|Wonder Woman",
         "goku": "Goku|Goku", "vegeta": "Vegeta|Vegeta", "naruto": "Naruto|Naruto", "sasuke": "Sasuke|Sasuke", "gojo": "Gojo|Gojo",
         "sukuna": "Sukuna|Sukuna", "asta": "Asta|Asta", "kratos": "Kratos|Kratos", "scorpion": "Scorpion|Scorpion", "ryu": "Ryu|Ryu",
         "yugi": "Yami Yugi|Yami Yugi", "godzilla": "Godzilla|Godzilla",
         "seiya": "Seiya|Seiya", "doom": "Doutor Destino|Doctor Doom", "magneto": "Magneto|Magneto"}
UNIV = {"ironman": "Marvel", "spiderman": "Marvel", "thor": "Marvel", "batman": "DC", "superman": "DC", "mulhermaravilha": "DC",
        "goku": "Dragon Ball", "vegeta": "Dragon Ball", "naruto": "Naruto", "sasuke": "Naruto", "gojo": "Jujutsu Kaisen", "sukuna": "Jujutsu Kaisen",
        "asta": "Black Clover", "kratos": "God of War", "scorpion": "Mortal Kombat", "ryu": "Street Fighter", "yugi": "Yu-Gi-Oh", "godzilla": "Godzilla",
        "seiya": "Cavaleiros|Saint Seiya", "doom": "Marvel", "magneto": "Marvel"}
RESERVA = ["seiya", "doom", "magneto"]  # entram so enquanto faltar sprite dos novos (DC e games); Hulk saiu (sem corpo)
PARES = [("goku", "superman"), ("batman", "ironman"), ("kratos", "thor"), ("naruto", "scorpion"), ("ryu", "vegeta"), ("mulhermaravilha", "gojo"),
         ("sasuke", "spiderman"), ("asta", "godzilla"), ("yugi", "sukuna"), ("scorpion", "batman"), ("goku", "thor"), ("naruto", "spiderman"), ("yugi", "doom"), ("seiya", "ironman")]
ORDEM = ["ironman", "batman", "goku", "kratos", "naruto", "superman", "spiderman", "mulhermaravilha", "sasuke", "scorpion", "gojo", "yugi",
         "thor", "vegeta", "ryu", "asta", "sukuna", "godzilla"]
OLHA_ESQ = []  # desde 03/12 o prep_ln_poses.py ja salva todo mundo olhando pra direita (parado f-<id> e golpe a-<id>)
MIX = [("goku", "Cabelo saiyajin|Saiyan hair"), ("sasuke", "Sharingan|Sharingan"), ("ironman", "Reator Stark|Stark reactor"),
       ("thor", "Capa e raio|Cape and lightning"), ("asta", "Espada antimagia|Anti-magic sword"), ("gojo", "Venda do Gojo|Gojo's blindfold")]
# emblemas em pixel (desenhados aqui) pras categorias que ainda nao tem sprite: DC e games
def pix(rows, cor, esc=6):  # sem uso desde 03/12 (DC e games ganharam sprites)
    q = "".join(f'<rect x="{x * esc}" y="{y * esc}" width="{esc}" height="{esc}"/>' for y, r in enumerate(rows) for x, ch in enumerate(r) if ch == "#")
    w, h = len(rows[0]) * esc, len(rows) * esc
    return f'<svg viewBox="0 0 {w} {h}" fill="{cor}" shape-rendering="crispEdges">{q}</svg>'
MORCEGO = ["..#...........#..", ".##..#.....#..##.", "###..##...##..###", "####.#######.####", "#################", "#################",
           ".###############.", "..####.###.####..", "...##...#...##..."]
CONTROLE = ["...#.........#...", "..#############..", ".###############.", "##.##########.###", "#...#####.##.#.##", "##.######.##.####",
            "########.######.#", "#######.....#####", ".#####.......####", "..###.........##."]


def legends(c):
    pt = c["lang"].startswith("pt")
    L = 0 if pt else 1
    nome = {k: v.split("|")[L] for k, v in NOMES.items()}
    univ = {k: (v.split("|")[L] if "|" in v else v) for k, v in UNIV.items()}
    tem = lambda k: os.path.exists(f"img/ln/f-{k}.webp") and os.path.exists(f"img/ln/{k}.webp")
    ros = [k for k in ORDEM if tem(k)]; ros += [k for k in RESERVA if tem(k)][:max(0, 18 - len(ros))]
    tiles = []
    for k in ros:
        tiles.append(f'<button class="sl" data-id="{k}" aria-label="{E(nome[k])}, {E(univ[k])}"><img src="../img/ln/{k}.webp" alt="" width="80" height="80" loading="lazy"><span>{E(nome[k])}</span></button>')
    pares = [x for x in PARES if x[0] in ros and x[1] in ros]
    breve = 'em breve' if pt else 'soon'
    if len(tiles) < 18 and not any(UNIV[k] == "DC" for k in ros):
        tiles.append(f'<button class="sl em" data-id="dc" aria-label="DC, {breve}"><i>{pix(MORCEGO, "#f2f2f2")}</i><b class="br">{breve}</b><span>DC</span></button>')
    if len(tiles) < 18 and not any(k in ("kratos", "scorpion", "ryu") for k in ros):
        tiles.append(f'<button class="sl em g" data-id="games" aria-label="Games, {breve}"><i>{pix(CONTROLE, "var(--ac2)")}</i><b class="br">{breve}</b><span>Games</span></button>')
    if len(tiles) < 18:
        tiles.append(f'<a class="sl em v" href="#t-crie"><i>?</i><span>{"Seu personagem" if pt else "Your character"}</span></a>')
    kaizer = os.path.exists("img/ln/f-kaizer.webp")
    sil = (f'<img src="../img/ln/f-kaizer.webp" alt="{"Kaizer Uchiha, personagem de exemplo" if pt else "Kaizer Uchiha, example character"}" width="140" height="190">' if kaizer
           else '<img class="so" src="../img/ln/f-goku.webp" alt="" width="120" height="190">')
    dados = json.dumps({"nome": nome, "univ": univ, "pares": pares, "corpo": ros, "esq": OLHA_ESQ,
                        "venceu": "VENCEU!" if pt else "WINS!"}, ensure_ascii=False)
    mix = "".join(f'<figure><img src="../img/ln/{k}.webp" alt="" width="56" height="56" loading="lazy"><figcaption>{E(t.split("|")[L])}</figcaption></figure>' for k, t in MIX)
    T = (lambda p, e: p if pt else e)
    tema = c["tema"]
    vars_ = ("--bg:#0b0608;--ink:#fff3e6;--sub:#d9b9a3;--ac:#ff5a1f;--ac2:#ffc53d;--ac3:#e3203b;--card:rgba(30,12,14,.78);--line:rgba(255,160,100,.22);--icbg:rgba(255,90,31,.14);--of-bg:#170a0c;--pulso:rgba(255,90,31,.5);--ok:#ffc53d"
             if tema == "brasa" else
             "--bg:#05070f;--ink:#eef4ff;--sub:#aeb9dc;--ac:#36e0ff;--ac2:#a98bff;--ac3:#7a4dff;--card:rgba(10,14,34,.78);--line:rgba(120,170,255,.22);--icbg:rgba(54,224,255,.12);--of-bg:#0a0d1e;--pulso:rgba(54,224,255,.45);--ok:#36e0ff")
    css = ":root{" + vars_ + ";--r:6px 16px 6px 16px}" + r"""
body{font-family:'Inter Tight',sans-serif;background:radial-gradient(80% 45% at 50% 0,color-mix(in srgb,var(--ac) 26%,transparent),transparent 70%),var(--bg)}
body:before{content:"";position:fixed;inset:0;pointer-events:none;z-index:1;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 1px,transparent 1px 3px);mix-blend-mode:multiply}
.px{font-family:'Press Start 2P',monospace;letter-spacing:.5px}
.topo{display:flex;align-items:center;gap:14px}
.topo img{width:64px;height:64px;border-radius:50%;box-shadow:0 0 0 3px var(--bg),0 0 0 5px var(--ac)}
.marca{font-family:'Anton',sans-serif;font-size:32px;line-height:1;text-transform:uppercase;text-shadow:2px 2px 0 var(--ac3)}
.marca sup{font:700 11px 'Inter Tight';background:var(--ac2);color:#160803;padding:3px 5px;border-radius:4px;vertical-align:10px;margin-left:5px;text-shadow:none}
.hd{color:var(--sub);font-size:13px;margin-top:4px}
h1{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;font-size:clamp(34px,10vw,46px);line-height:1;margin:22px 0 8px;text-shadow:3px 3px 0 var(--ac3)}
h1 span{color:var(--ac2)}
.bio{font-size:15px;line-height:1.5;color:var(--sub)}
.cats{display:flex;flex-wrap:wrap;gap:7px;margin-top:12px}
.cats b{font:600 12px 'Inter Tight';padding:5px 11px;border-radius:999px;border:1px solid var(--line);background:var(--card)}
/* palco VS */
.vs{position:relative;height:330px;margin:22px -18px 0;overflow:hidden;background:linear-gradient(180deg,transparent 0,transparent 62%,color-mix(in srgb,var(--ac) 18%,transparent) 63%,transparent 100%)}
.vs:before{content:"";position:absolute;left:0;right:0;bottom:46px;height:2px;background:linear-gradient(90deg,transparent,var(--ac),transparent)}
.hp{position:absolute;top:14px;width:41%;height:12px;border:2px solid var(--ink);background:#2a0d0d}
.hp i{display:block;height:100%;background:linear-gradient(90deg,var(--ac2),var(--ac));transition:width .8s ease}
.hp.a{left:4%}.hp.b{right:4%;transform:scaleX(-1)}
.tag{position:absolute;top:34px;font-size:9px;line-height:1.5;color:var(--ac2)}
.tag b{display:block;color:var(--ink);font-size:10px}
.tag.a{left:4%}.tag.b{right:4%;text-align:right}
.lut{position:absolute;z-index:3;bottom:46px;height:208px;width:42%;transition:transform .45s cubic-bezier(.3,1.4,.5,1),opacity .3s ease}
.lut .g{position:absolute;inset:0}
.lut img{width:100%;height:100%;object-fit:contain;object-position:50% 100%;filter:drop-shadow(0 10px 10px rgba(0,0,0,.6))}
.lut.a{left:3%}.lut.b{right:3%}.lut img.vira{transform:scaleX(-1)}
.lut.a .g.atk{animation:atkA .8s cubic-bezier(.5,0,.2,1)}.lut.b .g.atk{animation:atkB .8s cubic-bezier(.5,0,.2,1)}
@keyframes atkA{0%{transform:none}28%{transform:translateX(58%)}72%{transform:translateX(58%)}100%{transform:none}}
@keyframes atkB{0%{transform:none}28%{transform:translateX(-58%)}72%{transform:translateX(-58%)}100%{transform:none}}
.lut img.golpe{position:absolute;bottom:0;left:50%;width:auto;max-width:none;object-fit:fill;opacity:0}
.lut.a img.golpe{transform:translateX(-50%)}.lut.b img.golpe{transform:translateX(-50%) scaleX(-1)}
.g.bate img{opacity:0}.g.bate img.golpe{opacity:1}
.lut.a .g.dor{animation:dorA .45s ease-out forwards}.lut.b .g.dor{animation:dorB .45s ease-out forwards}
@keyframes dorA{0%{transform:none;filter:none}20%{transform:translateX(-10%);filter:brightness(3)}100%{transform:translateX(-16%) rotate(-7deg);filter:grayscale(.7) brightness(.6)}}
@keyframes dorB{0%{transform:none;filter:none}20%{transform:translateX(10%);filter:brightness(3)}100%{transform:translateX(16%) rotate(7deg);filter:grayscale(.7) brightness(.6)}}
.boom{position:absolute;top:40%;width:92px;height:92px;margin:-46px 0 0 -46px;z-index:4;opacity:0;pointer-events:none;
 background:radial-gradient(closest-side,#fff 0 22%,var(--ac2) 40%,var(--ac) 58%,transparent 72%);clip-path:polygon(50% 0,61% 33%,98% 20%,70% 50%,98% 80%,61% 67%,50% 100%,39% 67%,2% 80%,30% 50%,2% 20%,39% 33%)}
.boom.on{animation:boom .45s ease-out}
@keyframes boom{0%{opacity:1;transform:scale(.3) rotate(0)}60%{opacity:1;transform:scale(1.25) rotate(20deg)}100%{opacity:0;transform:scale(1.5) rotate(30deg)}}
.ko{position:absolute;left:50%;top:36%;z-index:5;transform:translate(-50%,-50%) scale(.4);opacity:0;font-family:'Anton',sans-serif;font-size:60px;color:#fff;text-shadow:4px 4px 0 var(--ac3),0 0 30px var(--ac);transition:opacity .2s ease,transform .35s cubic-bezier(.3,1.6,.5,1)}
.vs.fim .ko{opacity:1;transform:translate(-50%,-50%) scale(1)}.vs.fim .vsl{opacity:0}
.win{display:block;margin-top:3px;font-size:9px;color:#160803;background:var(--ac2);padding:3px 5px;width:max-content;opacity:0;transition:opacity .2s ease}
.tag.b .win{margin-left:auto}.tag.ganhou .win{opacity:1}
.lut.sai.a{transform:translateX(-140%);opacity:0}.lut.sai.b{transform:translateX(140%);opacity:0}
.lut.ent{animation:respira 2.2s ease-in-out infinite}
@keyframes respira{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}
.vsl{position:absolute;z-index:2;left:50%;top:44%;transition:opacity .2s ease;transform:translate(-50%,-50%);font-family:'Anton',sans-serif;font-size:74px;color:var(--ac2);text-shadow:4px 4px 0 var(--ac3),0 0 30px var(--ac);animation:bate 1.3s ease-in-out infinite}
@keyframes bate{0%,100%{transform:translate(-50%,-50%) scale(1)}50%{transform:translate(-50%,-50%) scale(1.08)}}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
.flash.on{animation:fl .35s ease-out}
@keyframes fl{0%{opacity:.7}100%{opacity:0}}
.leg{position:absolute;left:0;right:0;bottom:12px;text-align:center;font-size:9px;color:var(--sub)}
/* grade de selecao */
.sel{display:grid;grid-template-columns:repeat(6,1fr);gap:6px}
.sl{position:relative;aspect-ratio:1;border:2px solid var(--line);background:#0d0d12;padding:0;cursor:pointer;overflow:hidden;color:var(--ink);transition:transform .15s ease,border-color .15s ease}
.sl img{width:100%;height:100%;object-fit:cover;image-rendering:auto}
.sl span{position:absolute;left:0;right:0;bottom:0;font:600 8.5px/1.2 'Inter Tight';padding:8px 2px 3px;background:linear-gradient(transparent,rgba(0,0,0,.85));white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sl:hover,.sl.on{border-color:var(--ac2);transform:scale(1.06);z-index:2;box-shadow:0 0 0 2px var(--ac),0 0 18px var(--ac)}
.sl.on:after{content:"P1";position:absolute;top:2px;left:3px;font:8px 'Press Start 2P';color:var(--ac2);text-shadow:1px 1px 0 #000}
.sl.em{display:grid;place-items:center;background:radial-gradient(circle,#1d2340,#0a0c18)}
.sl.em i{width:62%}.sl.em.g{background:radial-gradient(circle,#2b1240,#0d0818)}
.dica{font-size:8.5px;color:var(--sub);margin:10px 2px 0;text-align:center;line-height:1.6}
.bt.yt{background:linear-gradient(115deg,var(--ac2),var(--ac) 55%,var(--ac3));color:#160803;border:0;box-shadow:0 14px 34px color-mix(in srgb,var(--ac) 40%,transparent)}
.bt.yt .ds{color:#3a1206}.bt.yt .ic{background:#160803;color:var(--ac2)}
.bt .tt{font-family:'Anton',sans-serif;font-weight:400;font-size:19px;letter-spacing:.4px;text-transform:uppercase}
.oferta{margin-top:28px}
.oferta .in{text-align:center}
.oferta p{font-size:14.5px;line-height:1.5;color:var(--sub);margin:8px 0 14px}
.oferta h2{font-family:'Anton',sans-serif;font-weight:400;font-size:26px;text-transform:uppercase;line-height:1.05}
.cta{background:var(--ac);color:#160803;font-family:'Anton',sans-serif;font-weight:400;font-size:18px;letter-spacing:.5px;text-transform:uppercase}
.crie{position:relative;margin-top:34px;padding:20px 16px 18px;border:2px solid var(--ac);border-radius:6px 22px 6px 22px;background:linear-gradient(170deg,color-mix(in srgb,var(--ac) 16%,var(--bg)),var(--bg) 70%);box-shadow:0 0 40px color-mix(in srgb,var(--ac) 22%,transparent)}
.crie-k{font-size:8.5px;color:var(--ac2)}
.crie h2{font-family:'Anton',sans-serif;font-weight:400;font-size:36px;line-height:1;text-transform:uppercase;margin:8px 0 8px;text-shadow:3px 3px 0 var(--ac3)}
.crie h2 span{color:var(--ac2)}
.crie>p{font-size:14.5px;line-height:1.5;color:var(--sub)}
.mix{display:grid;grid-template-columns:repeat(3,1fr);gap:12px 6px;margin:18px 0 6px}
.mix figure{text-align:center}
.mix img{width:56px;height:56px;margin:0 auto;border:2px solid var(--line);animation:junta 3.2s ease-in-out infinite}
.mix figure:nth-child(2) img{animation-delay:.15s}.mix figure:nth-child(3) img{animation-delay:.3s}.mix figure:nth-child(4) img{animation-delay:.45s}
.mix figure:nth-child(5) img{animation-delay:.6s}.mix figure:nth-child(6) img{animation-delay:.75s}
.vira-em{text-align:center;font:9px 'Press Start 2P';color:var(--ac2);margin:4px 0 10px;animation:pisca 1.6s steps(2) infinite}
@keyframes pisca{50%{opacity:.35}}
@keyframes junta{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px);border-color:var(--ac2)}}
.mix figcaption{font:600 10.5px/1.2 'Inter Tight';color:var(--ink);margin-top:5px}
.mix b{font-family:'Anton',sans-serif;font-size:24px;color:var(--ac2);font-weight:400}
.ficha{display:flex;gap:12px;align-items:stretch;background:rgba(0,0,0,.35);border:1px solid var(--line);padding:12px;border-radius:4px 14px 4px 14px}
.sil{position:relative;width:118px;flex:none;display:flex;align-items:flex-end;justify-content:center}
.sil img{position:relative;z-index:1;height:190px;width:auto;max-width:none;filter:drop-shadow(0 0 6px var(--ac)) drop-shadow(0 0 16px var(--ac3));animation:aura 2.4s ease-in-out infinite}
@keyframes aura{0%,100%{filter:drop-shadow(0 0 5px var(--ac)) drop-shadow(0 0 14px var(--ac3))}50%{filter:drop-shadow(0 0 10px var(--ac2)) drop-shadow(0 0 26px var(--ac))}}
.sil img.so{filter:brightness(0) drop-shadow(0 0 10px var(--ac)) drop-shadow(0 0 22px var(--ac3));animation:none}
.sil i{position:absolute;left:50%;bottom:0;width:90px;height:14px;margin-left:-45px;border-radius:50%;background:radial-gradient(closest-side,var(--ac),transparent)}
.dados{flex:1;min-width:0}
.fk{font-size:8px;color:var(--ac2)}
.fn{font-family:'Anton',sans-serif;font-size:23px;line-height:1.05;margin:4px 0 8px}
.dados dl{display:grid;grid-template-columns:auto 1fr;gap:3px 8px;font-size:12px;line-height:1.35}
.dados dt{color:var(--ac2);font-weight:700}
.dados dd{color:var(--ink)}
.bar{display:flex;align-items:center;gap:7px;margin-top:6px;font:8px 'Press Start 2P';color:var(--sub)}
.bar span{width:58px}
.bar i{flex:1;height:7px;background:#2a1414;position:relative}
.bar i:after{content:"";position:absolute;inset:0;width:var(--v);background:linear-gradient(90deg,var(--ac2),var(--ac))}
.molde{margin:14px 0;padding:12px;border:1px dashed var(--line);border-radius:4px 12px 4px 12px}
.molde .px{font-size:8px;color:var(--ac2);margin-bottom:8px}
.molde p{font-size:13px;line-height:1.6;color:var(--sub)}
.molde b{color:var(--ink)}
.nota{display:block;text-align:center;font-size:12px;color:var(--sub);margin-top:9px}
.seg{display:flex;align-items:center;gap:12px;margin-top:16px;padding:12px 14px;border:1px solid var(--ac);background:color-mix(in srgb,var(--ac) 14%,transparent);border-radius:4px 14px 4px 14px;color:var(--ink);text-decoration:none}
.seg b{font-family:'Anton',sans-serif;font-weight:400;font-size:19px;text-transform:uppercase;line-height:1.05;display:block}
.seg small{display:block;font-size:12.5px;color:var(--sub);margin-top:3px;line-height:1.35}
.seg .ic{flex:none;width:42px;height:42px;border-radius:10px;display:grid;place-items:center;background:var(--ac);color:#160803}
.seg .ic svg{width:21px;height:21px}
.sl .br{position:absolute;top:3px;left:0;right:0;text-align:center;font:400 7px 'Press Start 2P';color:var(--ac2);text-transform:uppercase}
.sl.em.v{display:grid;place-items:center;text-decoration:none;background:radial-gradient(circle,color-mix(in srgb,var(--ac) 35%,#0d0d12),#0d0d12);border-style:dashed}
.sl.em.v i{width:auto;font:400 34px 'Anton',sans-serif;font-style:normal;color:var(--ac2);text-shadow:2px 2px 0 var(--ac3);animation:pisca 1.6s steps(2) infinite}
.seg:hover{background:color-mix(in srgb,var(--ac) 24%,transparent)}
.comu{margin-top:30px;text-align:center}
.comu h2{font-family:'Anton',sans-serif;font-weight:400;font-size:30px;line-height:1.05;text-transform:uppercase;text-shadow:3px 3px 0 var(--ac3)}
.comu p{font-size:14px;line-height:1.5;color:var(--sub);margin:8px auto 0;max-width:40ch}
@media (min-width:960px){h1{font-size:72px}.bio{font-size:17px;max-width:46ch}
 .vs{margin:26px 0 0;height:420px;border-radius:6px 26px 6px 26px;background:linear-gradient(180deg,color-mix(in srgb,var(--ac) 8%,transparent),transparent 62%,color-mix(in srgb,var(--ac) 20%,transparent) 63%,transparent 100%);border:1px solid var(--line)}
 .lut{height:280px}.vsl{font-size:110px}.ko{font-size:92px}.boom{width:130px;height:130px;margin:-65px 0 0 -65px}.tag{font-size:10px}.tag b{font-size:12px}.leg{font-size:10px}
 .sl span{font-size:9.5px}}
"""
    corpo = f"""<main>
<div class="esq">
<header>
 <div class="topo rv"><img src="{c['av']}" alt="Legends Nerds" width="64" height="64"><div><div class="marca">Legends Nerds{'<sup>BR</sup>' if c['slug'].endswith('br') else ''}</div><div class="hd">{E(c['handle'])}</div></div></div>
 <h1 class="rv" style="--d:.08s">{T('Todo universo nerd.<br><span>Uma arena só.</span>', 'Every nerd universe.<br><span>One arena.</span>')}</h1>
 <p class="bio rv" style="--d:.14s">{E(c['bio'])}</p>
 <div class="cats rv" style="--d:.2s"><b>Marvel</b><b>DC</b><b>Anime</b><b>{T('Mangá', 'Manga')}</b><b>Games</b><b>Card games</b></div>
 <a class="seg rv" style="--d:.24s" href="{E(c['ig'])}" target="_blank" rel="noopener"><span class="ic">{IC['ig']}</span><span><b>{T('Siga e entre pra comunidade', 'Follow and join the community')}</b><small>{T('Vote em quem vence cada luta e mande o seu personagem pra arena.', 'Vote on who wins each fight and send your own character into the arena.')}</small></span></a>
</header>
<section class="vs rv" style="--d:.26s" aria-label="{T('Lutas do canal', 'Channel fights')}">
 <div class="hp a"><i style="width:100%"></i></div><div class="hp b"><i style="width:100%"></i></div>
 <div class="tag a px" id="ta"><b id="na"></b><span id="ua"></span><span class="win"></span></div><div class="tag b px" id="tb"><b id="nb"></b><span id="ub"></span><span class="win"></span></div>
 <div class="lut a ent" id="la"><div class="g" id="ga"><img alt="" id="ia"><img alt="" id="ka" class="golpe"></div></div><div class="vsl">VS</div><div class="lut b ent" id="lb"><div class="g" id="gb"><img alt="" id="ib"><img alt="" id="kb" class="golpe"></div></div>
 <div class="boom" id="bm"></div><div class="ko">K.O.</div>
 <div class="flash" id="fx"></div>
 <div class="leg px">{T('QUEM VENCE? COMENTA NO REELS', 'WHO WINS? COMMENT ON THE REEL')}</div>
</section>
</div>
<div class="dir">
<div class="rot rv px" style="font-size:10px">{T('ESCOLHA SEU LUTADOR', 'CHOOSE YOUR FIGHTER')}</div>
<div class="sel rv">{''.join(tiles)}</div>
<p class="dica px">{T('TOQUE NUM PERSONAGEM PRA MANDAR ELE PRA ARENA', 'TAP A CHARACTER TO SEND THEM TO THE ARENA')}</p>
<section class="crie rv" aria-labelledby="t-crie">
 <div class="px crie-k">{T('COMUNIDADE LEGENDS NERDS', 'LEGENDS NERDS COMMUNITY')}</div>
 <h2 id="t-crie">{T('Crie seu <span>personagem</span>', 'Create your <span>character</span>')}</h2>
 <p>{T('Pegue o que você mais gosta de cada universo e junte num lutador que nunca existiu. Os melhores ganham sprite, entram nos vídeos e lutam na arena.', 'Take what you love most from each universe and fuse it into a fighter that never existed. The best ones get a sprite, show up in our videos and fight in the arena.')}</p>
 <div class="mix" aria-hidden="true">{mix}</div>
 <div class="vira-em" aria-hidden="true">{T('6 PERSONAGENS VIRAM 1', '6 FIGHTERS BECOME 1')}</div>
 <div class="ficha">
  <div class="sil">{sil}<i></i></div>
  <div class="dados">
   <div class="px fk">{T('EXEMPLO', 'EXAMPLE')}</div>
   <div class="fn">KAIZER UCHIHA</div>
   <dl>
    <dt>{T('Mistura', 'Mix')}</dt><dd>Goku, Sasuke, {T('Homem de Ferro', 'Iron Man')}, Thor, Asta {T('e', 'and')} Gojo</dd>
    <dt>{T('Poder', 'Power')}</dt><dd>{T('Kamehameha com chamas negras do Amaterasu', 'Kamehameha fused with black Amaterasu flames')}</dd>
    <dt>{T('Fraqueza', 'Weakness')}</dt><dd>{T('O Sharingan apaga depois de 3 minutos', 'The Sharingan shuts off after 3 minutes')}</dd>
   </dl>
   <div class="bar"><span>{T('FORÇA', 'POWER')}</span><i style="--v:92%"></i></div>
   <div class="bar"><span>{T('TÉCNICA', 'SKILL')}</span><i style="--v:78%"></i></div>
   <div class="bar"><span>{T('DEFESA', 'DEFENSE')}</span><i style="--v:64%"></i></div>
  </div>
 </div>
 <div class="molde"><div class="px">{T('MANDE O SEU ASSIM', 'SEND YOURS LIKE THIS')}</div>
  <p><b>{T('Nome', 'Name')}:</b> ...<br><b>{T('Mistura de', 'Mix of')}:</b> {T('2 a 6 personagens', '2 to 6 characters')}<br><b>{T('Poder especial', 'Special power')}:</b> ...<br><b>{T('Fraqueza', 'Weakness')}:</b> ...</p></div>
 <a class="cta" href="{E(c['ig'])}" target="_blank" rel="noopener">{T('Criar meu personagem', 'Create my character')}</a>
 <small class="nota">{T('Siga a página e comenta o seu no último reels, ou manda no direct.', 'Follow the page and comment yours on the latest reel, or send it by DM.')}</small>
</section>
<section class="comu rv">
 <h2>{T('Participe da comunidade', 'Join the community')}</h2>
 <p>{T('Toda semana a gente escolhe personagens e lutas dos seguidores pra virar vídeo. Siga nas três redes pra não perder a sua.', 'Every week we pick characters and fights from followers to turn into videos. Follow on all three so you never miss yours.')}</p>
</section>
<div class="lista">
{bt("yt", c['destaque'][0], c['destaque'][1], c['destaque'][2], "yt")}
{bt("ig", T('Seguir no Instagram', 'Follow on Instagram'), T('Vote nas lutas e mande seu personagem', 'Vote on fights and send your character'), c['ig'])}
{bt("tt", T('Seguir no TikTok', 'Follow on TikTok'), c['tt_h'], c['tt'])}
</div>
<footer class="rv">{E(c['rodape'])}<small>© 2026 Legends Nerds</small></footer>
</div>
</main>"""
    js = """<script>
(()=>{const D=""" + dados + r""",rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=id=>document.getElementById(id);let k=0,trava=0,timer;
const vs=document.querySelector('.vs');let tms=[];
function depois(ms,f){tms.push(setTimeout(f,rm?0:ms))}
function poe(a,b,ga){tms.forEach(clearTimeout);tms=[];const la=$('la'),lb=$('lb');la.classList.add('sai');lb.classList.add('sai');
 $('fx').classList.remove('on');vs.classList.remove('fim');['ta','tb'].forEach(t=>$(t).classList.remove('ganhou'));
 ['ga','gb'].forEach(g=>$(g).className='g');$('bm').classList.remove('on');
 if(ga===undefined)ga=Math.random()<.5;const W=ga?'a':'b',L=ga?'b':'a';
 depois(420,()=>{$('ia').src='../img/ln/f-'+a+'.webp';$('ib').src='../img/ln/f-'+b+'.webp';$('ka').src='../img/ln/a-'+a+'.webp';$('kb').src='../img/ln/a-'+b+'.webp';
  $('ia').classList.toggle('vira',D.esq.includes(a));$('ib').classList.toggle('vira',!D.esq.includes(b));
  $('na').textContent=D.nome[a];$('ua').textContent=D.univ[a];$('nb').textContent=D.nome[b];$('ub').textContent=D.univ[b];
  document.querySelectorAll('.win').forEach(w=>w.textContent=D.venceu);
  la.classList.remove('sai');lb.classList.remove('sai');void $('fx').offsetWidth;$('fx').classList.add('on');
  document.querySelectorAll('.hp i').forEach(i=>i.style.width='100%');
  document.querySelectorAll('.sl').forEach(s=>s.classList.toggle('on',s.dataset.id===a));});
 depois(1500,()=>{const i=$('i'+W),k=$('k'+W);
  if(k.naturalHeight&&i.naturalHeight){const bw=i.clientWidth,bh=i.clientHeight,rh=Math.min(bh,bw*i.naturalHeight/i.naturalWidth);
   k.style.height=(rh*k.naturalHeight/i.naturalHeight)+'px';$('g'+W).classList.add('bate')}
  $('g'+W).classList.add('atk')});
 depois(2150,()=>{$('g'+W).classList.remove('bate')});
 depois(1760,()=>{$('bm').style.left=(L==='b'?72:28)+'%';$('bm').classList.add('on');$('g'+L).classList.add('dor');
  void $('fx').offsetWidth;$('fx').classList.remove('on');void $('fx').offsetWidth;$('fx').classList.add('on');
  document.querySelector('.hp.'+L+' i').style.width='0%';document.querySelector('.hp.'+W+' i').style.width=(45+Math.random()*45)+'%'});
 depois(2150,()=>{vs.classList.add('fim');$('t'+W).classList.add('ganhou')});}
function roda(){const p=D.pares[k++%D.pares.length];poe(p[0],p[1])}
roda();if(!rm)timer=setInterval(()=>{if(Date.now()>trava)roda()},4600);
document.querySelectorAll('.sl[data-id]').forEach(s=>s.addEventListener('click',()=>{let a=s.dataset.id;const C=D.corpo;
 if(!C.includes(a))a=C[Math.floor(Math.random()*C.length)];
 let b;do{b=C[Math.floor(Math.random()*C.length)]}while(D.univ[b]===D.univ[a]);
 trava=Date.now()+7000;poe(a,b,true);document.querySelector('.vs').scrollIntoView({behavior:rm?'auto':'smooth',block:'center'})}));
})();
</script>"""
    return doc(c, "family=Anton&family=Inter+Tight:wght@400;500;600;700&family=Press+Start+2P", css, corpo, js)


# =====================================================================  JOAO AGENTS (paleta JGA)
def joao(c):
    pt = c["lang"].startswith("pt")
    T = (lambda p, e: p if pt else e)
    css = r"""
:root{--bg:#0B0B0C;--ink:#F6F5F3;--sub:#A9A49C;--ac:#F7A04A;--ac2:#FFD08A;--ok:#F7A04A;--card:#141414;--line:#262421;--icbg:rgba(247,160,74,.12);--of-bg:#121212;--pulso:rgba(229,120,27,.5);--r:16px}
body{font-family:'IBM Plex Sans',sans-serif;background:radial-gradient(80% 42% at 50% 0,#2a1a0c 0,transparent 72%),var(--bg)}
.prata{background:linear-gradient(180deg,#fff 0,#d9d6d0 55%,#9c978f 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.topo{text-align:center}
.av{position:relative;width:118px;height:118px;margin:8px auto 16px}
.av:before{content:"";position:absolute;inset:-3px;border-radius:50%;background:linear-gradient(140deg,#FFD08A,#F7A04A 45%,#E5781B);box-shadow:0 0 40px rgba(247,160,74,.35)}
.av img{position:relative;width:100%;height:100%;border-radius:50%;object-fit:cover;border:4px solid var(--bg);image-rendering:var(--ir,auto)}
.nome{font-weight:600;font-size:26px;letter-spacing:-.5px}
.hd{color:var(--sub);font:500 12.5px 'IBM Plex Mono',monospace;margin-top:4px}
h1{font-weight:300;font-size:clamp(34px,9.6vw,44px);line-height:1.02;letter-spacing:-1.5px;margin:22px 0 0}
h1 em{display:block;font-family:'IBM Plex Serif',serif;font-style:italic;font-weight:500;color:var(--ac);letter-spacing:-1px}
.bio{font-size:15px;line-height:1.55;color:#cfc9c0;max-width:36ch;margin:12px auto 0}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:7px;margin-top:14px}
.chips b{font:500 11.5px 'IBM Plex Mono',monospace;color:var(--ac2);padding:5px 10px;border-radius:999px;border:1px solid rgba(247,160,74,.3);background:rgba(247,160,74,.06)}
.bonus{display:grid;gap:12px;margin-top:28px}
.oferta .k{display:inline-block;font:600 11.5px 'IBM Plex Mono',monospace;color:#1a0d00;background:linear-gradient(100deg,#FFD08A,#F7A04A 45%,#E5781B);padding:4px 9px;border-radius:999px}
.oferta h2{font-weight:600;font-size:23px;letter-spacing:-.5px;line-height:1.15;margin:10px 0 6px}
.oferta p{font-size:14px;line-height:1.5;color:var(--sub)}
.preco{display:flex;align-items:baseline;gap:8px;margin:0 0 12px}
.preco b{font-size:30px;font-weight:600;letter-spacing:-1px}
.preco span{font-size:12.5px;color:var(--sub)}
.cta{background:linear-gradient(100deg,#FFD08A,#F7A04A 45%,#E5781B);color:#1a0d00;font-weight:700}
.bt .tt{font-weight:600}
.jga{position:relative;margin-top:34px;border-radius:22px;padding:22px 18px 18px;background:linear-gradient(160deg,#1b1209,#0f0f10 60%);border:1px solid #3a2612;overflow:hidden}
.jga:after{content:"";position:absolute;right:-60px;top:-60px;width:200px;height:200px;border-radius:50%;background:radial-gradient(closest-side,rgba(247,160,74,.35),transparent);pointer-events:none}
.jga .lg{display:flex;align-items:center;gap:10px;font-weight:700;font-size:20px;letter-spacing:.5px}
.jga .lg svg{width:34px;height:34px}
.jga h2{font-weight:300;font-size:27px;line-height:1.08;letter-spacing:-1px;margin:14px 0 8px}
.jga h2 em{font-family:'IBM Plex Serif',serif;font-style:italic;font-weight:500;color:var(--ac)}
.jga p{font-size:14px;line-height:1.55;color:#cfc9c0}
.jga ul{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 16px}
.jga li{font:500 11.5px 'IBM Plex Mono',monospace;color:#e8e2d8;padding:5px 9px;border-radius:8px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08)}
.jga .acoes{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.jga a{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;gap:7px;padding:13px 10px;border-radius:12px;font-weight:700;font-size:14.5px;text-decoration:none}
.jga a.um{background:linear-gradient(100deg,#FFD08A,#F7A04A 45%,#E5781B);color:#1a0d00}
.jga a.dois{background:#1c1c1c;border:1px solid #333;color:var(--ink)}
.jga a svg{width:18px;height:18px}
@media (min-width:960px){.topo{text-align:left}.av{margin:0 0 20px;width:132px;height:132px}.nome{font-size:30px}
 h1{font-size:76px;letter-spacing:-3px;margin-top:30px}.bio{font-size:18px;margin:18px 0 0;max-width:42ch}.chips{justify-content:flex-start}
 .bonus{margin-top:0}}
"""
    bonus = []
    for b in c["bonus"]:
        tipo = b[0]
        if tipo == "oferta":
            _, k, t, d, lis, preco, sub, cta, u = b
            li = "".join(f"<li>{IC['ok']}{E(x)}</li>" for x in lis)
            pr = f'<div class="preco"><b>{E(preco)}</b><span>{E(sub)}</span></div>' if preco else ""
            bonus.append(f'<div class="oferta rv"><div class="in"><span class="k">{E(k)}</span><h2>{E(t)}</h2><p>{E(d)}</p><ul>{li}</ul>{pr}'
                         f'<a class="cta" href="{E(u)}" target="_blank" rel="noopener">{E(cta)}</a></div></div>')
        else:
            bonus.append(bt(*b[1:]))
    links = "\n".join(bt(*l) for l in c["links"])
    chips = "".join(f"<b>{E(x)}</b>" for x in c["chips"])
    ir = "--ir:pixelated;" if c.get("pixel") else ""
    wa = WA + html.escape(T("Olá! Vi o João Agents e quero saber como a JGA pode me ajudar com IA.", "Hi! I saw João Agents and want to know how JGA can help me with AI."))
    corpo = f"""<main>
<div class="esq">
<header class="topo">
 <div class="av rv" style="{ir}"><img src="{c['av']}" alt="{E(c['titulo'])}" width="118" height="118" fetchpriority="high"></div>
 <div class="nome rv prata" style="--d:.06s">{E(c['titulo'])}</div>
 <div class="hd rv" style="--d:.1s">{E(c['handle'])}</div>
 <h1 class="rv" style="--d:.16s"><span class="prata">{c['h1'][0]}</span><em>{c['h1'][1]}</em></h1>
 <p class="bio rv" style="--d:.22s">{E(c['bio'])}</p>
 <div class="chips rv" style="--d:.28s">{chips}</div>
</header>
</div>
<div class="dir">
<div class="bonus">
{chr(10).join(bonus)}
</div>
<div class="rot rv">{T('Acompanhe', 'Follow along')}</div>
<div class="lista">
{links}
</div>
<section class="jga rv" aria-label="JGA">
 <div class="lg">{JGA_LOGO}JGA</div>
 <h2>{T('Quer isso funcionando <em>na sua empresa?</em>', 'Want this working <em>in your business?</em>')}</h2>
 <p>{T('A JGA é a agência por trás deste perfil. Fazemos site, agente de IA, automação e vídeo com IA, pra empresa ou pra uso pessoal.', 'JGA is the agency behind this profile. We build websites, AI agents, automations and AI video, for companies and for personal projects.')}</p>
 <ul><li>{T('Sites', 'Websites')}</li><li>{T('Agentes de IA', 'AI agents')}</li><li>{T('Atendimento no WhatsApp', 'WhatsApp support')}</li><li>{T('Automações', 'Automations')}</li><li>{T('Vídeo com IA', 'AI video')}</li></ul>
 <div class="acoes"><a class="um" href="{JGA_URL}" target="_blank" rel="noopener">{T('Conhecer a JGA', 'Meet JGA')}</a><a class="dois" href="{wa}" target="_blank" rel="noopener">{IC['wa']}WhatsApp</a></div>
</section>
<footer class="rv">{E(c['rodape'])}<small>© 2026 {E(c['titulo'])} · JGA</small></footer>
</div>
</main>"""
    return doc(c, "family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@300;400;500;600;700&family=IBM+Plex+Serif:ital,wght@1,500", css, corpo)


# ---------------- CONTEUDO (links intocados da v2) ----------------
CONTAS = [
 dict(slug="legendsnerdsbr", lang="pt-BR", titulo="Legends Nerds BR", handle="@legendsnerdsbr", cor="#0b0608", tema="brasa", av="../img/ln-av-pt.webp",
      bio="Marvel, DC, anime, mangá e games: lutas criadas, teorias e curiosidades de todos os universos.",
      destaque=("Vídeos completos no YouTube", "Lutas inteiras, teorias e curiosidades", "https://www.youtube.com/@legendsnerdsbr"),
      ig="https://www.instagram.com/legendsnerdsbr/", tt="https://www.tiktok.com/@legendsnerds_br", tt_h="@legendsnerds_br",
      rodape="Comenta seu personagem e crie sua lenda.", f=legends),
 dict(slug="legendsnerds", lang="en", titulo="Legends Nerds", handle="@legendsnerds", cor="#05070f", tema="volt", av="../img/ln-av-en.webp",
      bio="Marvel, DC, anime, manga and games: original fights, theories and lore from every universe.",
      destaque=("Full videos on YouTube", "Whole fights, theories and lore", "https://www.youtube.com/@legendsnerdstv"),
      ig="https://www.instagram.com/legendsnerds/", tt="https://www.tiktok.com/@legends.nerds", tt_h="@legends.nerds",
      rodape="Comment your character, create your legend.", f=legends),
 dict(slug="psicovibes", lang="pt-BR", titulo="PsicoVibes", handle="@psicovibes1998", cor="#0C0D0A",
      bio="Mentalidade masculina, autoconhecimento e filosofia pra homem que quer se entender de verdade.",
      foto="../img/psicovibes.jpg",
      ebook=("../img/ebook.jpg", "A Mente Sombria Vol. 2", "Quando ela te procura: o plano de 7 dias pra se reconstruir sem joguinho.", "R$ 19,90", "Quero o guia", "https://pay.kiwify.com.br/tXx7Mns"),
      yt="https://www.youtube.com/@PsicoVibes-n8q", sp="https://open.spotify.com/show/3v9RYAOCmR3d105s5mHtwy",
      ig="https://www.instagram.com/psicovibes1998/", tt="https://www.tiktok.com/@psicovibes_yt",
      rodape="Conteúdo informativo, não substitui acompanhamento psicológico.", f=psicovibes),
 dict(slug="joaoagents", lang="en", titulo="João Agents", handle="@joao.alves.gabriel_ai", cor="#0B0B0C", av="../img/joaoagents-foto.webp",
      bio="I build real AI agents with Claude Code. Screen, errors and results, no hype.", chips=["Claude Code", "AI agents", "Automation"],
      h1=("Real AI agents.", "Built on screen."),
      bonus=[("oferta", "AI Agent Office Kit", "Build a 3D office of AI agents", "25 agents working in one visual office, ready to set up on your machine.",
              ["The full office, step by step", "Pay once, keep it forever", "Instant download"], "$19", "one time", "Get the kit", "https://lendasgringo.gumroad.com/l/myeirv"),
             ("bt", "bell", "Join the waitlist", "Get the next kit first", "https://gojira1998.github.io/joaoagents/en/#waitlist")],
      links=[("yt", "YouTube", "Full videos", "https://www.youtube.com/@joaoagents"),
             ("ig", "Instagram", "@joao.alves.gabriel_ai", "https://www.instagram.com/joao.alves.gabriel_ai/"),
             ("tt", "TikTok", "@joaogabriel.ai", "https://www.tiktok.com/@joaogabriel.ai")],
      rodape="25 agents, one visual office.", f=joao),
 dict(slug="joaoagentsbr", lang="pt-BR", titulo="João Agents IA BR", handle="@gojira.ai.1998", cor="#0B0B0C", av="../img/jabr-av.webp",
      bio="Automação de verdade com IA. Mostro a tela, o erro e o resultado, sem guru.", chips=["Agentes de IA", "Claude Code", "YouTube com IA"],
      h1=("Automação com IA.", "Na tela, sem guru."),
      bonus=[("oferta", "PDF", "Do nicho ao canal monetizado", "O método inteiro, em ordem: escolher o nicho, produzir com IA e chegar na monetização.",
              ["Passo a passo na ordem certa", "O que usar em cada etapa", "Pra ler no celular"], "", "", "Quero o PDF", "https://gojira1998.github.io/joaoagents/#pdf-youtube")],
      links=[("yt", "YouTube", "Agentes, automação e renda com IA", "https://www.youtube.com/@joaoagentsiabr"),
             ("ig", "Instagram", "@gojira.ai.1998", "https://www.instagram.com/gojira.ai.1998/"),
             ("tt", "TikTok", "@gojira.ia_", "https://www.tiktok.com/@gojira.ia_")],
      rodape="Sem guru: tela, erro e resultado.", f=joao),
]

for c in CONTAS:
    os.makedirs(c["slug"], exist_ok=True)
    open(os.path.join(c["slug"], "index.html"), "w", encoding="utf-8").write(c["f"](c))
    print("ok", c["slug"])
idx = "".join(f'<li><a href="{c["slug"]}/">{E(c["titulo"])}</a></li>' for c in CONTAS)
open("index.html", "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>links</title><meta name="robots" content="noindex"><body style="font-family:system-ui;padding:40px"><ul>{idx}</ul></body></html>')
open(".nojekyll", "w").write("")
