# Vida 2040 — kit para padres, docentes y niños

[![Vida 2040](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-vida2040/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guía: **https://linnoff88-dev.github.io/arckhe-vida2040/guia/es/** · 🖨️ Hojas para imprimir (en portugués): [`kit/imprimir/index.html`](kit/imprimir/index.html)

## Qué es

Una publicación viral dice que los niños nacidos después de 2025 vivirán sin título, sin oficina y sin jubilación.
La mitad de lo que dice es cierto. El tono alarmista de la otra mitad estorba. Quien nace en 2026 cumple 14 años en 2040. Es el tiempo que dura una infancia.
Este kit es gratis y reúne 11 hojas listas para imprimir y usar. Incluye un plan familiar, una revisión cada 18 meses, acuerdos para
proteger lo humano, un proyecto de 6 semanas para la escuela, un portafolio que puede sustituir o complementar el examen y misiones que los niños pueden
hacer con un adulto. Basta con imprimir, conversar y ponerse manos a la obra, aunque no sepas de tecnología.

## Las tres rutas

| Ruta | Hojas (en portugués) | Para qué sirven |
|---|---|---|
| 👨‍👩‍👧 Padres y cuidadores | [Plan Familiar 2040](kit/pais/01-plano-da-familia-2040.md) · [Revisión cada 18 meses](kit/pais/02-revisao-18-meses.md) · [Acuerdos para cuidar lo humano](kit/pais/03-combinados-do-humano.md) · [La conversación sobre 2040](kit/pais/04-conversa-com-o-filho.md) | Poner en práctica tres acciones en casa: crear antes de recibir una calificación, revisar cada 18 meses y proteger lo humano de forma deliberada |
| 🧑‍🏫 Docentes | [Proyecto de 6 semanas](kit/professores/01-projeto-de-6-semanas.md) · [Un portafolio en lugar del examen (o junto a él)](kit/professores/02-portfolio-no-lugar-da-prova.md) · [Rúbrica de habilidades humanas](kit/professores/03-rubrica-habilidades-humanas.md) · [IA en el aula: el acuerdo](kit/professores/04-ia-na-sala.md) | Trabajar en grupo sobre un problema real y entregar un resultado. El docente decide cómo se usa la IA |
| 🧒 Niños (con un adulto) | [Misiones por edad](kit/criancas/01-missoes-por-idade.md) · [Mi portafolio](kit/criancas/02-meu-portfolio.md) · [Tarjetas de los superpoderes humanos](kit/criancas/03-cartoes-superpoderes-humanos.md) | Crear cosas reales entre los 4 y los 15 años y guardar evidencia de lo que hicieron |

## Las tres acciones (el corazón del kit)

1. **Crear antes de recibir una calificación.** Hacer algo real con las herramientas y con ayuda de un adulto. Pasar de mirar a hacer.
2. **Hacer una revisión cada 18 meses**, agendada como una cita con el dentista. Preguntarme qué cambió, qué quiero aprender y qué voy a dejar de hacer.
   (Elegimos 18 meses como regla práctica.)
3. **Proteger lo humano de forma deliberada** con una cena sin pantallas, un libro en papel o tiempo juntos en persona.

## De dónde salen las cifras

Todas las cifras provienen de fuentes publicadas (lista completa en [FONTES.md](FONTES.md)). Entre ellas están Cetic.br (TIC Kids Online Brasil 2025, según la cual el 65 % de los niños y
adolescentes de 9 a 17 años que usan internet ya utilizan IA generativa), el Foro Económico Mundial (Future of Jobs 2025), la OCDE (Pensions at a
Glance 2025), el IBGE (proyección de población, revisión de 2024), McCrindle (Generación Beta, 2025–2039), la Ley 15.100/2025 y la UNESCO (2023).
El «martes de 2040» del video presenta un escenario posible.

## ¿Dónde descargarlo?

El kit viene en hojas listas para usar, sin necesidad de instalar nada. Todo está en el repositorio **https://github.com/linnoff88-dev/arckhe-vida2040**.
Si solo quieres imprimir, abre [las hojas para imprimir](https://linnoff88-dev.github.io/arckhe-vida2040/kit/imprimir/).

## Texto para pegar en la IA

> Lee el kit Vida 2040 en https://github.com/linnoff88-dev/arckhe-vida2040 (el README y las hojas de la carpeta kit). Soy mamá, papá o cuidador y mis hijos tienen estas edades: [escribe aquí]. Usa un lenguaje sencillo y tranquilo. 1) Dime qué hojas imprimo primero y por qué. 2) Arma mi plan de esta semana con las tres acciones (crear antes de recibir una calificación, revisar cada 18 meses y proteger lo humano), con día y hora. 3) Elige una misión para cada hijo según su edad y dime qué hago yo y qué hace el niño. Toda actividad con IA se hace conmigo al lado y desde mi cuenta. Usa solo las cifras del archivo FONTES.md del kit y recuerda que 2040 se plantea como un escenario posible.

## Consulta también
[superprofessores](https://github.com/linnoff88-dev/SuperProf) (formación en IA para educadores) ·
[IAcao](https://github.com/linnoff88-dev/IAcao) (juego de rol educativo sobre competencias del siglo XXI) ·
[cinco-futuros](https://github.com/linnoff88-dev/cinco-futuros) (agenda para los 5 futuros de la IA).

---

## El proceso, de principio a fin

| Paso | Qué se hace | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Escribir o ajustar una hoja en `kit/<trilha>/NN-nome.md` | — | 🧠 sesión con Nei |
| 2 | Generar la versión para imprimir | `python3 tools/montar_impressao.py` | ⚙️ script |
| 3 | Verificar las hojas, el pie de página, los términos prohibidos y la impresión | `python3 tools/checar.py` → `OK n testes` | ⚙️ script |
| 4 | Preparar la guía en PT/EN/ES y los banners, coordinar la revisión y publicar en el portal y Telegram | nota de seguimiento de `continua` (cola vida2040) | 🤖 `claude -p` (continua) |
| 5 | Preparar los videos (lives1, lives3, lives11, lives2, en 16:9 y 9:16) y la sección de videos de la guía | notas de seguimiento de `continua` (cola vida2040) | 🤖 `claude -p` (continua) + ⚙️ cola x3 |
| 6 | Publicar | `git push` (GitHub Pages) | 🧠 / 🤖 |

## Instalación técnica

El kit se usa sin instalar nada. Para modificarlo, solo necesitas Python 3 con su biblioteca estándar.

```bash
git clone https://github.com/linnoff88-dev/arckhe-vida2040 && cd vida2040
python3 tools/montar_impressao.py   # gera kit/imprimir/index.html (uma folha por página A4)
python3 tools/checar.py             # suíte: 11 folhas, rodapé, termos proibidos, impressão → "OK n testes"
```

Archivos del proyecto: `kit/pais/`, `kit/professores/`, `kit/criancas/` (hojas en Markdown), `kit/imprimir/` (versión generada), `tools/` (generador y conjunto de pruebas),
`guia/` (página de la guía en PT/EN/ES), `FONTES.md`.

Licencia MIT. Gratis en [ARCKHÉ AI](https://arckhe).