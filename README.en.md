<p align="center"><a href="README.md">简体中文</a>　·　<strong>English</strong></p>

# ![ThermoMCQ · Chemical thermodynamics multiple-choice questions](assets/thermo-mcq.svg)

**Missed an option? Would your answer change if just one assumption changed?**

Give Codex a chemical thermodynamics question and the choices you picked. ThermoMCQ checks each option and explains where your reasoning and the answer diverge. It also handles single-answer questions, true/false statements and full-page screenshots.

This unofficial skill follows [Tianjin University’s Chemical Thermodynamics course](https://www.icourse163.org/course/tju-1002579001) and the third edition of *化工热力学* (*Chemical Thermodynamics*), edited by Shuqian Xia, Peisheng Ma and Yonghong Li (Chemical Industry Press, 2023). The textbook PDF is not included.

[Get started](#try-it-in-codex) · [Chapter notes in Chinese](references/exam/chapter-guide.md) · [Run a calculation](#run-a-flash-calculation) · [Contribute](#help-improve-thermomcq)

## 🧩 I picked A and C. Should I pick D too?

> A partition divides a rigid, insulated tank. One side holds an ideal gas and the other is a vacuum. The partition is removed. Once the gas reaches equilibrium again, which quantities are unchanged? Select all that apply.
>
> A. Temperature　 B. Pressure　 C. Internal energy　 D. Entropy

**A and C are enough.** This is an adiabatic free expansion. The gas does no work against a vacuum and exchanges no heat. By the first law, ΔU = 0. For a fixed amount of ideal gas, internal energy depends only on temperature, so the temperature stays constant. The gas occupies a larger volume, so its pressure falls.

**Why leave out D?** No entropy crosses the boundary of this closed, insulated system. But free expansion is irreversible, so entropy is generated inside the tank. The entropy of the gas increases.

Now let the gas push a piston in a **reversible adiabatic expansion**. It does work, so its internal energy and temperature fall, as does its pressure. This time **only D** stays the same. See [Chapter 4, §4.2](references/exam/chapter-04.md) for the distinction.

## How does it check an option?

The [chapter index](resources/section-index.csv) covers 197 sections across 11 chapters. We collected assumptions and counterexamples in [81 concept notes](references/exam/chapter-guide.md) and grouped equations, model limits and calculation steps into [32 topic guides](references/compute-routing.md).

A **single agent** assesses each option, consulting those notes and guides as needed. It can run Python to check equation residuals and material balances. The practice answer keys are reserved for self-assessment.

<details>
<summary>Explore the practice sets and 342 numerical checks</summary>

The [practice sets](references/exam/evaluation.md) contain 55 multiple-select questions and 60 statements to classify as true, false or undetermined. The latter include 18 groups of three. Each group starts with a claim, rephrases it, then changes a physical condition. Consider “The entropy of any system cannot decrease.” Replace “any system” with “an isolated system” and the verdict flips.

The calculation scripts have [342 numerical checks](resources/REQUIREMENTS.md). For a fixed-K flash, for example, the solver uses bisection on the Rachford–Rice equation. A regression test independently checks the vapor fraction with [Brent’s method](resources/regression.py). These checks measure the behavior of the software. They do not measure how accurately a model answers exam questions.

</details>

## Try it in Codex

Reading explanations and working through questions requires no separate Python installation. To make ThermoMCQ available across projects, clone it into your personal skills directory.

```bash
git clone https://github.com/wengzige/thermo-mcq.git "$HOME/.agents/skills/thermo-mcq"
```

Or choose **Code → Download ZIP**, extract it, rename the folder containing `SKILL.md` to `thermo-mcq`, and move the entire folder into `~/.agents/skills/`.

> 💡 **Your first multiple-choice question is which model to use.** Pick one with strong reasoning skills. ThermoMCQ can point it to the right equation, but the model still has to catch that sneaky “except.”

Start a new conversation and paste your question. For screenshots, choose a model that can read images.

```text
$thermo-mcq List the answers by question number. For #3 I chose B and C. Should I also pick A?
```

Studying for a quiz? Try “Give me three multiple-select questions on phase equilibrium from Chapter 6. Ask one at a time and wait for my answer before explaining.”

**English and Chinese both work.** By default, the skill follows the language of your request. You can also ask for an English explanation of a Chinese question, or for key terms in both languages. The [glossary](references/glossary.md) is bilingual. Most chapter notes and the offline question bank are in Chinese.

```text
$thermo-mcq Does adiabatic always mean isentropic? Give one counterexample.
```

<details>
<summary>Can’t find the skill, or just want to try it once?</summary>

Check that the file is at `~/.agents/skills/thermo-mcq/SKILL.md`. An extra folder after unzipping is easy to miss. Restart Codex if the skill still doesn’t appear.

For a one-off question, open the extracted folder in a file-aware assistant and ask it to read `SKILL.md` before solving the problem. For exact textbook wording or figures, supply the relevant page if you have permission to share it.

</details>

## Run a flash calculation

You can run the solver without Codex. From the directory containing `SKILL.md`, run the following command with Python 3.9 or later. This example uses only the standard library.

```bash
python3 resources/calc.py --request examples/flash.json
```

The [example feed](examples/flash.json) is equimolar with fixed equilibrium ratios K = (2, 0.5). Expect a vapor fraction of `β ≈ 0.5`, liquid mole fractions `x ≈ (0.3333, 0.6667)` and vapor mole fractions `y ≈ (0.6667, 0.3333)`. This solves the fixed-K material balance. A real mixture still requires a suitable property model and a phase stability check.

Further reading in Chinese · [Inputs and units](resources/CONTRACT.md) · [Dependencies and tests](resources/REQUIREMENTS.md) · [Export and grade exercises](references/exam/evaluation.md)

---

[@wengzige](https://github.com/wengzige) designed and built this skill. Jiahe Chen ([@kiritokazuto-001](https://github.com/kiritokazuto-001)) contributed exercise materials and refined the skill based on them. Noncommercial use and adaptations are welcome. Please [keep the credits and describe your changes](LICENSE) when sharing. Original learning materials and artwork are covered by [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The Python code has separate noncommercial terms.

## Help improve ThermoMCQ

Did it miss an option? [Open an issue](https://github.com/wengzige/thermo-mcq/issues) in English or Chinese with the assumptions, the disputed choice and what you expected. A clearer explanation or an original problem is welcome too. [Send a pull request](CONTRIBUTING.md) and tell us how you checked it. Only contribute material you have the right to share. Contributions follow the [license](LICENSE) for the relevant files.
