<p align="center"><strong>简体中文</strong>　·　<a href="README.en.md">English</a></p>

# ![ThermoMCQ · 化工热力学选择题](assets/thermo-mcq.svg)

**多选题漏了哪一项？概念题换个条件，答案还一样吗？**

把化工热力学题目和你选的答案一起发给 Codex，ThermoMCQ 会逐项判断，解释分歧出在哪儿。单选、判断题也能做，还可以直接发一整页截图。

这个 Skill 面向[天津大学《化工热力学》课程](https://www.icourse163.org/course/tju-1002579001)，按夏淑倩、马沛生、李永红主编的《化工热力学（第三版）》（化学工业出版社，2023）编排。非官方项目，不附教材 PDF。

[安装与试用](#在-codex-里试试)　·　[按章复习](references/exam/chapter-guide.md)　·　[计算示例](#自己跑一次闪蒸计算)　·　[参与改进](CONTRIBUTING.md)

## 🧩 我选了 A、C，D 要不要选？

> 绝热刚性容器中，隔板一侧是理想气体，另一侧是真空。抽去隔板，气体重新达到平衡。哪些量和原来相同？（多选）
>
> A. 温度　　B. 压强　　C. 内能　　D. 熵

**选 A、C。** 这是理想气体的**绝热自由膨胀**。气体不对外做功，也没有热量交换。由热力学第一定律可得 ΔU = 0。理想气体的内能只取决于温度，所以温度不变，体积增大后压强下降。

**D 为什么不选？** 这个闭口系统没有热量交换，熵交换为零。自由膨胀不可逆，**熵产生**大于零，所以气体的熵增加了。

如果改成气体推动活塞做**可逆绝热膨胀**呢？这次气体对外做功，内能、温度和压强都下降，反而只有 **D** 不变。[第 4 章 §4.2](references/exam/chapter-04.md) 里就有这两个概念的辨析。

## 它怎么判断选项？

教材的 [11 章、197 个小节](resources/section-index.csv)都有索引。我们把容易混淆的条件和反例整理成 [81 条概念辨析](references/exam/chapter-guide.md)，再把公式、适用范围和计算步骤归到 [32 张专题卡](references/compute-routing.md)里。

ThermoMCQ 采用**单 Agent 架构**。模型先逐项判断，遇到疑点再按需检索相关章节和专题卡。涉及数值计算时，可以调用 Python 检查方程残差和物料衡算。练习题的答案只在自测时用。

<details>
<summary>展开看自测材料和 342 项数值检查</summary>

[自编练习](references/exam/evaluation.md)包含 55 道多选题和 60 条判断题。其中有 18 组**语义对照题**，每组包含原命题、同义改写和改变物理条件后的变式。比如“任何系统的熵都不会减少”，把“任何系统”换成“孤立系统”，结论就反过来了。

计算脚本有 [342 项数值检查](resources/REQUIREMENTS.md)。以给定 K 值的闪蒸为例，脚本用二分法求解 Rachford–Rice 方程，回归测试再用 [Brent 法](resources/regression.py)独立复核汽化率。这些测试只验证程序，不能用来推算模型的答题准确率。

</details>

## 在 Codex 里试试

只做题、看解析，无需另装 Python。安装到个人技能目录后，其他项目也可以使用。

```bash
git clone https://github.com/wengzige/thermo-mcq.git "$HOME/.agents/skills/thermo-mcq"
```

也可以点 **Code → Download ZIP**。解压后把含 `SKILL.md` 的整个文件夹改名为 `thermo-mcq`，放进 `~/.agents/skills/`。

> 💡 **选模型也算一道单选题。** 建议优先选推理能力强的模型。ThermoMCQ 能帮忙查公式、核对条件，最后能不能读懂选项里的弯弯绕绕，还得看模型的功底。

开个新对话，贴上题目。发截图的话，记得选支持读图的模型。

```text
$thermo-mcq 先按题号列答案。第 3 题我选了 BC，帮我看看 A 到底该不该选。
```

复习时也可以让它“从第六章出三道相平衡多选题，一次一道，等我答完再讲”。

**英文题也可以。** 默认跟着你的提问语言回答。试试把同一道题换成英文问，或者直接说“用中文讲解，保留英文术语”。[术语表](references/glossary.md)有中英对照，章节笔记和离线题库主要用中文。

```text
$thermo-mcq Does adiabatic always mean isentropic? Give one counterexample.
```

<details>
<summary>找不到技能，或只想临时试一下？</summary>

检查文件是否在 `~/.agents/skills/thermo-mcq/SKILL.md`，留意解压后有没有多套一层目录。仍然找不到时，重启 Codex。

只试一次的话，用能读本地文件的模型打开解压目录，告诉它“请先读当前目录的 SKILL.md，再帮我分析这道题”。需要查教材原话或图表时，请另附你有权使用的原页。

</details>

## 自己跑一次闪蒸计算

不打开 Codex 也能算。进入含 `SKILL.md` 的目录，用 Python 3.9+ 运行下面这行。这个例子只用标准库。

```bash
python3 resources/calc.py --request examples/flash.json
```

[示例进料](examples/flash.json)中两种组分各占一半，给定平衡比 K = (2, 0.5)。结果应为汽化率 `β ≈ 0.5`，液相组成 `x ≈ (0.3333, 0.6667)`，气相组成 `y ≈ (0.6667, 0.3333)`。这是给定 K 值的代数解，真实物系还要检查模型适用性和相稳定性。

[计算接口与单位](resources/CONTRACT.md) · [可选依赖与测试](resources/REQUIREMENTS.md) · [自编题导出与评分](references/exam/evaluation.md)

---

[@wengzige](https://github.com/wengzige) 设计并搭建了这个 Skill，Jiahe Chen（[@kiritokazuto-001](https://github.com/kiritokazuto-001)）提供了部分习题材料，并结合习题对 Skill 进行了调优。欢迎非商业使用和改编，分享时请[保留署名并注明改动](LICENSE)。学习资料和插画采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans)，Python 代码另有非商业许可。

## 一起改进 👋

哪道题它做错了？开个 [Issue](https://github.com/wengzige/thermo-mcq/issues)，告诉我们题目给了哪些条件、你对哪个选项有疑问就行。要是你有一句更好懂的解释，或是自己出了一道好题，也欢迎直接[提 PR](CONTRIBUTING.md)。
