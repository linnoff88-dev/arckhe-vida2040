# Vida 2040 — kit para pais, professores e crianças

[![Vida 2040](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-vida2040/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guia: **https://linnoff88-dev.github.io/arckhe-vida2040/guia/** · 🖨️ Folhas para imprimir: [`kit/imprimir/index.html`](kit/imprimir/index.html)

## O que é

Um post viral diz que as crianças nascidas depois de 2025 vão viver sem diploma, sem escritório e sem aposentadoria.
Metade disso está certa; a outra metade, o tom de medo, atrapalha. Quem nasce em 2026 faz 14 anos em 2040: é exatamente uma infância.
Este kit é grátis e reúne 11 folhas para imprimir e usar já: um plano da família, uma revisão a cada 18 meses, combinados para
proteger o que é humano, um projeto de 6 semanas para a escola, um portfólio no lugar (ou ao lado) da prova e missões para a criança
fazer junto com um adulto. Não precisa saber nada de tecnologia: é imprimir, conversar e fazer.

## As três trilhas

| Trilha | Folhas | Para quê |
|---|---|---|
| 👨‍👩‍👧 Pais e responsáveis | [Plano da Família 2040](kit/pais/01-plano-da-familia-2040.md) · [Revisão a cada 18 meses](kit/pais/02-revisao-18-meses.md) · [Combinados do Humano](kit/pais/03-combinados-do-humano.md) · [A conversa sobre 2040](kit/pais/04-conversa-com-o-filho.md) | Os três movimentos da casa: construir antes de ter nota, revisar a cada 18 meses, proteger o humano de propósito |
| 🧑‍🏫 Professores | [Projeto de 6 Semanas](kit/professores/01-projeto-de-6-semanas.md) · [Portfólio no lugar da prova](kit/professores/02-portfolio-no-lugar-da-prova.md) · [Rubrica das habilidades humanas](kit/professores/03-rubrica-habilidades-humanas.md) · [IA na sala: o combinado](kit/professores/04-ia-na-sala.md) | Um problema real, um grupo, uma entrega; IA com o professor no comando |
| 🧒 Crianças (com um adulto) | [Missões por idade](kit/criancas/01-missoes-por-idade.md) · [Meu Portfólio](kit/criancas/02-meu-portfolio.md) · [Cartões dos superpoderes humanos](kit/criancas/03-cartoes-superpoderes-humanos.md) | Construir coisas reais de 4 a 15 anos e guardar a prova |

## Os três movimentos (o coração do kit)

1. **Construir antes de ter nota.** Fazer algo real com as ferramentas, junto com um adulto. Construir, não só assistir.
2. **Uma revisão a cada 18 meses**, marcada na agenda como o dentista: o que mudou, o que eu aprendo, o que eu largo.
   (18 meses é a nossa regra prática, não um dado científico.)
3. **Proteger o humano de propósito:** jantar sem tela, livro de papel, uma sala com gente de verdade.

## De onde vêm os números

Só números com fonte publicada (lista completa em [FONTES.md](FONTES.md)): Cetic.br (TIC Kids Online Brasil 2025: 65% das crianças e
adolescentes de 9 a 17 anos que usam internet já usam IA generativa), Fórum Econômico Mundial (Future of Jobs 2025), OCDE (Pensions at a
Glance 2025), IBGE (projeção da população, revisão 2024), McCrindle (Geração Beta, 2025–2039), Lei 15.100/2025 e UNESCO (2023).
A "terça-feira de 2040" do vídeo é um cenário, não uma previsão.

## Onde baixar?

Não há instalador: é um kit de folhas. Tudo fica no repositório **https://github.com/linnoff88-dev/arckhe-vida2040**.
Para só imprimir, abra [as folhas para imprimir](https://linnoff88-dev.github.io/arckhe-vida2040/kit/imprimir/).

## Pedido para colar na IA

> Leia o kit Vida 2040 em https://github.com/linnoff88-dev/arckhe-vida2040 (o README e as folhas da pasta kit). Eu sou mãe/pai/responsável e meus filhos têm estas idades: [escreva aqui]. Em linguagem simples e sem me assustar: 1) me diga quais folhas eu imprimo primeiro e por quê; 2) monte o meu plano desta semana com os três movimentos (construir antes de ter nota, revisão a cada 18 meses, proteger o humano), com dia e horário; 3) escolha uma missão para cada filho, pela idade, e me diga o que eu faço e o que a criança faz. Toda atividade com IA é comigo ao lado, na minha conta. Use só os números que estão no FONTES.md do kit e lembre que 2040 é um cenário, não uma previsão.

## Veja também
[superprofessores](https://github.com/linnoff88-dev/SuperProf) (formação em IA para educadores) ·
[IAcao](https://github.com/linnoff88-dev/IAcao) (RPG educacional de competências do século XXI) ·
[cinco-futuros](https://github.com/linnoff88-dev/cinco-futuros) (agenda para os 5 futuros da IA).

---

## O processo, do início ao fim

| Passo | O que acontece | Comando | Quem faz |
|---|---|---|---|
| 1 | Escrever ou ajustar uma folha em `kit/<trilha>/NN-nome.md` | — | 🧠 sessão com o Nei |
| 2 | Montar a versão para imprimir | `python3 tools/montar_impressao.py` | ⚙️ script |
| 3 | Conferir (folhas, rodapé, termos proibidos, impressão) | `python3 tools/checar.py` → `OK n testes` | ⚙️ script |
| 4 | Guia PT/EN/ES, banners, revisor, portal, Telegram | bilhete do vigia `continua` (fila vida2040) | 🤖 `claude -p` (continua) |
| 5 | Vídeos (lives1, lives3, lives11, lives2; 16:9 e 9:16) e seção de vídeos no guia | bilhetes do vigia `continua` (fila vida2040) | 🤖 `claude -p` (continua) + ⚙️ fila x3 |
| 6 | Publicar | `git push` (GitHub Pages) | 🧠 / 🤖 |

## Instalação técnica

Nada para instalar. Requisito para mexer no kit: Python 3 (só biblioteca padrão).

```bash
git clone https://github.com/linnoff88-dev/arckhe-vida2040 && cd vida2040
python3 tools/montar_impressao.py   # gera kit/imprimir/index.html (uma folha por página A4)
python3 tools/checar.py             # suíte: 11 folhas, rodapé, termos proibidos, impressão → "OK n testes"
```

Arquivos: `kit/pais/`, `kit/professores/`, `kit/criancas/` (as folhas em Markdown), `kit/imprimir/` (gerado), `tools/` (montador e suíte),
`guia/` (página do guia, PT/EN/ES), `FONTES.md`.

Licença: MIT. Grátis no [ARCKHÉ AI](https://arckhe).
