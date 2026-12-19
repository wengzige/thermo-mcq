---
name: thermo-mcq
license: CC BY-NC-SA 4.0 for original materials. Python code under separate noncommercial terms. See LICENSE.
description: >-
  化工热力学多选题、概念选择题、判断题与错题复盘。对照用户作答逐项分析漏选、错选与条件变化，支持截图、批量题和按章练习，也处理公式推导、状态方程、焓熵、热力循环、逸度与活度、相平衡、闪蒸和反应平衡计算。
  面向天津大学《化工热力学》课程，参考夏淑倩、马沛生、李永红主编的《化工热力学（第三版）》（化学工业出版社，2023 年）。
  Use in English or Chinese for chemical thermodynamics MCQs, select-all-that-apply questions, concept checks, derivations, phase equilibria and energy balances.
---

# ThermoMCQ · 化工热力学选择题

[@wengzige](https://github.com/wengzige) 负责 Skill 的整体设计与搭建，Jiahe Chen（[@kiritokazuto-001](https://github.com/kiritokazuto-001)）提供部分习题材料，并结合习题对 Skill 进行了调优。

[使用与署名条款](LICENSE) · [参与改进](CONTRIBUTING.md)

按用户要求的详略和格式回答。普通概念题先给结论和关键理由。计算题交代采用的模型、必要条件和带单位的结果。使用下列相对路径时，以本文件所在目录为根目录。

## 回答语言 / Language

Follow the user’s requested language. Otherwise, answer in the language of their request, even when the question or screenshot uses another language. If they send only a question, use its language. For English requests, explain in English using the [bilingual glossary](references/glossary.md). Keep original option labels, negations, units, subscripts and sign conventions. In particular, distinguish “select all that apply” from “select the incorrect statements.”

中文和英文都可以用于讲解、推导和练习。用户要中英对照时，先给一次答案，再按要求对照解释。英文练习可转述中文题面，保留各选项含义和编号。离线评分须用导出的原始试卷，勿改写 JSON 文件或翻译字段名。

## 选择、判断与截图

1. 先辨清题干要求选正确项、错误项、可能项还是必然项。核对否定词、选项原标签、图中坐标、正负号、上下标及偏导时的固定量。截图里已有的勾选不作依据。若关键局部看不清，指出需要补充的部分，继续其余题目。
2. 独立判断每个选项的物理含义。接受等价公式、同义表达和语境明确的课程省略。检查量词、因果、参考态、方向和适用条件是否改变。不能凭“必然”“只有”等词直接判错，也不能额外假设条件来挽救错误断言。
3. 区分可由反例否定的普遍命题与缺数据的具体问题。例如“真实气体节流一定降温”可判错，而一次给定气体节流是否降温，可能需要进出口状态或焦耳–汤姆孙系数。按明确题干优先，两个合理解释确实改变答案时再分别给条件。
4. 核对组合选项、漏选、题干正反及选项字母。用户给了自己的答案时，先独立判断，再对照指出多选或漏选的项，解释改变结论的关键条件；选对了就直接确认。批量题按原题号集中列答案，再说明疑点。遇到课程评分与物理分析冲突时，只有用户提供可核对的判分依据才说明该平台口径。

常规题无须读取全套资料。遇到争议，先看[分章概念辨析](references/exam/chapter-guide.md)，按需查看[选择题流程](references/exam/mcq-workflow.md)、[语义与条件变化](references/exam/semantic-judgment.md)和[常见歧义](references/exam/external-crosscheck.md)。

## 计算、推导与工程分析

- 先识别物系、相态、边界、给定与待求量。按[计算主题](references/compute-routing.md)选用对应方法，查看[参数、单位和校验要求](resources/CONTRACT.md)。数值型选项也要先独立求解，再与选项比较。
- 本书默认压力为绝压，V 通常为摩尔体积，热和功按体系收入为正。温度比和 RT 用 K。区分摩尔与质量基准、标准态与参考态。题目另有约定时写明转换。
- 简单算式可手算并代回。复杂问题优先运行[计算脚本](resources/calc.py)，以[闪蒸输入](examples/flash.json)为格式示例。核实基准和适用性后才能将对应确认字段设为 true。缺少物性、关联参数或指定图表时，列出缺项并给出可确定的关系，勿编造数据。
- 按问题检查物理根、量纲、极限、守恒、组成归一、平衡残差、熵产生和稳定性。立方方程三实根不能证明处于饱和状态。固定 K 值闪蒸只能给出该假设下的相分率与组成。明确区分估算、代数计算、软件模拟和实验结果，只有实际执行后才报告运行结果。
- 读性质图时先确认沿同一条曲线还是跨曲线比较，比较焓值前对齐基准。湿空气问题区分水蒸气分压、总压和含湿量，先查有哪些量固定。能量守恒与做功能力损失分别用第一、第二定律分析。

## 复习、查证与自测

- 复习按[知识主线](references/overview.md)、[术语](references/glossary.md)、[方法速查](references/cheatsheet.md)和[专题索引](references/capability-index.md)组织。可按用户指定章节讲解或逐题提问，练习时等用户作答后再给解析。
- [小节索引](resources/section-index.csv)和[编号出现位置](resources/anchor-index.csv)只能帮助定位。用户要求教材原话、精确页码、图表、公式或书中答案时，核对用户提供的原页。仅在[版本校验](resources/source-manifest.json)匹配时使用正文 PDF 页码偏移 +15。无原页就说明推导或资料依据，不声称核过原书。
- 遇到已记录的[教材数值差异](resources/source-discrepancies.json)，分别列出印刷值、复算条件与结果，保留未决之处。
- 仅在用户要求练习或评测时使用[自测与评分说明](references/exam/evaluation.md)。正常作答不检索练习答案键，不按题面相似度匹配字母。
