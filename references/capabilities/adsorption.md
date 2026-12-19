# 固相吸附等温线与土壤分配系数

## R — Reading（来源）

《化工热力学（第三版）》，9.6；pp.326–328；式9-37–9-45（PDF 341–343）。基于相关章节的定义、关系式或章末总结提炼。用环境热力学的固液浓度基准计算吸附及土壤分配。 这里为转述和公式重建，不是教材逐字抄录；复杂关系或图表需复核原页。

## I — Interpretation（方法）

用环境热力学的固液浓度基准计算吸附及土壤分配。
先把物理系统、变量基准、已知量和未知量写清楚，再按假设建立关系。计算应提供可追踪的中间量、单位、可行解与误差，而不是只输出结论。此卡只覆盖 E 中明确写出的范围。

## A1 — Application Example（案例）

合成：cw=0.01 mol/L,cs=0.02 mol/kg,foc=0.05，则 Kd=2 L/kg,Koc=40 L/kg 有机碳。

## A2 — Future Trigger（调用条件）

- 用户要求“固相吸附等温线与土壤分配系数”或识别相应题型。
- 用户提供该类物性、组成、状态或设备数据，请求计算、推导或复算。
- 用户询问相关公式的适用性或模型选择。
- 语言信号：Freundlich, Langmuir, 吸附, Kd, Koc, adsorption isotherm。
- 相邻能力：environment-partition, property-data；跨域时先处理本卡问题的输入及输出，再按依赖加载相邻卡。

## E — Execution（输入、步骤、输出）

1. 输入 cw (mol/L)、cs (mol/kg 固体)、模型参数、foc 或 fom。
2. Freundlich cs=KF cw^n；Langmuir cs=Γmax KL cw/(1+KL cw)。
3. Kd=cs/cw，单位 L/kg；Ksw=Kd ρs（ρs 用 kg/L，则无量纲），Koc=Kd/foc，Kom=Kd/fom。
4. 若给定水量与固体量，总量守恒 n=cw Vw+cs ms，联立吸附等温线求 cw。
5. 输出浓度、分配比、量纲与模型范围。

计算辅助：可调用 calc.py 中对应函数；只在输入、模型与适用条件相符时使用。该脚本只计算已给参数，不包含物性数据库或 Aspen 实际运行能力。
实施约定：中间结果至少保留 6 位有效数字，终值依据原题/原始数据有效数字；缺输入须显式列出，不能静默猜测。对照原书结果时记录教材页码、相对/绝对误差；若与原书冲突保留两套结果并说明。

## B — Boundary（边界及停止条件）

Freundlich 指数形式取教材 n，不默认为1/n；Kd 非线性等温线下不是常数；foc 必须为质量分数且大于0；不得把 Kd 和无量纲 Ksw 混用。

引用教材的具体公式、表格或答案时须核对原页。计算前后按[模型、单位与校验要求](../../resources/CONTRACT.md)检查。

## 配套资源

[计算脚本](../../resources/calc.py) · [依赖与测试](../../resources/REQUIREMENTS.md) · [来源版本](../../resources/source-manifest.json) · [原页定位](../../resources/source-locator.py) · [数值差异记录](../../resources/source-discrepancies.json)
