"""Gera o BAU de bonus de uma conta: <slug>/bau/index.html. py -X utf8 bau.py
Pra adicionar bonus: acrescentar um dict na lista ITENS (no topo da lista = mais novo).
Campos: id, titulo, reel (de qual post vem), resumo, secoes = [(titulo, [paragrafos ou ("lista", [...])...])]."""
import os, html, urllib.parse
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
E = lambda s: html.escape(s, quote=True)
SLUG = "joaoagentsbr"
TITULO = "Baú de bônus"
CONTA = "João Agents IA BR"
HANDLE = "@gojira.ai.1998"
VOLTA = "https://gojira1998.github.io/links/joaoagentsbr/"

ITENS = [
 dict(id="agente-whatsapp", titulo="Passo a passo: agente de IA no WhatsApp", reel="Reel: o mago e o golem de balões",
  resumo="As 5 perguntas que mais chegam, como montar as respostas e quando chamar você.",
  secoes=[
   ("O que é", ["Um agente de IA que responde sozinho as perguntas repetidas dos clientes no WhatsApp e te chama quando a conversa sai do roteiro. Você para de responder a mesma coisa 30 vezes por dia."]),
   ("As 5 perguntas que mais chegam", [("lista", [
      "Horário de funcionamento (abre, fecha, feriado).",
      "Preço (o que custa o produto ou serviço mais pedido).",
      "Endereço e como chegar.",
      "Formas de pagamento.",
      "Prazo e disponibilidade (tem pronto? quanto tempo leva?)."])]),
   ("Passo 1: descubra as suas 5", ["Abra o WhatsApp do negócio e olhe as últimas 50 conversas. Anote as perguntas que se repetem. As suas 5 podem ser diferentes das de cima, e tudo bem: use as que mais aparecem."]),
   ("Passo 2: escreva as respostas uma vez", [
      "Pra cada pergunta, escreva a resposta do jeito que você falaria com o cliente. Curta, educada, com a informação completa.",
      ("lista", ["Horário: dias, hora de abrir e fechar, e o que acontece em feriado.",
                 "Preço: só os valores que você tem certeza. Se varia, diga de quê depende.",
                 "Endereço: rua, número, bairro, ponto de referência e o link do mapa.",
                 "Pagamento: o que você aceita e o que não aceita."]),
      "Essas respostas viram a base de conhecimento do agente. Ele só fala o que está nelas."]),
   ("Passo 3: defina quando ele chama você", [("lista", [
      "O cliente pede algo que não está nas respostas.",
      "O cliente quer negociar, reclamar ou fazer um pedido grande.",
      "O cliente pede pra falar com uma pessoa.",
      "A mesma pergunta se repete 2 vezes sem ele resolver."]),
      "Nesses casos o agente avisa o cliente que você já vai responder e te manda um aviso com o resumo da conversa."]),
   ("Passo 4: teste antes de ligar", ["Mande 10 mensagens de teste do seu próprio celular, incluindo perguntas fora do roteiro e uma bem estranha. Veja se ele responde certo e se chama você quando deve. Só depois ligue pro público."]),
   ("O que o agente NÃO faz", [("lista", [
      "Não inventa preço. Se o valor não está nas respostas, ele chama você.",
      "Não promete prazo que você não confirmou.",
      "Não fecha venda grande nem negocia desconto sozinho.",
      "Não responde assunto que você não cadastrou.",
      "Não substitui você nas conversas que pedem conversa de verdade."])]),
   ("Ferramentas possíveis", [
      "Existem várias formas de montar. Veja o preço atual no site de cada uma antes de decidir.",
      ("lista", ["WhatsApp Business (app grátis da Meta): respostas rápidas e mensagem de ausência, o nível mais simples.",
                 "API oficial do WhatsApp com um provedor: necessária pra um agente de IA de verdade atender.",
                 "Plataformas de automação como n8n ou Make: ligam o WhatsApp ao modelo de IA.",
                 "Um modelo de IA como Claude ou GPT, que lê a mensagem e responde com base nas suas respostas."]),
      "Quer que eu monte pra você? Chama a JGA no WhatsApp pelo botão da página de links."]),
  ]),
]

CSS = r"""
:root{--bg:#0B0B0C;--ink:#F6F5F3;--sub:#A9A49C;--ac:#F7A04A;--ac2:#FFD08A;--card:#141210;--line:#2d2418;--gold:#FFD08A}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;background:var(--bg)}
body{min-height:100dvh;color:var(--ink);font-family:'IBM Plex Sans',sans-serif;overflow-x:hidden;-webkit-tap-highlight-color:transparent;
 background:radial-gradient(70% 38% at 50% 0,#3a2209 0,transparent 72%),repeating-linear-gradient(0deg,rgba(255,255,255,.018) 0 2px,transparent 2px 4px),var(--bg)}
main{width:100%;max-width:560px;margin:0 auto;padding:max(18px,env(safe-area-inset-top)) 18px 50px}
a{color:inherit}
.volta{display:inline-flex;gap:6px;align-items:center;font:500 12px 'IBM Plex Mono',monospace;color:var(--sub);text-decoration:none;padding:8px 0}
.volta:hover{color:var(--ac)}
.topo{text-align:center;padding:10px 0 6px}
.bau{width:168px;height:auto;margin:6px auto 0;display:block;image-rendering:pixelated;filter:drop-shadow(0 0 28px rgba(247,160,74,.45));animation:flut 3.2s ease-in-out infinite}
.bau .tampa{transform-origin:12px 34px;animation:abre 3.2s ease-in-out infinite}
.bau .brilho{animation:pisca 3.2s ease-in-out infinite}
@keyframes flut{50%{transform:translateY(-5px)}}
@keyframes abre{0%,100%{transform:rotate(0)}50%{transform:rotate(-7deg)}}
@keyframes pisca{0%,100%{opacity:.55}50%{opacity:1}}
h1{font:400 clamp(20px,6vw,28px)/1.25 'Press Start 2P',monospace;color:var(--gold);margin-top:18px;text-shadow:3px 3px 0 #7a3b05}
.sub{font-size:15px;line-height:1.55;color:#cfc9c0;max-width:38ch;margin:14px auto 0}
.hud{display:flex;justify-content:center;gap:8px;margin-top:14px;font:500 11.5px 'IBM Plex Mono',monospace}
.hud b{padding:5px 10px;border:1px solid rgba(247,160,74,.35);border-radius:4px;color:var(--ac2);background:rgba(247,160,74,.07);font-weight:500}
.lista{display:grid;gap:12px;margin-top:26px}
.item{border:2px solid #6b4416;border-radius:6px;background:linear-gradient(170deg,#1d1409,#120f0b 70%);box-shadow:4px 4px 0 #3b2509;overflow:hidden}
.item summary{list-style:none;cursor:pointer;display:flex;gap:14px;align-items:center;padding:16px 14px}
.item summary::-webkit-details-marker{display:none}
.slot{flex:none;width:52px;height:52px;display:grid;place-items:center;background:#0b0907;border:2px solid var(--ac);border-radius:4px}
.slot svg{width:34px;height:34px;image-rendering:pixelated}
.tx{flex:1;min-width:0}
.novo{display:inline-block;font:400 8px 'Press Start 2P',monospace;color:#1a0d00;background:var(--ac);padding:4px 6px;margin-bottom:7px}
.tt{display:block;font-weight:600;font-size:17px;line-height:1.25}
.ds{display:block;font-size:13px;line-height:1.45;color:var(--sub);margin-top:4px}
.seta{flex:none;width:22px;height:22px;color:var(--ac);transition:transform .25s}
.item[open] .seta{transform:rotate(180deg)}
.conteudo{padding:4px 16px 20px;border-top:2px dashed #3b2509}
.reel{font:500 11.5px 'IBM Plex Mono',monospace;color:var(--ac2);margin:14px 0 4px}
.conteudo h2{font:400 11px/1.5 'Press Start 2P',monospace;color:var(--gold);margin:22px 0 10px}
.conteudo p{font-size:15px;line-height:1.6;color:#e6e0d6;margin-top:8px}
.conteudo ul{list-style:none;display:grid;gap:8px;margin-top:10px}
.conteudo li{position:relative;padding-left:22px;font-size:15px;line-height:1.5;color:#e6e0d6}
.conteudo li:before{content:"";position:absolute;left:2px;top:.5em;width:8px;height:8px;background:var(--ac);box-shadow:2px 2px 0 #7a3b05}
.trancado{display:flex;gap:14px;align-items:center;padding:16px 14px;border:2px dashed #4a3a24;border-radius:6px;color:var(--sub);opacity:.85}
.trancado .slot{border-color:#4a3a24}
.trancado .tt{color:#b9b2a6}
.cta{display:flex;gap:8px;align-items:center;justify-content:center;margin-top:30px;padding:15px;border-radius:6px;background:linear-gradient(100deg,#FFD08A,#F7A04A 45%,#E5781B);color:#1a0d00;font-weight:700;text-decoration:none;box-shadow:4px 4px 0 #7a3b05}
footer{margin-top:30px;text-align:center;font:500 11.5px 'IBM Plex Mono',monospace;color:#7d776d}
.rv{opacity:0;transform:translateY(16px);animation:ent .7s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d,0s)}
@keyframes ent{to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.rv{animation:none;opacity:1;transform:none}.bau,.bau .tampa,.bau .brilho{animation:none}}
@media (min-width:960px){main{max-width:640px}h1{font-size:30px}.bau{width:200px}}
"""

# bau em pixel art (grade 24x20, cada quadrado 1 unidade)
def px(rows, cores):
    out = []
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in cores:
                out.append(f'<rect x="{x}" y="{y}" width="1.02" height="1.02" fill="{cores[ch]}"/>')
    return "".join(out)

COR = {"o": "#2a1405", "d": "#8a4a12", "m": "#C9701F", "l": "#F7A04A", "g": "#FFD08A", "y": "#FFE9B8", "k": "#4a2a0c", "s": "#cfd3d8", "t": "#8b9096"}
CORPO = ["oooooooooooooooooooooooo",
         "odddddddddddddddddddddko",
         "odmmmmmmmmmmmmmmmmmmmmko",
         "odmllllllllllllllllllmko",
         "odmlkkkkkkkkkkkkkkklmko",
         "odmlkggggggggggggkklmko",
         "odmlkgyyyyyyyyyygkklmko",
         "odmlkggggggggggggkklmko",
         "odmlkkkkkkkkkkkkkkklmko",
         "odmllllllllllllllllllmko",
         "odmmmmmmmmmmmmmmmmmmmmko",
         "oooooooooooooooooooooooo"]
# faixa e fechadura
def bau_svg():
    corpo = px(CORPO, COR)
    fech = (px(["ooo", "ogo", "ogo", "ooo"], COR))
    return (f'<svg class="bau rv" viewBox="-1 -6 26 25" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Baú de jogo aberto soltando brilho">'
            f'<g class="brilho"><rect x="4" y="-4" width="1.5" height="4" fill="#FFE9B8"/><rect x="11" y="-6" width="1.5" height="6" fill="#FFD08A"/><rect x="18" y="-4" width="1.5" height="4" fill="#FFE9B8"/><rect x="8" y="-2" width="1.5" height="2" fill="#F7A04A"/><rect x="14.5" y="-2" width="1.5" height="2" fill="#F7A04A"/></g>'
            f'<g transform="translate(0,6)">{corpo}<g transform="translate(10.5,4.5)">{fech}</g></g>'
            f'<g class="tampa" transform="translate(0,0)"><g>{px(["oooooooooooooooooooooooo","odddddddddddddddddddddko","odmmmmmmmmmmmmmmmmmmmmko","odmllllllllllllllllllmko","odmlllllllllllllllllmmko"], COR)}</g></g></svg>')

CHAVE = '<svg viewBox="0 0 16 16" xmlns="http://www.w3.org/2000/svg">' + px([
 "....oooo........", "...oggggo.......", "..ogoooggo......", "..ogo..ogo......", "..ogoooggo......", "...oggggo.......",
 "....ogo.........", "....ogo.........", "....ogggo.......", "....ogo.........", "....ogggo.......", ".....ooo........"], COR) + "</svg>"
CADEADO = '<svg viewBox="0 0 16 16" xmlns="http://www.w3.org/2000/svg">' + px([
 "....oooooo......", "...ottttto......", "...ot..tto......", "...ot..tto......", "..oooooooooo....", "..osssssssso....", "..osssooosso....", "..osssooosso....", "..ossssossso....", "..osssssssso....", "..oooooooooo...."],
 COR) + "</svg>"
SETA = '<svg class="seta" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="square"><path d="M6 9l6 6 6-6"/></svg>'

def secao(t, partes):
    s = f"<h2>{E(t)}</h2>"
    for p in partes:
        if isinstance(p, tuple):
            s += "<ul>" + "".join(f"<li>{E(x)}</li>" for x in p[1]) + "</ul>"
        else:
            s += f"<p>{E(p)}</p>"
    return s

def item(it, i):
    corpo = "".join(secao(t, p) for t, p in it["secoes"])
    novo = '<span class="novo">NOVO</span>' if i == 0 else ""
    aberto = " open" if i == 0 else ""
    return (f'<details class="item rv" id="{E(it["id"])}" style="--d:{.35 + i * .1:.2f}s"{aberto}><summary><span class="slot">{CHAVE}</span>'
            f'<span class="tx">{novo}<span class="tt">{E(it["titulo"])}</span><span class="ds">{E(it["resumo"])}</span></span>{SETA}</summary>'
            f'<div class="conteudo"><div class="reel">{E(it["reel"])}</div>{corpo}</div></details>')

def pagina():
    itens = "".join(item(it, i) for i, it in enumerate(ITENS))
    trancado = (f'<div class="trancado rv" style="--d:{.35 + len(ITENS) * .1:.2f}s"><span class="slot">{CADEADO}</span><span class="tx"><span class="tt">Próximo bônus trancado</span>'
                f'<span class="ds">Cada reel novo com bônus abre um item aqui.</span></span></div>')
    wa = "https://wa.me/5531998234864?text=" + urllib.parse.quote("Olá! Vi o Baú de bônus do João Agents e quero saber como a JGA pode me ajudar com IA.")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{TITULO} | {E(CONTA)}</title>
<meta name="description" content="Os materiais grátis dos posts do {E(CONTA)}, um por item do baú.">
<meta name="theme-color" content="#0B0B0C">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600;700&family=Press+Start+2P&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<main>
<a class="volta" href="{VOLTA}">&larr; {E(CONTA)}</a>
<header class="topo">
{bau_svg()}
<h1 class="rv" style="--d:.1s">{TITULO.upper()}</h1>
<p class="sub rv" style="--d:.18s">Os materiais grátis dos posts ficam guardados aqui. Toque num item pra abrir.</p>
<div class="hud rv" style="--d:.26s"><b>{len(ITENS)} {'item' if len(ITENS) == 1 else 'itens'} no baú</b><b>{E(HANDLE)}</b></div>
</header>
<section class="lista">
{itens}
{trancado}
</section>
<a class="cta rv" style="--d:.7s" href="{wa}" target="_blank" rel="noopener">Quer isso montado no seu negócio? Fala com a JGA</a>
<footer>Sem guru: tela, erro e resultado.</footer>
</main>
</body>
</html>"""

os.makedirs(os.path.join(SLUG, "bau"), exist_ok=True)
open(os.path.join(SLUG, "bau", "index.html"), "w", encoding="utf-8").write(pagina())
print("ok", SLUG + "/bau")
