# 化工热力学学习助手

这个 [Agent Skill](SKILL.md) 面向[天津大学本科《化工热力学》课程](https://www.icourse163.org/course/tju-1002579001)，按夏淑倩、马沛生、李永红主编的 **《化工热力学（第三版）》**（化学工业出版社，2023 年）编排。其他学校使用同一本教材的同学也可以按章复习。

把题目或截图发给 AI，让它解释选项、推导公式、复核数值，或按章节陪你练习。

**创始团队**

- **[@wengzige](https://github.com/wengzige)**　负责 Skill 的整体设计与搭建。
- **Jiahe Chen（[@kiritokazuto-001](https://github.com/kiritokazuto-001)）**　提供部分习题材料。

[参与改进](CONTRIBUTING.md) · [非商业使用与署名](LICENSE)

**先试一道判断题**　“气体通过绝热节流阀，压力降低，温度一定降低吗？”

> **不一定。** 稳态、绝热、无轴功且动能和势能变化可忽略时，节流前后焓相等。理想气体的焓只取决于温度，所以节流后温度不变。真实气体可能降温，也可能升温，还要看入口状态和降压范围。

把“一定降低吗”改成“这次降低了多少”，助手就需要知道介质、入口状态、出口压力和适用的物性模型。这也是它处理题目的方式，先弄清条件，再决定能算到哪一步。

## 安装后可以这样问

| 想做什么 | 可以直接发给助手的话 |
| --- | --- |
| 看懂错题 | 我上传了三道多选题的截图。按原题号列出答案，再解释我漏选的那一项。 |
| 弄清概念 | 绝热、等熵、等焓有什么区别？用透平、节流阀和喷管各举一个例子。 |
| 推导公式 | 从吉布斯自由能的全微分出发，推导一条 Maxwell 关系，写清每一步固定的变量。 |
| 复核计算 | 理想溶液中两组分液相摩尔分数各为 0.5，饱和蒸气压为 200 和 100 kPa。假定气相理想，求泡点压力和初生气相组成。 |
| 按章练习 | 从第 6 章相平衡中出 3 道练习，每次只问一题。等我回答后再解释错因，最后总结薄弱点。 |

截图需要所用的 AI 支持图片输入。一般概念讲解和下面的闪蒸示例都不需要教材 PDF。技能本身不提供聊天模型。

## 安装到 Codex

**不用命令行**　在 GitHub 点击 **Code → Download ZIP**，解压后把含有 `SKILL.md` 的文件夹改名为 `chemical-thermodynamics`，放进用户主目录的 `.agents/skills/`。完整路径应为 `~/.agents/skills/chemical-thermodynamics/SKILL.md`。保留同级的资料和脚本文件夹。

**已安装 Git**　也可以在 macOS、Linux 终端或 Windows PowerShell 中运行以下命令。若已有同名目录，请先确认原来的版本，避免覆盖本地修改。

```bash
git clone https://github.com/wengzige/chemical-thermodynamics.git "$HOME/.agents/skills/chemical-thermodynamics"
```

在 Codex 新对话里输入下面这句话。找不到技能时，检查解压后是否多嵌套了一层目录，再重启 Codex。参见 [Codex 技能安装说明](https://developers.openai.com/codex/skills/)。

```text
$chemical-thermodynamics 判断题：绝热过程一定等熵。请先给结论，再用一个反例解释。
```

可以用**理想气体向真空绝热自由膨胀**核对回答。这个过程既绝热又不可逆，气体熵增加。

<details>
<summary>只想试用一次，或使用其他能读取本地文件的 AI</summary>

下载并解压仓库，在助手中打开解压后的目录，发送下面这句话。能否自动发现技能、执行脚本或读取截图，取决于所用工具。

```text
请先读取当前目录的 SKILL.md，按它的指引回答。定温定压下，汽液平衡是否意味着两相各组分的摩尔分数都相同？
```

</details>

## 跑一个有标准结果的例子

二元混合物进料摩尔分数为 `(0.5, 0.5)`，给定平衡比 `K = (2, 0.5)`。闪蒸后多少进料变成了蒸气？两相组成各是多少？

在含有 `SKILL.md` 的目录打开终端。若使用上面的 Git 命令安装，先运行 `cd "$HOME/.agents/skills/chemical-thermodynamics"`。这个例子只用 Python 3.9+ 标准库，可以离线运行，无需 AI 或 API 密钥。Windows 可将 `python3` 换成 `py -3`。

```bash
python3 resources/calc.py --request examples/flash.json
```

| 输出字段 | 预期结果（四舍五入） |
| --- | --- |
| `beta`，进料中汽化的摩尔分率 | 0.5 |
| `x`，液相摩尔分数 | (0.3333, 0.6667) |
| `y`，气相摩尔分数 | (0.6667, 0.3333) |

取 1 mol 进料，气液各得 0.5 mol。第一组分在两相中的量合计为 `0.5 × 1/3 + 0.5 × 2/3 = 0.5 mol`，与进料吻合。结果依赖给定的 K 值，真实物系还需要合适的物性模型和相稳定性检查。

可修改[示例输入](examples/flash.json)继续试算。两个确认字段表示调用者已核对单位、基准和模型适用性。更多算法见[计算接口与单位](resources/CONTRACT.md)，求根与完整回归所需的依赖见[运行环境](resources/REQUIREMENTS.md)。

## 从哪一章开始

| 资料 | 适合什么时候打开 |
| --- | --- |
| [11 章学习路线](references/overview.md) · [术语表](references/glossary.md) | 找出状态性质、能量衡算与相平衡之间的联系 |
| [81 条分章概念辨析](references/exam/chapter-guide.md) | 阅读常见误区，分清命题的成立条件 |
| [32 个计算与分析专题](references/compute-routing.md) | 查阅[立方状态方程](references/capabilities/cubic-eos.md)、[定温定压闪蒸](references/capabilities/flash-vle.md)、[制冷与热泵](references/capabilities/refrigeration-heat-pump.md)等主题的输入、步骤和适用范围 |
| [自编练习与评分](references/exam/evaluation.md) | 按章导出 55 道选择题中的相关题目，或用 60 条判断命题练习辨别条件变化 |

## 资料来源与使用范围

本项目与高校、教材出版社和课程平台无隶属关系。参考教材 ISBN 为 978-7-122-43438-8。章节编号以[教材目录](references/overview.md)为准，线上课程的授课周次可能与之不同。仓库不含教材 PDF、电子附录、课程平台试卷或个人答卷。核对原文、图表和页码时，请使用自己合法取得的教材。[三处数值差异](resources/source-discrepancies.json)列出了印刷值和复算依据，尚未获得官方勘误确认。

脚本采用用户提供的参数，不包含完整物性数据库。学习计算不能替代工程设计审查。自动测试覆盖计算和评分程序，无法据此推断 AI 的答题准确率。

## 一起改进

发现推导漏了条件、算例有误，或想补一道好题？欢迎在 Issues 里贴出最小例子，也可以按[贡献指南](CONTRIBUTING.md)提交修改。请隐去个人信息，只分享有权公开的内容。

## 使用与署名

欢迎免费学习、修改和分享。未经相关权利人另行授权，请勿将本项目或改编版打包出售、接入收费答题服务，或用于其他商业目的。

- **学习资料、技能说明与自编练习**采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans)。分享时须署名、注明修改，分享改编内容须按相同或兼容许可授权。
- **Python 代码**采用[项目自定的非商业使用许可](LICENSE)。分发修改版时须保留署名、说明修改，并按相同条款向接收者提供对应源码。个人修改无需上传。

分享改编版时可以使用下面的署名，并按实际情况补充贡献者和修改内容。

> 本版基于[《化工热力学学习助手》](https://github.com/wengzige/chemical-thermodynamics)改编。原项目创始团队中，[@wengzige](https://github.com/wengzige) 负责 Skill 的整体设计与搭建，Jiahe Chen（[@kiritokazuto-001](https://github.com/kiritokazuto-001)）提供部分习题材料。
>
> 本版由 ______ 修改，主要改动为 ______。学习资料采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)，代码许可随附。

[完整许可](LICENSE)仅覆盖项目有权授权的内容。教材与第三方资料的权利归各自权利人所有。
