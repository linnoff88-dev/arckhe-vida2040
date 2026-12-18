# Vida 2040 — kit for parents, teachers, and children

[![Vida 2040](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-vida2040/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guide **https://linnoff88-dev.github.io/arckhe-vida2040/guia/en/** · 🖨️ Printable sheets (in Portuguese) [`kit/imprimir/index.html`](kit/imprimir/index.html)

## What it is

A viral post says children born after 2025 will live without diplomas, offices, or retirement.
Half of that rings true. The fear in the other half gets in the way. Children born in 2026 will turn 14 in 2040. That’s a whole childhood.
This free kit brings together 11 sheets you can print and use right away. It includes a family plan, a review every 18 months, agreements to
protect what makes us human, a six-week school project, a portfolio to use in place of or alongside a test, and missions for children
to do with an adult. You can get started with three simple steps. Print the sheets, talk them through, and try the activities.

## The three tracks

| Track | Sheets (in Portuguese) | What they’re for |
|---|---|---|
| 👨‍👩‍👧 Parents and caregivers | [2040 Family Plan](kit/pais/01-plano-da-familia-2040.md) · [Review every 18 months](kit/pais/02-revisao-18-meses.md) · [Agreements to protect what makes us human](kit/pais/03-combinados-do-humano.md) · [The conversation about 2040](kit/pais/04-conversa-com-o-filho.md) | Three habits for home life. Build before getting a grade, review every 18 months, and make a point of protecting what makes us human |
| 🧑‍🏫 Teachers | [Six-Week Project](kit/professores/01-projeto-de-6-semanas.md) · [A portfolio in place of (or alongside) a test](kit/professores/02-portfolio-no-lugar-da-prova.md) · [Human skills rubric](kit/professores/03-rubrica-habilidades-humanas.md) · [Classroom agreement on AI](kit/professores/04-ia-na-sala.md) | One real problem, one group, and one deliverable, with the teacher overseeing how AI is used |
| 🧒 Children (with an adult) | [Missions by age](kit/criancas/01-missoes-por-idade.md) · [My Portfolio](kit/criancas/02-meu-portfolio.md) · [Human superpower cards](kit/criancas/03-cartoes-superpoderes-humanos.md) | Make real things from ages 4 to 15 and keep a record of what you made |

## The three habits (the heart of the kit)

1. **Build before getting a grade.** Use the tools to make something real with an adult. Get hands-on experience by building it yourself.
2. **Review every 18 months** and put it on your calendar like a dentist appointment. Ask yourself what has changed, what you want to learn, and what you want to let go of.
   (We chose 18 months as a rule of thumb.)
3. **Make a point of protecting what makes us human.** Have dinner without screens, read a paper book, and spend time with people in the same room.

## Where the numbers come from

Every figure comes from a published source (see the full list in [FONTES.md](FONTES.md)). Sources include Cetic.br (TIC Kids Online Brasil 2025 reports that 65% of
internet users aged 9 to 17 already use generative AI), the World Economic Forum (Future of Jobs 2025), the OECD (Pensions at a
Glance 2025), IBGE (population projections, 2024 revision), McCrindle (Generation Beta, 2025–2039), Brazil’s Law 15.100/2025, and UNESCO (2023).
The video’s “Tuesday in 2040” imagines one possible future.

## Where can I download it?

The kit consists of printable sheets and is ready to use as-is. Everything is in the repository at **https://github.com/linnoff88-dev/arckhe-vida2040**.
If you’re ready to print, open [the printable sheets](https://linnoff88-dev.github.io/arckhe-vida2040/kit/imprimir/).

## Prompt to paste into an AI tool

> Read the Vida 2040 kit at https://github.com/linnoff88-dev/arckhe-vida2040 (the README and the sheets in the kit folder). I’m a parent or caregiver, and my children are [enter ages here]. Use plain language and a calm tone. 1) Tell me which sheets to print first and why. 2) Make a plan for this week using the three habits (build before getting a grade, review every 18 months, and protect what makes us human), with a day and time for each. 3) Pick an age-appropriate mission for each child and tell me what I do and what my child does. For every AI activity, I’ll be right beside my child and we’ll use my account. Use only the figures from the kit’s FONTES.md and treat 2040 as one possible future.

## See also
[superprofessores](https://github.com/linnoff88-dev/SuperProf) (AI training for educators) ·
[IAcao](https://github.com/linnoff88-dev/IAcao) (educational RPG for 21st-century skills) ·
[cinco-futuros](https://github.com/linnoff88-dev/cinco-futuros) (an agenda for five possible AI futures).

---

## The process from start to finish

| Step | What happens | Command | Who does it |
|---|---|---|---|
| 1 | Write or edit a sheet in `kit/<trilha>/NN-nome.md` | — | 🧠 session with Nei |
| 2 | Build the printable version | `python3 tools/montar_impressao.py` | ⚙️ script |
| 3 | Check the sheets, footer, prohibited terms, and print layout | `python3 tools/checar.py` → `OK n testes` | ⚙️ script |
| 4 | Guide in PT/EN/ES, banners, reviewer, portal, and Telegram | `continua` watcher note (vida2040 queue) | 🤖 `claude -p` (continua) |
| 5 | Videos (lives1, lives3, lives11, lives2; 16:9 and 9:16) and the guide’s video section | `continua` watcher notes (vida2040 queue) | 🤖 `claude -p` (continua) + ⚙️ queue x3 |
| 6 | Publish | `git push` (GitHub Pages) | 🧠 / 🤖 |

## Technical setup

The kit is ready to use. To edit it, you only need Python 3 with its standard library.

```bash
git clone https://github.com/linnoff88-dev/arckhe-vida2040 && cd vida2040
python3 tools/montar_impressao.py   # gera kit/imprimir/index.html (uma folha por página A4)
python3 tools/checar.py             # suíte: 11 folhas, rodapé, termos proibidos, impressão → "OK n testes"
```

The files are in `kit/pais/`, `kit/professores/`, `kit/criancas/` (Markdown sheets), `kit/imprimir/` (generated files), `tools/` (build script and test suite),
and `guia/` (guide page in PT/EN/ES). Sources are listed in `FONTES.md`.

Released under the MIT license. Free on [ARCKHÉ AI](https://arckhe).