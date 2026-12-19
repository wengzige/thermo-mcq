# ThermoMCQ · 化工热力学选择题

**多选题漏了哪一项？概念题换个条件，答案还一样吗？**

把题目和你选的答案一起发给 Codex，ThermoMCQ 会逐项判断，解释分歧出在哪儿。单选、判断题也能做，还可以直接发一整页截图。

这个 Skill 面向[天津大学《化工热力学》课程](https://www.icourse163.org/course/tju-1002579001)，按夏淑倩、马沛生、李永红主编的《化工热力学（第三版）》（化学工业出版社，2023）编排。非官方项目，不附教材 PDF。

## 🧩 我选了 A、C，D 要不要选？

> 绝热刚性容器中，隔板一侧是理想气体，另一侧是真空。抽去隔板，气体重新达到平衡。哪些量和原来相同？（多选）
>
> A. 温度　　B. 压强　　C. 内能　　D. 熵

**选 A、C。** 气体向真空膨胀，不做功，也没有热量交换，所以内能不变。理想气体的内能只取决于温度，温度也没变。体积增大，压强随之下降。

**D 为什么不选？** 绝热只说明没有热量交换。自由膨胀不可逆，有熵产生，所以气体的熵增加了。

如果改成气体推动活塞做**可逆绝热膨胀**呢？这次气体对外做功，内能、温度和压强都下降，反而只有 **D** 不变。[第 4 章 §4.2](references/exam/chapter-04.md) 里就有这两个概念的辨析。

## 它怎么判断选项？

教材的 [11 章、197 个小节](resources/section-index.csv)都有索引。我们把容易混淆的条件和反例整理成 [81 条概念辨析](references/exam/chapter-guide.md)，再把公式、适用范围和计算步骤归到 [32 张专题卡](references/compute-routing.md)里。

整套流程只用**一个 Agent**。它先独立判断每个选项，遇到疑点再按需检索相关章节和专题卡，复杂计算可以调用 Python 复核。练习题的答案只在自测时用。

<details>
<summary>展开看自测材料和 342 项数值检查</summary>

[自编练习](references/exam/evaluation.md)包含 55 道多选题和 60 条判断题。其中 18 组判断题把同一句话换个说法，再改一个物理条件，专门检验模型能否分清两者。比如“任何系统的熵都不会减少”，把“任何系统”换成“孤立系统”，结论就反过来了。

计算脚本有 [342 项数值检查](resources/REQUIREMENTS.md)。例如闪蒸的汽化率用二分法计算，再用 [Brent 法](resources/regression.py)独立求解对照。这些测试只验证程序，不能用来推算模型的答题准确率。

</details>

## 在 Codex 里试试

```bash
git clone https://github.com/wengzige/thermo-mcq.git "$HOME/.agents/skills/thermo-mcq"
```

也可以点 **Code → Download ZIP**。解压后把含 `SKILL.md` 的整个文件夹改名为 `thermo-mcq`，放进 `~/.agents/skills/`。

开个新对话，贴上题目，或者用支持读图的模型发一页截图。

```text
$thermo-mcq 先按题号列答案。第 3 题我选了 BC，帮我看看 A 到底该不该选。
```

复习时也可以让它“从第六章出三道相平衡多选题，一次一道，等我答完再讲”。

---

[@wengzige](https://github.com/wengzige) 设计并搭建了这个 Skill，Jiahe Chen（[@kiritokazuto-001](https://github.com/kiritokazuto-001)）提供了部分习题材料。欢迎非商业使用和改编，分享时请[保留署名并注明改动](LICENSE)。

## 一起改进 👋

哪道题它做错了？开个 [Issue](https://github.com/wengzige/thermo-mcq/issues)，告诉我们题目给了哪些条件、你对哪个选项有疑问就行。要是你有一句更好懂的解释，或是自己出了一道好题，也欢迎直接[提 PR](CONTRIBUTING.md)。
