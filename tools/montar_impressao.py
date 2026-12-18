#!/usr/bin/env python3
"""Monta kit/imprimir/index.html: todas as folhas do kit numa página só, uma folha por página A4.
Só biblioteca padrão. Uso: python3 tools/montar_impressao.py"""
import html, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TRILHAS = [("pais", "Pais e responsáveis"), ("professores", "Professores"), ("criancas", "Crianças (com um adulto)")]


def inline(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(https?://[^\s<)]+)", r'<a href="\1">\1</a>', t)
    t = t.replace("[ ]", "☐").replace("☐", '<span class="cx">☐</span>')
    return t


def md_html(md):
    out, tabela, lista, bloco = [], [], False, False
    def fecha_tabela():
        if not tabela:
            return
        linhas = [l for l in tabela if not (re.match(r"^\|[\s\-|:]+\|$", l) and "-" in l)]
        h = "<table>"
        for i, l in enumerate(linhas):
            cel = [c.strip() for c in l.strip().strip("|").split("|")]
            tag = "th" if i == 0 else "td"
            h += "<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cel) + "</tr>"
        out.append(h + "</table>")
        tabela.clear()
    for linha in md.splitlines():
        s = linha.rstrip()
        if s.startswith("|"):
            tabela.append(s); continue
        fecha_tabela()
        if lista and not re.match(r"^\s*([-*]|\d+\.)\s", s):
            out.append("</ul>"); lista = False
        if s.startswith("┌") or s.startswith("│") or s.startswith("└"):
            if not bloco:
                out.append('<div class="caixa"></div>'); bloco = True
            continue
        bloco = False
        if not s:
            continue
        if s == "---":
            out.append("</div><div class=\"bl\">")
        elif s.startswith("### "):
            out.append(f"<h3>{inline(s[4:])}</h3>")
        elif s.startswith("## "):
            out.append(f'</div><div class="sec"><h2>{inline(s[3:])}</h2>')
        elif s.startswith("# "):
            out.append(f"<h1>{inline(s[2:])}</h1>")
        elif s.startswith(">"):
            txt = inline(s.lstrip("> "))
            if out and out[-1].startswith('<p class="nota">'):
                out[-1] = out[-1][:-4] + " " + txt + "</p>"
            else:
                out.append(f'<p class="nota">{txt}</p>')
        elif re.match(r"^\s*([-*]|\d+\.)\s", s):
            if not lista:
                out.append("<ul>"); lista = True
            out.append(f"<li>{inline(re.sub(r'^\s*([-*]|\d+\.)\s', '', s))}</li>")
        else:
            out.append(f"<p>{inline(s)}</p>")
    fecha_tabela()
    if lista:
        out.append("</ul>")
    return '<div class="bl">' + "\n".join(out) + "</div>"


def main():
    partes, indice = [], []
    for pasta, nome in TRILHAS:
        indice.append(f"<h2>{nome}</h2><ul>")
        for f in sorted((RAIZ / "kit" / pasta).glob("*.md")):
            md = f.read_text(encoding="utf-8")
            titulo = md.splitlines()[0].lstrip("# ").strip()
            ancora = f"{pasta}-{f.stem}"
            indice.append(f'<li><a href="#{ancora}">{html.escape(titulo)}</a></li>')
            classe = "folha cartoes" if "recortar" in md.lower() else "folha"
            partes.append(f'<section class="{classe}" id="{ancora}"><div class="trilha">{nome}</div>{md_html(md)}</section>')
        indice.append("</ul>")
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kit Vida 2040 — folhas para imprimir</title>
<style>
body{{font-family:Inter,Arial,sans-serif;color:#111;max-width:820px;margin:0 auto;padding:24px;line-height:1.45}}
h1{{font-family:Sora,Arial,sans-serif;font-size:26px;border-bottom:4px solid #E2A23B;padding-bottom:6px}}
h2{{font-size:18px;margin-top:18px}} h3{{font-size:16px;margin:10px 0 2px}}
table{{border-collapse:collapse;width:100%;margin:8px 0;font-size:13px}} td,th{{border:1px solid #999;padding:6px;vertical-align:top;height:22px}}
th{{background:#f5e6c8}} .nota{{background:#faf4e6;border-left:4px solid #E2A23B;padding:8px 12px;font-size:14px}}
.cx{{font-size:18px}} .caixa{{border:2px dashed #999;height:180px;margin:8px 0}} .trilha{{font-size:12px;color:#854d0e;text-transform:uppercase;letter-spacing:.08em}}
.folha{{padding-top:12px}} .capa h1{{font-size:34px}} a{{color:#854d0e}}
.cartoes .bl+.bl:has(h3){{border:2px dashed #777;border-radius:10px;padding:6px 14px;margin:12px 0}} .cartoes .bl+.bl:has(h3)::before{{content:"✂ recorte na linha tracejada · faça com um adulto";font-size:11px;color:#666}}
.cartoes .bl,tr,li,ul,.nota,.caixa{{break-inside:avoid;page-break-inside:avoid}} h1,h2,h3{{break-after:avoid;page-break-after:avoid}}
@media print{{body{{font-size:13px;line-height:1.3}} td,th{{padding:4px;height:20px}} .sec{{break-inside:avoid;page-break-inside:avoid}} h1{{margin:6px 0}} .folha{{page-break-before:always}} .naoimprime{{display:none}} body{{padding:0}}}}
</style></head><body>
<section class="capa"><h1>Kit Vida 2040</h1>
<p>Folhas para pais, professores e crianças se prepararem para o mundo de 2040, quando quem nasceu em 2026 terá 14 anos.</p>
<p class="naoimprime"><button onclick="window.print()">🖨️ Imprimir tudo</button> · Guia: <a href="https://linnoff88-dev.github.io/arckhe-vida2040/guia/">https://linnoff88-dev.github.io/arckhe-vida2040/guia</a></p>
{''.join(indice)}</section>
{''.join(partes)}
<p class="naoimprime">Kit Vida 2040 · grátis no <a href="https://arckhe">ARCKHÉ AI</a></p>
</body></html>
"""
    destino = RAIZ / "kit" / "imprimir" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(doc, encoding="utf-8")
    print(f"ok {destino.relative_to(RAIZ)} · {len(partes)} folhas")


if __name__ == "__main__":
    main()
