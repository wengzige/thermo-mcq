# 汽液平衡判据与模型选择

## R — Reading（来源）

《化工热力学（第三版）》，6.1–6.2、6.4；pp.192–197、214–218（PDF 207–212）。基于相关章节的定义、关系式或章末总结提炼。把逸度相等转为适用于给定物系的 VLE 方程。 这里为转述和公式重建，不是教材逐字抄录；复杂关系或图表需复核原页。

## I — Interpretation（方法）

把逸度相等转为适用于给定物系的 VLE 方程。
先把物理系统、变量基准、已知量和未知量写清楚，再按假设建立关系。计算应提供可追踪的中间量、单位、可行解与误差，而不是只输出结论。此卡只覆盖 E 中明确写出的范围。

## A1 — Application Example（案例）

合成：低压理想液相 x1=x2=0.5，psat1=100,psat2=50 kPa，泡压 75 kPa，y1=2/3。

## A2 — Future Trigger（调用条件）

- 用户要求“汽液平衡判据与模型选择”或识别相应题型。
- 用户提供该类物性、组成、状态或设备数据，请求计算、推导或复算。
- 用户询问相关公式的适用性或模型选择。
- 语言信号：相平衡, 相律, EOS法, 活度系数法, Raoult, phi-phi, gamma-phi, VLE。
- 相邻能力：fugacity, activity, bubble-dew, flash-vle, phase-stability；跨域时先处理本卡问题的输入及输出，再按依赖加载相邻卡。

## E — Execution（输入、步骤、输出）

1. 输入组分、T/p、相组成、物系非理想性及参数。
2. 非反应相律 F=2+C−π（无额外约束）；平衡各相 T、p、各组元化学势或逸度相等。
3. EOS 法 y_i φhat_i^v p=x_i φhat_i^l p；活度法 y_i φhat_i^v p=x_i γ_i φ_i^sat psat_i exp[∫psat_i^p V_i^l dp/(RT)]。
4. 低压汽相近理想且 Poynting 修正小则 y_i p≈x_iγ_i psat_i；理想液相 γ=1 得 Raoult。
5. 按压力、物系和可用参数选择模型，计算残差及组成归一化，必要时稳定性分析。

计算辅助：可调用 calc.py 中对应函数；只在输入、模型与适用条件相符时使用。该脚本只计算已给参数，不包含物性数据库或 Aspen 实际运行能力。
实施约定：中间结果至少保留 6 位有效数字，终值依据原题/原始数据有效数字；缺输入须显式列出，不能静默猜测。对照原书结果时记录教材页码、相对/绝对误差；若与原书冲突保留两套结果并说明。

## B — Boundary（边界及停止条件）

高压不默认 Raoult；极性或强非理想体系必须验证 γ 模型；相律不是动力学；液相不互溶时需 LLE/VLLE。

引用教材的具体公式、表格或答案时须核对原页。计算前后按[模型、单位与校验要求](../../resources/CONTRACT.md)检查。

## 配套资源

[计算脚本](../../resources/calc.py) · [依赖与测试](../../resources/REQUIREMENTS.md) · [来源版本](../../resources/source-manifest.json) · [原页定位](../../resources/source-locator.py) · [数值差异记录](../../resources/source-discrepancies.json)
