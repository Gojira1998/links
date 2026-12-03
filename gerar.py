"""Gera as 5 paginas de links (link na bio). py -X utf8 gerar.py  -> <slug>/index.html + index.html raiz.
v2 (02/12): camadas da capa v9 aprovada (fundo com textura, forma gigante, marcas d'agua, objetos atras e na frente,
desfoque e nevoa) + movimento leve (parallax, particulas, brilho que respira, cascata, toque nos botoes).
Imagens em img/ (geradas no Creative Hub 4 e comprimidas por prep_img.py)."""
import os, html, random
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
ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------------- CONTEUDO (links intocados) ----------------
CONTAS = [
 dict(slug="legendsnerdsbr", lang="pt-BR", titulo="Legends Nerds BR", handle="@legendsnerdsbr",
      bio="Lutas, teorias e curiosidades do universo nerd.", chips=["Anime", "Dragon Ball", "Yu-Gi-Oh", "Marvel"],
      mono="LN", tema="brasa", destaque=("yt", "Vídeos completos no YouTube", "Lutas inteiras, teorias e curiosidades", "https://www.youtube.com/@legendsnerdsbr"),
      links=[("ig", "Instagram", "@legendsnerdsbr", "https://www.instagram.com/legendsnerdsbr/"),
             ("tt", "TikTok", "@legendsnerds_br", "https://www.tiktok.com/@legendsnerds_br")],
      rodape="Comenta seu personagem e crie sua lenda."),
 dict(slug="legendsnerds", lang="en", titulo="Legends Nerds", handle="@legendsnerds",
      bio="Fights, theories and lore from the nerd universe.", chips=["Anime", "Dragon Ball", "Yu-Gi-Oh", "Marvel"],
      mono="LN", tema="volt", destaque=("yt", "Full videos on YouTube", "Whole fights, theories and lore", "https://www.youtube.com/@legendsnerdstv"),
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
      mono="JA", tema="cromo",
      destaque=("yt", "Vídeos no YouTube", "Agentes, automação e renda com IA", "https://www.youtube.com/@joaoagentsiabr"),
      links=[("pdf", "PDF: do nicho ao canal monetizado", "O método inteiro, em ordem", "https://gojira1998.github.io/joaoagents/#pdf-youtube"),
             ("ig", "Instagram", "@gojira.ai.1998", "https://www.instagram.com/gojira.ai.1998/"),
             ("tt", "TikTok", "@gojira.ia_", "https://www.tiktok.com/@gojira.ia_")],
      rodape="Sem guru: tela, erro e resultado."),
]

# ---------------- DIRECAO DE ARTE POR CONTA ----------------
# objs: (src, left%, top px, largura px, rot, blur px, camada 'b'|'f', duracao s)
def heart_svg(c1, c2, w, broken=False):
    crack = '<path d="M50 30 L44 46 L54 56 L46 72" fill="none" stroke="#3a0a14" stroke-width="3.5" stroke-linejoin="round"/>' if broken else ""
    return (f'<svg viewBox="0 0 100 92" width="{w}" height="{w * .92:.0f}"><defs><radialGradient id="h{c1[1:]}{w}" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs>'
            f'<path d="M50 88 C 18 66 2 48 4 28 C 6 10 22 2 34 4 C 42 5 47 10 50 16 C 53 10 58 5 66 4 C 78 2 94 10 96 28 C 98 48 82 66 50 88Z" fill="url(#h{c1[1:]}{w})"/>'
            f'<ellipse cx="28" cy="22" rx="11" ry="6" fill="#fff" opacity=".55" transform="rotate(-30 28 22)"/>{crack}</svg>')

def orb(c1, c2, w):
    return f'<span class="orb" style="width:{w}px;height:{w}px;background:radial-gradient(circle at 32% 28%,#fff 0 6%,{c1} 22%,{c2} 78%)"></span>'

def term_card(w):
    return (f'<svg viewBox="0 0 120 78" width="{w}" height="{w * .65:.0f}"><rect x="1" y="1" width="118" height="76" rx="9" fill="rgba(6,22,18,.82)" stroke="#5cf2c0" stroke-opacity=".55"/>'
            '<circle cx="11" cy="10" r="2.6" fill="#ff6b6b"/><circle cx="19" cy="10" r="2.6" fill="#ffd166"/><circle cx="27" cy="10" r="2.6" fill="#5cf2c0"/>'
            '<rect x="10" y="24" width="46" height="5" rx="2.5" fill="#5cf2c0"/><rect x="60" y="24" width="30" height="5" rx="2.5" fill="#5cf2c0" opacity=".45"/>'
            '<rect x="16" y="36" width="70" height="5" rx="2.5" fill="#e6f7f1" opacity=".55"/><rect x="16" y="48" width="52" height="5" rx="2.5" fill="#e6f7f1" opacity=".35"/>'
            '<rect x="10" y="60" width="8" height="6" rx="1" fill="#5cf2c0"/></svg>')

def cube(w, cor="#5cf2c0"):
    return (f'<svg viewBox="0 0 100 100" width="{w}" height="{w}"><g fill="none" stroke="{cor}" stroke-width="2.4" stroke-linejoin="round">'
            '<path d="M50 8 L88 28 L88 72 L50 92 L12 72 L12 28Z"/><path d="M12 28 L50 48 L88 28 M50 48 L50 92"/></g>'
            f'<path d="M50 8 L88 28 L50 48 L12 28Z" fill="{cor}" opacity=".18"/></svg>')

def bubble(w, cor):
    return (f'<svg viewBox="0 0 100 80" width="{w}" height="{w * .8:.0f}"><path d="M14 4 H86 A12 12 0 0 1 98 16 V50 A12 12 0 0 1 86 62 H40 L22 78 L24 62 H14 A12 12 0 0 1 2 50 V16 A12 12 0 0 1 14 4Z" fill="rgba(255,255,255,.55)" stroke="rgba(255,255,255,.9)" stroke-width="2"/>'
            f'<circle cx="32" cy="33" r="6" fill="{cor}"/><circle cx="50" cy="33" r="6" fill="{cor}" opacity=".7"/><circle cx="68" cy="33" r="6" fill="{cor}" opacity=".45"/></svg>')

ARTE = {
 "brasa": dict(
    fontes="family=Anton&family=Inter+Tight:wght@400;500;600;700", tit="'Anton',sans-serif", txt="'Inter Tight',sans-serif",
    vars="--bg:#0a0610;--ink:#fff3e6;--sub:#e9cbb4;--ac:#ff5a1f;--ac2:#ffc53d;--ac3:#e3203b;--glass:rgba(24,10,14,.66);--line:rgba(255,160,100,.26);--hero-ink:#1a0703",
    bg="../img/ln-bg-pt.webp", av="../img/ln-av-pt.webp", forma="disco", forma_img="../img/ln-bg-pt.webp", badge="BR",
    dust=["#ffc53d", "#ff7a2e", "#fff1d6"], dust_modo="sobe",
    objs=[("../img/ln-o-card.webp", 4, 30, 74, -18, 1, "b", 7), ("../img/ln-o-cristal.webp", 80, 18, 56, 14, 1.5, "b", 6),
          ("../img/ln-o-pad.webp", 76, 196, 92, 12, 0, "b", 8), ("../img/ln-o-d20.webp", -7, 190, 92, -10, 1.5, "f", 6.5),
          ("../img/ln-o-card.webp", 79, 236, 100, 22, 5, "f", 9)],
    wm="halftone"),
 "volt": dict(
    fontes="family=Anton&family=Inter+Tight:wght@400;500;600;700", tit="'Anton',sans-serif", txt="'Inter Tight',sans-serif",
    vars="--bg:#05070f;--ink:#eef4ff;--sub:#b9c4e6;--ac:#36e0ff;--ac2:#a98bff;--ac3:#7a4dff;--glass:rgba(8,10,28,.66);--line:rgba(120,170,255,.24);--hero-ink:#050814",
    bg="../img/ln-bg-en.webp", av="../img/ln-av-en.webp", forma="disco", forma_img="../img/ln-bg-en.webp",
    dust=["#36e0ff", "#a98bff", "#e8f6ff"], dust_modo="sobe",
    objs=[("../img/ln-o-card-en.webp", 3, 28, 74, -16, 1, "b", 7), ("../img/ln-o-cristal-en.webp", 81, 16, 56, 12, 1.5, "b", 6),
          ("../img/ln-o-pad.webp", 77, 198, 92, 10, 0, "b", 8), ("../img/ln-o-d20-en.webp", -7, 190, 92, -12, 1.5, "f", 6.5),
          ("../img/ln-o-card-en.webp", 79, 236, 100, 20, 5, "f", 9)],
    wm="halftone"),
 "vinho": dict(
    fontes="family=Playfair+Display:ital,wght@0,700;0,800;1,600&family=Inter:wght@400;500;600;700", tit="'Playfair Display',serif", txt="'Inter',sans-serif",
    vars="--bg:#1c040b;--ink:#fff3f1;--sub:#f2c6cd;--ac:#ff8fa3;--ac2:#ffd0d8;--ac3:#c2344f;--glass:rgba(40,6,18,.62);--line:rgba(255,170,190,.24);--hero-ink:#3b0a17",
    bg="../img/pv-bg.webp", av="../img/psicovibes.jpg", forma="coracao", forma_img="../img/pv-tex.webp",
    dust=["#ff8fa3", "#ffd0d8", "#ffffff"], dust_modo="cai",
    objs=[("../img/pv-rosa.webp", -8, 40, 96, -24, 1, "b", 8), ("svg:" + heart_svg("#ff7a90", "#b0122e", 46, True), 82, 26, 46, 14, 0, "b", 6),
          ("svg:" + heart_svg("#ff9fb0", "#c2344f", 30), 12, 196, 30, -12, 1, "b", 5), ("../img/pv-cel.webp", 76, 170, 104, 16, 0, "b", 7.5),
          ("../img/pv-petalas.webp", -10, 244, 120, 8, 4, "f", 9), ("svg:" + heart_svg("#ff7a90", "#a80f2a", 64, True), 82, 262, 64, -8, 3, "f", 6.5)],
    wm="coracoes"),
 "terminal": dict(
    fontes="family=Space+Grotesk:wght@500;700&family=JetBrains+Mono:wght@400;600", tit="'Space Grotesk',sans-serif", txt="'JetBrains Mono',monospace",
    vars="--bg:#030c0a;--ink:#e6f7f1;--sub:#9cc3b6;--ac:#5cf2c0;--ac2:#b8ffe6;--ac3:#16a37a;--glass:rgba(4,20,16,.70);--line:rgba(92,242,192,.22);--hero-ink:#02130d",
    bg="../img/ja-bg.webp", av="../img/joaoagents.png", forma="janela", forma_img="../img/ja-bg.webp",
    dust=["#5cf2c0", "#b8ffe6"], dust_modo="bits",
    objs=[("svg:" + term_card(96), -4, 34, 96, -9, .5, "b", 7), ("svg:" + cube(52), 84, 22, 52, 0, 1, "b", 9),
          ("orb:#b8ffe6:#0f6b52:30", 10, 214, 30, 0, 1, "b", 5), ("svg:" + term_card(84), 78, 186, 84, 10, 0, "b", 8),
          ("svg:" + cube(84), -6, 246, 84, 0, 4, "f", 10), ("orb:#b8ffe6:#16a37a:64", 84, 262, 64, 0, 3, "f", 6)],
    wm="grade"),
 "cromo": dict(
    fontes="family=Archivo:wdth,wght@100..125,500..900&family=Inter:wght@400;500;600;700", tit="'Archivo',sans-serif", txt="'Inter',sans-serif",
    vars="--bg:#e8ecf4;--ink:#0a0f1f;--sub:#4a5470;--ac:#2f4bff;--ac2:#c8f53a;--ac3:#1a2a99;--glass:rgba(255,255,255,.72);--line:rgba(20,30,70,.12);--hero-ink:#ffffff",
    bg="../img/jabr-bg.webp", av="../img/jabr-av.webp", forma="balao", forma_img="../img/jabr-tex.webp",
    dust=["#2f4bff", "#c8f53a", "#ffffff"], dust_modo="flutua",
    objs=[("svg:" + bubble(84, "#2f4bff"), -4, 30, 84, -8, .5, "b", 7), ("orb:#ffffff:#8a93a8:44", 84, 24, 44, 0, 1, "b", 6),
          ("svg:" + bubble(70, "#7da600"), 80, 186, 70, 6, 0, "b", 8), ("orb:#f4ffd0:#9cc414:26", 14, 210, 26, 0, 1, "b", 5),
          ("orb:#ffffff:#6d7794:78", -8, 250, 78, 0, 4, "f", 9), ("orb:#c9d3ff:#2f4bff:56", 86, 264, 56, 0, 3, "f", 6.5)],
    wm="aneis"),
}

# ---------------- CSS BASE ----------------
BASE = r"""*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;background:var(--bg);overflow-x:clip}
body{min-height:100vh;min-height:100dvh;color:var(--ink);font-family:__TXT__;background:var(--bg);overflow-x:hidden;-webkit-tap-highlight-color:transparent}
img{display:block}
/* L0 fundo com textura (imagem) */
.scene{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.bgw{position:absolute;inset:-6%;will-change:transform}
.bgw img{width:100%;height:100%;object-fit:cover;animation:drift 38s ease-in-out infinite alternate}
@keyframes drift{from{transform:scale(1.06) translate3d(0,0,0)}to{transform:scale(1.14) translate3d(-1.5%,-2%,0)}}
.tone{position:absolute;inset:0}
.wm{position:absolute;inset:0;will-change:transform}
.dust i{position:absolute;bottom:-10px;border-radius:50%;opacity:0;animation:sobe linear infinite}
@keyframes sobe{0%{transform:translate3d(0,0,0);opacity:0}12%{opacity:var(--o)}80%{opacity:var(--o)}100%{transform:translate3d(var(--dx),-105vh,0);opacity:0}}
@keyframes cai{0%{transform:translate3d(0,-10vh,0) rotate(0);opacity:0}12%{opacity:var(--o)}85%{opacity:var(--o)}100%{transform:translate3d(var(--dx),110vh,0) rotate(220deg);opacity:0}}
.grain{position:fixed;inset:-50%;z-index:30;pointer-events:none;opacity:.06;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
main{position:relative;z-index:2;overflow-x:clip;width:100%;max-width:440px;margin:0 auto;padding:max(14px,env(safe-area-inset-top)) 18px 40px}
/* PALCO: forma gigante + objetos + avatar */
.stage{position:relative;height:300px;margin:0 -18px 4px}
.lyr{position:absolute;inset:0;will-change:transform}
.forma{position:absolute;left:50%;top:16px;width:264px;height:264px;margin-left:-132px}
.ring{position:absolute;left:50%;top:50%;border-radius:50%;transform:translate(-50%,-50%)}
.glow{position:absolute;left:50%;top:150px;width:230px;height:230px;margin:-115px 0 0 -115px;border-radius:50%;background:radial-gradient(closest-side,var(--glowc,rgba(255,140,60,.75)),transparent);filter:blur(14px);animation:breath 4.6s ease-in-out infinite}
@keyframes breath{0%,100%{opacity:.55;transform:scale(.92)}50%{opacity:1;transform:scale(1.08)}}
.av{position:absolute;left:50%;top:150px;width:136px;height:136px;margin:-68px 0 0 -68px;border-radius:50%;overflow:hidden;z-index:3;animation:pop .8s cubic-bezier(.2,1.3,.4,1) both}
.av img{width:100%;height:100%;object-fit:cover}
.av.px img{image-rendering:pixelated}
@keyframes pop{from{transform:scale(.6);opacity:0}to{transform:none;opacity:1}}
.ob{position:absolute;z-index:2}
.ob>span,.ob>img{display:block;animation:boia var(--t) ease-in-out infinite alternate}
.ob img{width:100%;height:auto}
.ob.f{z-index:5}
.orb{display:block;border-radius:50%;box-shadow:inset -6px -8px 16px rgba(0,0,0,.25),0 10px 24px rgba(0,0,0,.28)}
@keyframes boia{from{transform:translate3d(0,-7px,0) rotate(var(--r))}to{transform:translate3d(0,9px,0) rotate(calc(var(--r) + 6deg))}}
.fog{position:absolute;left:-20px;right:-20px;bottom:-26px;height:110px;z-index:4;pointer-events:none}
/* TEXTO */
header{text-align:center;margin-bottom:22px;position:relative;z-index:6}
h1{position:relative;z-index:6;font-family:__TIT__;white-space:nowrap;line-height:1;display:block;margin:0 auto 8px}
h1 .tag{display:inline-block;vertical-align:.5em}
.hd{color:var(--sub);font-size:14px;font-weight:500;margin-bottom:12px}
.bio{font-size:15.5px;line-height:1.5;max-width:340px;margin:0 auto 14px;text-wrap:balance}
.chips{display:flex;flex-wrap:wrap;gap:7px;justify-content:center}
.chip{font-size:12px;font-weight:600;padding:5px 11px;border-radius:999px;border:1px solid var(--line);background:var(--glass);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
/* BOTOES */
nav{display:flex;flex-direction:column;gap:12px;position:relative;z-index:6}
.btn{position:relative;overflow:hidden;display:flex;align-items:center;gap:14px;padding:14px 16px;color:inherit;text-decoration:none;background:var(--glass);border:1px solid var(--line);border-radius:16px;-webkit-backdrop-filter:blur(12px) saturate(1.3);backdrop-filter:blur(12px) saturate(1.3);transition:transform .22s cubic-bezier(.2,.8,.2,1),box-shadow .22s ease,border-color .22s ease}
.btn:before{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.28) 48%,transparent 66%);transform:translateX(-120%);transition:transform .7s ease;pointer-events:none}
.btn:hover:before,.btn:focus-visible:before{transform:translateX(120%)}
.btn:hover{transform:translateY(-3px);border-color:var(--ac)}
.btn:active{transform:scale(.97);transition-duration:.08s}
.btn .ic{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;flex:none;transition:transform .3s cubic-bezier(.2,1.4,.4,1)}
.btn:hover .ic{transform:rotate(-8deg) scale(1.08)}
.btn .ic svg{width:24px;height:24px}
.btn .tx{flex:1;min-width:0}
.btn .tt{display:block;font-weight:700;font-size:16px;line-height:1.25}
.btn .ds{display:block;font-size:13px;color:var(--sub);margin-top:2px}
.btn .ar{width:20px;height:20px;flex:none;opacity:.75;transition:transform .2s ease}
.btn:hover .ar{transform:translate(3px,-3px);opacity:1}
.btn.hero{padding:18px;border:0}
.btn.hero .tt{font-size:17.5px}
.rip{position:absolute;border-radius:50%;background:rgba(255,255,255,.45);transform:scale(0);animation:rip .6s ease-out forwards;pointer-events:none}
@keyframes rip{to{transform:scale(1);opacity:0}}
.sec{font-size:13px;font-weight:600;color:var(--sub);margin:20px 4px 0}
footer{text-align:center;color:var(--sub);font-size:12.5px;line-height:1.5;margin-top:30px;position:relative;z-index:6}
footer small{display:block;opacity:.75;margin-top:6px;font-size:11px}
/* cascata */
.rv{opacity:0;transform:translateY(14px);animation:rv .7s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes rv{to{opacity:1;transform:none}}
.btn:focus-visible,.eb:focus-visible{outline:3px solid var(--ac);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}.rv{opacity:1;transform:none}.dust{display:none}}
"""

TEMA_CSS = {
 "brasa": """
.tone{background:linear-gradient(180deg,rgba(10,6,16,.55) 0%,rgba(10,6,16,.35) 30%,rgba(10,6,16,.78) 62%,rgba(10,6,16,.92) 100%)}
.forma{border-radius:50%;background:var(--fimg) 50% 62%/200% auto;box-shadow:0 30px 70px rgba(255,80,20,.35),inset 0 0 0 6px rgba(255,243,230,.18)}
.forma:after{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 50% 30%,rgba(255,220,160,.35),transparent 65%),radial-gradient(circle,transparent 55%,rgba(10,6,16,.55))}
.ring.r1{width:316px;height:316px;border:2px solid rgba(255,90,31,.6);-webkit-mask:linear-gradient(180deg,transparent 0 22%,#000 50%)}
.ring.r2{width:372px;height:372px;border:1.5px dashed rgba(255,197,61,.35);animation:gira 60s linear infinite}
@keyframes gira{to{transform:translate(-50%,-50%) rotate(360deg)}}
.av{width:164px;height:164px;margin:-82px 0 0 -82px;top:148px;box-shadow:0 0 0 4px #0a0610,0 0 0 7px var(--ac),0 22px 50px rgba(0,0,0,.6)}
.glow{--glowc:rgba(255,110,40,.8)}
.fog{background:radial-gradient(60% 100% at 50% 100%,rgba(10,6,16,.95),transparent 75%)}
h1{font-size:50px;letter-spacing:.5px;text-transform:uppercase;color:var(--ink);text-shadow:3px 3px 0 var(--ac3),0 0 26px rgba(255,90,31,.45)}
h1 .tag{font:700 15px/1 'Inter Tight';letter-spacing:.5px;background:var(--ac2);color:#1a0703;padding:5px 7px 4px;border-radius:6px;margin-left:6px;text-shadow:none;transform:rotate(-6deg)}
.btn{border-radius:6px 18px 6px 18px}
.btn .ic{background:rgba(255,90,31,.14);color:var(--ac2);border-radius:4px 12px 4px 12px}
.btn.hero{background:linear-gradient(115deg,var(--ac2),var(--ac) 55%,var(--ac3));color:var(--hero-ink);box-shadow:0 16px 40px rgba(255,90,31,.38)}
.btn.hero:after{content:"";position:absolute;inset:0;background:radial-gradient(rgba(26,7,3,.22) 1.2px,transparent 1.6px) 0 0/7px 7px;-webkit-mask:linear-gradient(90deg,transparent 40%,#000);pointer-events:none}
.btn.hero .ds{color:#4a1606}.btn.hero .ic{background:#1a0703;color:var(--ac2)}
""",
 "volt": """
.tone{background:linear-gradient(180deg,rgba(5,7,15,.55) 0%,rgba(5,7,15,.35) 30%,rgba(5,7,15,.78) 62%,rgba(5,7,15,.92) 100%)}
.forma{border-radius:50%;background:var(--fimg) 50% 62%/200% auto;box-shadow:0 30px 70px rgba(54,224,255,.28),inset 0 0 0 6px rgba(238,244,255,.16)}
.forma:after{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 50% 30%,rgba(190,240,255,.3),transparent 65%),radial-gradient(circle,transparent 55%,rgba(5,7,15,.55))}
.ring.r1{width:316px;height:316px;border:2px solid rgba(54,224,255,.6);-webkit-mask:linear-gradient(180deg,transparent 0 22%,#000 50%)}
.ring.r2{width:372px;height:372px;border:1.5px dashed rgba(169,139,255,.4);animation:gira 60s linear infinite}
@keyframes gira{to{transform:translate(-50%,-50%) rotate(360deg)}}
.av{width:164px;height:164px;margin:-82px 0 0 -82px;top:148px;box-shadow:0 0 0 4px #05070f,0 0 0 7px var(--ac),0 22px 50px rgba(0,0,0,.6)}
.glow{--glowc:rgba(54,200,255,.75)}
.fog{background:radial-gradient(60% 100% at 50% 100%,rgba(5,7,15,.95),transparent 75%)}
h1{font-size:56px;letter-spacing:.5px;text-transform:uppercase;color:var(--ink);text-shadow:3px 3px 0 var(--ac3),0 0 26px rgba(54,224,255,.45)}
.btn{border-radius:6px 18px 6px 18px}
.btn .ic{background:rgba(54,224,255,.12);color:var(--ac);border-radius:4px 12px 4px 12px}
.btn.hero{background:linear-gradient(115deg,var(--ac),#7fc4ff 50%,var(--ac2));color:var(--hero-ink);box-shadow:0 16px 40px rgba(54,224,255,.3)}
.btn.hero:after{content:"";position:absolute;inset:0;background:radial-gradient(rgba(5,8,20,.2) 1.2px,transparent 1.6px) 0 0/7px 7px;-webkit-mask:linear-gradient(90deg,transparent 40%,#000);pointer-events:none}
.btn.hero .ds{color:#14203f}.btn.hero .ic{background:#050814;color:var(--ac)}
""",
 "vinho": """
.tone{background:linear-gradient(180deg,rgba(28,4,11,.35) 0%,rgba(28,4,11,.5) 26%,rgba(28,4,11,.78) 40%,rgba(28,4,11,.86) 60%,rgba(28,4,11,.94) 100%)}
.bgw img{filter:blur(2.5px) saturate(1.15)}
.forma{width:290px;height:267px;margin-left:-145px;top:22px}
.forma svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 28px 50px rgba(194,52,79,.45))}
.ring{display:none}
.av{top:146px;box-shadow:0 0 0 4px rgba(255,243,241,.9),0 0 0 9px rgba(255,143,163,.35),0 24px 50px rgba(0,0,0,.55)}
.glow{--glowc:rgba(255,120,150,.7);top:146px}
.fog{background:radial-gradient(60% 100% at 50% 100%,rgba(28,4,11,.92),transparent 75%)}
h1{font-size:50px;font-weight:800;letter-spacing:-.5px;color:var(--ink);text-shadow:0 2px 24px rgba(255,143,163,.35)}
.btn{border-radius:20px}
.btn .ic{background:rgba(255,143,163,.16);color:var(--ac2);border-radius:50%}
.btn.hero{background:linear-gradient(120deg,#ff9fb0,#e0405f);color:#fff;box-shadow:0 16px 40px rgba(224,64,95,.4)}
.btn.hero .ds{color:#ffe3e8}.btn.hero .ic{background:#3b0a17;color:#ff9fb0}
.eb{position:relative;display:flex;gap:14px;align-items:center;padding:16px 16px 16px 118px;min-height:150px;margin-top:34px;border-radius:22px;background:linear-gradient(135deg,#fff6f2,#ffdfe4);color:#3b0a17;text-decoration:none;box-shadow:0 24px 60px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.6) inset;transition:transform .25s cubic-bezier(.2,.8,.2,1)}
.eb:hover{transform:translateY(-4px)}.eb:active{transform:scale(.98)}
.eb .cv{position:absolute;left:14px;bottom:14px;width:96px;transform:rotate(-7deg);transform-origin:bottom left;transition:transform .35s cubic-bezier(.2,1.3,.4,1)}
.eb:hover .cv{transform:rotate(-3deg) translateY(-6px) scale(1.04)}
.eb .cv img{width:100%;border-radius:7px;box-shadow:0 16px 30px rgba(59,10,23,.5)}
.eb .cv:after{content:"";position:absolute;inset:0;border-radius:7px;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.5) 50%,transparent 65%) -100% 0/250% 100% no-repeat;animation:brilho 4.5s ease-in-out infinite}
@keyframes brilho{0%,60%{background-position:-100% 0}100%{background-position:150% 0}}
.eb .k{display:block;font-size:12.5px;font-weight:700;color:#c2344f}
.eb .n{display:block;font-family:'Playfair Display',serif;font-weight:800;font-size:21px;line-height:1.12;margin:3px 0 5px}
.eb .d{display:block;font-size:13px;line-height:1.4;color:#6b3240}
.eb .p{display:inline-flex;align-items:center;gap:8px;margin-top:10px;font-weight:700;font-size:14px;background:#3b0a17;color:#fff6f2;padding:9px 14px;border-radius:999px;animation:pulso 2.8s ease-in-out infinite}
@keyframes pulso{0%,100%{box-shadow:0 0 0 0 rgba(194,52,79,.45)}50%{box-shadow:0 0 0 8px rgba(194,52,79,0)}}
""",
 "terminal": """
.tone{background:linear-gradient(180deg,rgba(3,12,10,.5) 0%,rgba(3,12,10,.45) 26%,rgba(3,12,10,.78) 40%,rgba(3,12,10,.88) 60%,rgba(3,12,10,.95) 100%)}
.bgw img{filter:blur(1.5px)}
.forma{width:290px;height:228px;margin-left:-145px;top:36px;border-radius:16px;background:var(--fimg) 50% 40%/170% auto;border:1px solid rgba(92,242,192,.45);box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 50px rgba(92,242,192,.22);transform:perspective(700px) rotateX(10deg);overflow:hidden}
.forma:before{content:"";position:absolute;left:0;right:0;top:0;height:26px;background:rgba(3,12,10,.85);border-bottom:1px solid rgba(92,242,192,.3)}
.forma i{position:absolute;top:9px;width:9px;height:9px;border-radius:50%;z-index:1}
.forma:after{content:"";position:absolute;inset:26px 0 0;background:repeating-linear-gradient(0deg,rgba(3,12,10,.28) 0 2px,transparent 2px 4px),linear-gradient(180deg,transparent 40%,rgba(3,12,10,.7));animation:scan 7s linear infinite}
@keyframes scan{to{background-position:0 40px,0 0}}
.ring.r1{width:330px;height:268px;border-radius:22px;border:1px solid rgba(92,242,192,.28);top:160px}
.ring.r2{display:none}
.av{border-radius:22px;top:160px;width:128px;height:128px;margin:-64px 0 0 -64px;box-shadow:0 0 0 2px var(--ac),0 0 0 7px rgba(3,12,10,.85),0 0 46px rgba(92,242,192,.5)}
.glow{--glowc:rgba(92,242,192,.6);top:160px}
.fog{background:radial-gradient(60% 100% at 50% 100%,rgba(3,12,10,.95),transparent 75%)}
h1{font-size:46px;font-weight:700;letter-spacing:-1.5px;color:var(--ink)}
h1:after{content:"_";color:var(--ac);animation:bl 1s steps(1) infinite}
@keyframes bl{50%{opacity:0}}
.bio:before{content:"> ";color:var(--ac)}
.bio{font-size:14px}
.chip{color:var(--ac)}
.btn{border-radius:12px}
.btn .ic{background:rgba(92,242,192,.1);color:var(--ac);border:1px solid rgba(92,242,192,.25)}
.btn .tt{font-family:'Space Grotesk',sans-serif}
.btn.hero{background:linear-gradient(120deg,#8ff8d4,var(--ac) 45%,#2fd69e);color:var(--hero-ink);box-shadow:0 16px 44px rgba(92,242,192,.3)}
.btn.hero .ds{color:#0b4a34}.btn.hero .ic{background:#02130d;color:var(--ac);border:0}
""",
 "cromo": """
.tone{background:linear-gradient(180deg,rgba(232,236,244,.25) 0%,rgba(232,236,244,.2) 28%,rgba(232,236,244,.82) 56%,rgba(232,236,244,.95) 100%)}
.forma{width:286px;height:250px;margin-left:-143px;top:26px}
.forma svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 28px 44px rgba(47,75,255,.35))}
.ring.r1{width:330px;height:330px;border:1.5px solid rgba(47,75,255,.35);-webkit-mask:linear-gradient(180deg,transparent 0 20%,#000 55%)}
.ring.r2{width:390px;height:390px;border:1px solid rgba(10,15,31,.12)}
.av{top:150px;box-shadow:0 0 0 4px #fff,0 0 0 7px var(--ac2),0 22px 46px rgba(10,15,31,.35)}
.glow{--glowc:rgba(200,245,58,.85);top:150px}
.fog{background:radial-gradient(60% 100% at 50% 100%,rgba(232,236,244,.95),transparent 75%)}
h1{font-size:38px;font-weight:900;font-stretch:125%;letter-spacing:-1px;color:var(--ink)}
h1 .tag{font:800 14px/1 'Inter';background:var(--ac2);color:var(--ink);padding:6px 8px 5px;border-radius:8px;margin-left:6px;transform:rotate(-4deg)}
.chip{background:rgba(255,255,255,.75);color:var(--ink)}
.btn{border-radius:18px;box-shadow:0 2px 0 rgba(10,15,31,.04),0 10px 30px rgba(10,15,31,.06)}
.btn:hover{box-shadow:0 16px 36px rgba(47,75,255,.16)}
.btn:before{background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.9) 48%,transparent 66%)}
.btn .ic{background:#eef1ff;color:var(--ac)}
.btn.hero{background:linear-gradient(120deg,#4a63ff,var(--ac) 50%,var(--ac3));color:#fff;box-shadow:0 18px 40px rgba(47,75,255,.35)}
.btn.hero .ds{color:#d3dbff}.btn.hero .ic{background:var(--ac2);color:var(--ink)}
.rip{background:rgba(47,75,255,.25)}
""",
}

JS = r"""<script>
(()=>{const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const h=document.querySelector('h1');const fit=()=>{if(!h)return;h.style.fontSize='';let s=parseFloat(getComputedStyle(h).fontSize),max=h.parentNode.clientWidth;while(h.scrollWidth>max&&s>20){s-=1;h.style.fontSize=s+'px'}};
(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(fit);addEventListener('resize',fit);
document.querySelectorAll('.btn,.eb').forEach(b=>b.addEventListener('pointerdown',e=>{if(rm)return;const r=b.getBoundingClientRect(),d=Math.max(r.width,r.height)*2,s=document.createElement('span');s.className='rip';s.style.cssText=`width:${d}px;height:${d}px;left:${e.clientX-r.left-d/2}px;top:${e.clientY-r.top-d/2}px`;b.appendChild(s);setTimeout(()=>s.remove(),650)}));
if(rm)return;const L=[...document.querySelectorAll('[data-d]')];let sy=scrollY,px=0,py=0,tx=0,ty=0,ts=sy,on=false;
const go=()=>{tx+=(px-tx)*.07;ty+=(py-ty)*.07;ts+=(sy-ts)*.18;for(const el of L){const d=+el.dataset.d;el.style.transform=`translate3d(${(tx*d*26).toFixed(2)}px,${(ty*d*20-ts*d*.22).toFixed(2)}px,0)`}
if(Math.abs(px-tx)+Math.abs(py-ty)+Math.abs(sy-ts)>.002)requestAnimationFrame(go);else on=false};
const kick=()=>{if(!on){on=true;requestAnimationFrame(go)}};
addEventListener('scroll',()=>{sy=scrollY;kick()},{passive:true});
addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;px=e.clientX/innerWidth-.5;py=e.clientY/innerHeight-.5;kick()},{passive:true});
addEventListener('deviceorientation',e=>{if(e.gamma==null)return;px=Math.max(-.5,Math.min(.5,e.gamma/40));py=Math.max(-.5,Math.min(.5,(e.beta-40)/40));kick()},{passive:true});
})();
</script>"""


def esc(s): return html.escape(s, quote=True)


def btn(item, hero=False, i=0):
    ic, t, d, u = item
    return (f'<a class="btn{" hero" if hero else ""} rv" style="animation-delay:{.42 + i * .08:.2f}s" href="{esc(u)}" target="_blank" rel="noopener">'
            f'<span class="ic">{IC[ic]}</span><span class="tx"><span class="tt">{esc(t)}</span><span class="ds">{esc(d)}</span></span>{ARROW}</a>')


def forma_html(a):
    f = a["forma"]
    if f == "coracao":
        hp = "M145 262 C 52 200 6 148 8 88 C 10 34 54 6 92 8 C 116 9 134 24 145 44 C 156 24 174 9 198 8 C 236 6 280 34 282 88 C 284 148 238 200 145 262Z"
        return (f'<div class="forma"><svg viewBox="0 0 290 267" aria-hidden="true"><defs><clipPath id="hc"><path d="{hp}"/></clipPath>'
                f'<radialGradient id="hv" cx=".5" cy=".35" r=".7"><stop offset=".55" stop-color="#1c040b" stop-opacity="0"/><stop offset="1" stop-color="#1c040b" stop-opacity=".6"/></radialGradient></defs>'
                f'<path d="{hp}" fill="none" stroke="rgba(255,143,163,.45)" stroke-width="2" transform="translate(145 135) scale(1.16) translate(-145 -135)"/>'
                f'<path d="{hp}" fill="none" stroke="rgba(255,243,241,.18)" stroke-width="1.5" transform="translate(145 135) scale(1.32) translate(-145 -135)"/>'
                f'<g clip-path="url(#hc)"><image href="{a["forma_img"]}" x="-120" y="-10" width="530" height="300" preserveAspectRatio="xMidYMid slice"/><rect width="290" height="267" fill="url(#hv)"/></g>'
                f'<path d="{hp}" fill="none" stroke="rgba(255,243,241,.7)" stroke-width="3"/></svg></div>')
    if f == "balao":
        bp = "M46 6 H240 A40 40 0 0 1 280 46 V176 A40 40 0 0 1 240 216 H120 L76 248 L84 216 H46 A40 40 0 0 1 6 176 V46 A40 40 0 0 1 46 6Z"
        return (f'<div class="forma"><svg viewBox="0 0 286 250" aria-hidden="true"><defs><clipPath id="bc"><path d="{bp}"/></clipPath></defs>'
                f'<path d="{bp}" fill="none" stroke="rgba(47,75,255,.35)" stroke-width="1.5" transform="translate(143 125) scale(1.14) translate(-143 -125)"/>'
                f'<g clip-path="url(#bc)"><image href="{a["forma_img"]}" x="-60" y="0" width="420" height="250" preserveAspectRatio="xMidYMid slice"/>'
                f'<rect width="286" height="250" fill="rgba(10,15,40,.15)"/></g>'
                f'<path d="{bp}" fill="none" stroke="#fff" stroke-width="4"/></svg></div>')
    if f == "janela":
        return ('<div class="forma"><i style="left:12px;background:#ff6b6b"></i><i style="left:27px;background:#ffd166"></i><i style="left:42px;background:#5cf2c0"></i></div>'
                '<div class="ring r1"></div>')
    return '<div class="forma"></div><div class="ring r1"></div><div class="ring r2"></div>'


def obj_html(o):
    src, x, y, w, rot, blur, cam, dur = o
    if src.startswith("svg:"):
        inner = f'<span>{src[4:]}</span>'
    elif src.startswith("orb:"):
        _, c1, c2, ww = src.split(":"); inner = orb(c1, c2, int(ww))
    else:
        inner = f'<img src="{src}" alt="" width="{w}" loading="eager" decoding="async">'
    filt = f"filter:blur({blur}px) drop-shadow(0 12px 14px rgba(0,0,0,.35));" if blur else "filter:drop-shadow(0 12px 14px rgba(0,0,0,.35));"
    return f'<div class="ob {cam}" style="left:{x}%;top:{y}px;width:{w}px;{filt}--r:{rot}deg;--t:{dur}s">{inner}</div>'


def marcas(a, rnd):
    t = a["wm"]
    if t == "halftone":
        def ht(cx, cy, R, cor):
            dots = []
            for gy in range(-R, R + 1, 14):
                for gx in range(-R, R + 1, 14):
                    d = (gx * gx + gy * gy) ** .5
                    if d < R: dots.append(f'<circle cx="{cx + gx}" cy="{cy + gy}" r="{(1 - d / R) * 5.2:.1f}"/>')
            return f'<g fill="{cor}">{"".join(dots)}</g>'
        svg = ht(30, 120, 150, "var(--ac)") + ht(380, 520, 170, "var(--ac2)") + ht(60, 860, 130, "var(--ac3)")
        return f'<svg width="440" height="1000" viewBox="0 0 440 1000" style="position:absolute;left:50%;margin-left:-220px;top:0;opacity:.16">{svg}</svg>'
    if t == "coracoes":
        hp = "M50 88 C 18 66 2 48 4 28 C 6 10 22 2 34 4 C 42 5 47 10 50 16 C 53 10 58 5 66 4 C 78 2 94 10 96 28 C 98 48 82 66 50 88Z"
        g = "".join(f'<path d="{hp}" fill="none" stroke="#ff8fa3" stroke-width="{sw}" transform="translate({x} {y}) scale({s}) rotate({r} 50 45)"/>'
                    for x, y, s, r, sw in ((-60, 40, 2.6, -14, .9), (300, 420, 2.2, 12, 1), (-40, 760, 3, 8, .8)))
        return f'<svg width="440" height="1000" viewBox="0 0 440 1000" style="position:absolute;left:50%;margin-left:-220px;top:0;opacity:.22">{g}</svg>'
    if t == "grade":
        return ('<div style="position:absolute;inset:0;background:linear-gradient(rgba(92,242,192,.07) 1px,transparent 1px) 0 0/100% 30px,linear-gradient(90deg,rgba(92,242,192,.05) 1px,transparent 1px) 0 0/30px 100%;'
                '-webkit-mask:radial-gradient(ellipse at 50% 30%,#000 20%,transparent 75%)"></div>'
                '<svg width="440" height="1000" viewBox="0 0 440 1000" style="position:absolute;left:50%;margin-left:-220px;top:0;opacity:.14" fill="none" stroke="#5cf2c0" stroke-width="2">'
                '<path d="M40 80 l-30 40 l30 40 M400 520 l30 40 l-30 40 M70 760 l30 -60"/><rect x="330" y="60" width="90" height="90" rx="14"/><rect x="10" y="560" width="60" height="60" rx="10"/></svg>')
    if t == "aneis":
        return ('<svg width="440" height="1000" viewBox="0 0 440 1000" style="position:absolute;left:50%;margin-left:-220px;top:0;opacity:.5" fill="none">'
                '<circle cx="-20" cy="120" r="140" stroke="rgba(47,75,255,.18)" stroke-width="28"/><circle cx="470" cy="560" r="160" stroke="rgba(200,245,58,.35)" stroke-width="22"/>'
                '<circle cx="40" cy="900" r="120" stroke="rgba(10,15,31,.07)" stroke-width="40"/></svg>')
    return ""


def particulas(a, rnd):
    out = []
    modo = a["dust_modo"]
    for _ in range(16):
        c = rnd.choice(a["dust"]); s = rnd.choice([2, 3, 3, 4, 5, 6]); dur = rnd.uniform(9, 18); dl = -rnd.uniform(0, 18)
        o = rnd.uniform(.35, .85); dx = rnd.randint(-40, 40)
        anim = "cai" if modo == "cai" else "sobe"
        if modo == "bits": shape = f"width:{s + 1}px;height:{s + 1}px;border-radius:1px;"
        elif modo == "cai": shape = f"width:{s + 3}px;height:{s + 1}px;border-radius:60% 0;"
        else: shape = f"width:{s}px;height:{s}px;"
        top = "top:0;bottom:auto;" if modo == "cai" else ""
        glow = f"box-shadow:0 0 {s * 2}px {c};" if modo in ("sobe", "bits") else ""
        dur2 = dur * (1.6 if modo == "flutua" else 1)
        out.append(f'<i style="left:{rnd.uniform(2, 98):.1f}%;{top}{shape}background:{c};{glow}--o:{o:.2f};--dx:{dx}px;animation-name:{anim};animation-duration:{dur2:.1f}s;animation-delay:{dl:.1f}s"></i>')
    return "".join(out)


def pagina(c):
    a = ARTE[c["tema"]]
    rnd = random.Random(c["slug"])
    css = BASE.replace("__TXT__", a["txt"]).replace("__TIT__", a["tit"])
    pt = c["lang"].startswith("pt")
    alt = f'Emblema {c["titulo"]}' if pt else f'{c["titulo"]} emblem'
    av_src = c.get("foto") or a["av"]
    av = f'<div class="av{" px" if c.get("pixel") else ""}"><img src="{av_src}" alt="{esc(c["titulo"] if c.get("foto") else alt)}" width="136" height="136" fetchpriority="high"></div>'
    titulo = esc(c["titulo"])
    if a.get("badge") and c["titulo"].endswith(" " + a["badge"]):
        titulo = esc(c["titulo"][: -len(a["badge"]) - 1]) + f'<span class="tag">{a["badge"]}</span>'
    if c["tema"] == "cromo":
        titulo = 'João Agents<span class="tag">IA BR</span>'
    objs_b = "".join(obj_html(o) for o in a["objs"] if o[6] == "b")
    objs_f = "".join(obj_html(o) for o in a["objs"] if o[6] == "f")
    corpo, i = [], 0
    if c.get("ebook"):
        img, n, d, preco, cta, u = c["ebook"]
        corpo.append(f'<a class="eb rv" style="animation-delay:.42s" href="{esc(u)}" target="_blank" rel="noopener"><span class="cv"><img src="{img}" alt="Capa do guia {esc(n)}" width="96" height="136"></span>'
                     f'<span><span class="k">Guia em PDF</span><span class="n">{esc(n).replace("Vol. ", "Vol.&nbsp;")}</span><span class="d">{esc(d)}</span>'
                     f'<span class="p">{esc(cta)}, {esc(preco)}</span></span></a>')
        i += 1
        corpo.append(f'<div class="sec rv" style="animation-delay:.5s">{"Onde me acompanhar" if pt else "Follow"}</div>')
    corpo.append(btn(c["destaque"], hero=True, i=i)); i += 1
    for it in c["links"]:
        corpo.append(btn(it, i=i)); i += 1
    chips = "".join(f'<span class="chip">{esc(x)}</span>' for x in c["chips"])
    fimg = f'--fimg:url({a["forma_img"]});'
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(c['titulo'])} | links</title>
<meta name="description" content="{esc(c['bio'])}">
<meta property="og:title" content="{esc(c['titulo'])}">
<meta property="og:description" content="{esc(c['bio'])}">
<meta name="theme-color" content="{a['vars'].split('--bg:')[1].split(';')[0]}">
<link rel="preload" as="image" href="{a['bg']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{a['fontes']}&display=swap" rel="stylesheet">
<style>:root{{{a['vars']};{fimg}}}
{css}
{TEMA_CSS[c['tema']]}</style>
</head>
<body>
<div class="scene" aria-hidden="true">
 <div class="bgw" data-d=".35"><img src="{a['bg']}" alt="" fetchpriority="high"></div>
 <div class="tone"></div>
 <div class="wm" data-d=".7">{marcas(a, rnd)}</div>
 <div class="dust">{particulas(a, rnd)}</div>
</div>
<main>
<header>
 <div class="stage" aria-hidden="false">
  <div class="lyr" data-d=".5" aria-hidden="true">{forma_html(a)}</div>
  <div class="lyr" data-d=".9" aria-hidden="true">{objs_b}</div>
  <div class="glow" aria-hidden="true"></div>
  {av}
  <div class="lyr" data-d="1.6" aria-hidden="true" style="z-index:5">{objs_f}</div>
  <div class="fog" aria-hidden="true"></div>
 </div>
 <h1 class="rv" style="animation-delay:.12s">{titulo}</h1>
 <div class="hd rv" style="animation-delay:.2s">{esc(c['handle'])}</div>
 <p class="bio rv" style="animation-delay:.26s">{esc(c['bio'])}</p>
 <div class="chips rv" style="animation-delay:.32s">{chips}</div>
</header>
<nav>
{chr(10).join(corpo)}
</nav>
<footer class="rv" style="animation-delay:.8s">{esc(c['rodape'])}<small>© 2026 {esc(c['titulo'])}</small></footer>
</main>
<div class="grain" aria-hidden="true"></div>
{JS}
</body>
</html>"""


for c in CONTAS:
    os.makedirs(c["slug"], exist_ok=True)
    open(os.path.join(c["slug"], "index.html"), "w", encoding="utf-8").write(pagina(c))
    print("ok", c["slug"])
idx = "".join(f'<li><a href="{c["slug"]}/">{esc(c["titulo"])}</a></li>' for c in CONTAS)
open("index.html", "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>links</title><meta name="robots" content="noindex"><body style="font-family:system-ui;padding:40px"><ul>{idx}</ul></body></html>')
open(".nojekyll", "w").write("")
