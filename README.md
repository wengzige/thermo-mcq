# ThermoMCQ · 化工热力学选择题

把题目或截图发给 Codex，ThermoMCQ 会逐项判断。做**多选题**时，把自己的答案也贴上，看看漏了哪一项、又多选了哪一项。碰到**概念选择题**，还可以追问一句：“这句话加上什么条件才成立？”

这个 Skill 面向[天津大学《化工热力学》课程](https://www.icourse163.org/course/tju-1002579001)，用的是夏淑倩、马沛生、李永红主编的《化工热力学（第三版）》（化学工业出版社，2023）。非官方项目，不附教材 PDF。

## 🧩 试一道多选题

> 一个绝热刚性容器被隔板分成两部分，一侧装有理想气体，另一侧是真空。抽去隔板，气体重新达到平衡。哪些量和原来相同？（多选）
>
> A. 温度　　B. 压强　　C. 内能　　D. 熵

<details>
<summary>我选了 A、C，D 要不要选？（点开看解析）</summary>

**不用，选 A、C 就够了。** 气体向真空膨胀，不做功，也没有热量交换，所以内能不变。理想气体的内能只取决于温度，温度也就没变。体积变大了，压强会下降。

至于 D，绝热只说明没有热量交换。自由膨胀是不可逆过程，气体的熵会增加。

</details>

单选、判断题也能做。发一整页截图，就让它按原题号列答案，只讲你拿不准的几项。复习时，试试让它“从第六章出三道相平衡题，一次一道，等我答完再讲”。

[分章易错点](references/exam/chapter-guide.md) · [55 道多选题和 60 条判断练习](references/exam/evaluation.md) · [公式推导与计算](references/compute-routing.md)

## 在 Codex 里用

```bash
git clone https://github.com/wengzige/thermo-mcq.git "$HOME/.agents/skills/thermo-mcq"
```

也可以点 **Code → Download ZIP**，解压后把含 `SKILL.md` 的整个文件夹改名为 `thermo-mcq`，放进 `~/.agents/skills/`。

开个新对话，附上题目就能试。用截图的话，记得选支持读图的模型。

```text
$thermo-mcq 这几道多选题先按题号给答案。第 3 题我选了 BC，A 到底该不该选？
```

## 创始团队

[@wengzige](https://github.com/wengzige) 负责整个 Skill 的设计和搭建。Jiahe Chen（[@kiritokazuto-001](https://github.com/kiritokazuto-001)）提供了部分习题材料。

欢迎非商业使用和改编。分享时请保留署名、注明改动，详见[许可条款](LICENSE)和[转载示例](CONTRIBUTING.md#转载署名)。

## 一起改进 👋

哪道题把它难住了？欢迎开个 [Issue](https://github.com/wengzige/thermo-mcq/issues)，写下题目条件和你觉得有问题的选项。有更好懂的讲法，或者自己出了一道好题，也欢迎直接[提 PR](CONTRIBUTING.md)。
