# 活度、标准态与超额 Gibbs 自由能

## R — Reading（来源）

《化工热力学（第三版）》，5.6；pp.165–185（PDF 180–200）。基于相关章节的定义、关系式或章末总结提炼。按标准态和物系选活度模型并计算液相组分逸度。 这里为转述和公式重建，不是教材逐字抄录；复杂关系或图表需复核原页。

## I — Interpretation（方法）

按标准态和物系选活度模型并计算液相组分逸度。
先把物理系统、变量基准、已知量和未知量写清楚，再按假设建立关系。计算应提供可追踪的中间量、单位、可行解与误差，而不是只输出结论。此卡只覆盖 E 中明确写出的范围。

## A1 — Application Example（案例）

合成：A=1,x1=x2=0.5，则 γ1=γ2=e^0.25≈1.2840,G^E/(RT)=0.25。

## A2 — Future Trigger（调用条件）

- 用户要求“活度、标准态与超额 Gibbs 自由能”或识别相应题型。
- 用户提供该类物性、组成、状态或设备数据，请求计算、推导或复算。
- 用户询问相关公式的适用性或模型选择。
- 语言信号：活度, 活度系数, 标准态, Henry, NRTL, Wilson, UNIQUAC, Margules, activity coefficient。
- 相邻能力：partial-molar, fugacity, unifac, vle-model；跨域时先处理本卡问题的输入及输出，再按依赖加载相邻卡。

## E — Execution（输入、步骤、输出）

1. 输入 T,p,x、标准态、物系和模型参数。
2. a_i=fhat_i/f_i^ref=γ_i x_i（摩尔分数标准）；对称标准态 γ_i→1 当 x_i→1，不对称 Henry 标准态对溶质 γ_i*→1 当 x_i→0；使用同一 fhat 换算标准态，不能直接移植 γ。
3. 对称标准态 G^E=RTΣ x_i lnγ_i，RT lnγ_i=(∂(nG^E)/∂n_i)_{T,p,n_j}。
4. 按数据适用性选 Margules、van Laar、Wilson、NRTL、UNIQUAC；参数来源、单位、温区明确。
5. 二元单参数 Margules 例 G^E/(RT)=A x1x2，lnγ1=A x2²,lnγ2=A x1²。
6. 输出 γ、fhat、GE 和极限检查。

计算辅助：可调用 calc.py 中对应函数；只在输入、模型与适用条件相符时使用。该脚本只计算已给参数，不包含物性数据库或 Aspen 实际运行能力。
实施约定：中间结果至少保留 6 位有效数字，终值依据原题/原始数据有效数字；缺输入须显式列出，不能静默猜测。对照原书结果时记录教材页码、相对/绝对误差；若与原书冲突保留两套结果并说明。

## B — Boundary（边界及停止条件）

Wilson 常规模型不宜描述液液分相；电解质应选电解质模型；不能无数据自造 NRTL 参数；不要将理想气体与理想溶液混为一谈。

引用教材的具体公式、表格或答案时须核对原页。计算前后按[模型、单位与校验要求](../../resources/CONTRACT.md)检查。

## 配套资源

[计算脚本](../../resources/calc.py) · [依赖与测试](../../resources/REQUIREMENTS.md) · [来源版本](../../resources/source-manifest.json) · [原页定位](../../resources/source-locator.py) · [数值差异记录](../../resources/source-discrepancies.json)
