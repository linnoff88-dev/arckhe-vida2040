#!/usr/bin/env python3
"""Suíte do kit Vida 2040. Uso: python3 tools/checar.py  → última linha "OK n testes" ou "FALHOU".
Confere: as 11 folhas existem, cada uma tem título e rodapé com o guia, nenhum número proibido (fatos.md do vídeo),
nenhuma promessa de idade errada, e a versão para imprimir está montada e atualizada."""
import re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FOLHAS = {
    "pais": ["01-plano-da-familia-2040", "02-revisao-18-meses", "03-combinados-do-humano", "04-conversa-com-o-filho"],
    "professores": ["01-projeto-de-6-semanas", "02-portfolio-no-lugar-da-prova", "03-rubrica-habilidades-humanas", "04-ia-na-sala"],
    "criancas": ["01-missoes-por-idade", "02-meu-portfolio", "03-cartoes-superpoderes-humanos"],
}
PROIBIDO = [r"40\s*(a|-|–)\s*60\s*%", r"MIT\b", r"Stanford", r"neurocientist", r"viver até 100", r"garante"]
RODAPE = "https://linnoff88-dev.github.io/arckhe-vida2040/guia/"
falhas, n = [], 0


def ok(cond, msg):
    global n
    n += 1
    if not cond:
        falhas.append(msg)


for trilha, nomes in FOLHAS.items():
    for nome in nomes:
        f = RAIZ / "kit" / trilha / f"{nome}.md"
        ok(f.exists(), f"falta {f}")
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8")
        ok(t.startswith("# "), f"{nome}: sem título")
        ok(RODAPE in t, f"{nome}: sem rodapé do guia")
        for p in PROIBIDO:
            ok(not re.search(p, t, re.I), f"{nome}: termo proibido /{p}/")

r = subprocess.run([sys.executable, str(RAIZ / "tools/montar_impressao.py")], capture_output=True, text=True)
ok(r.returncode == 0, f"montar_impressao falhou: {r.stderr[-300:]}")
imp = RAIZ / "kit/imprimir/index.html"
ok(imp.exists(), "kit/imprimir/index.html não existe")
if imp.exists():
    h = imp.read_text(encoding="utf-8")
    ok(len(re.findall(r'class="folha[ "]', h)) == sum(len(v) for v in FOLHAS.values()), "imprimir: número de folhas errado")
    ok("[ ]" not in h, "imprimir: caixa de marcar não convertida")

for m in falhas:
    print("✗", m)
print(f"OK {n} testes" if not falhas else f"FALHOU {len(falhas)} de {n}")
sys.exit(1 if falhas else 0)
