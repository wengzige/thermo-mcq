# 模型、单位与计算校验

## 1. 回答分级
- `source-verified`：本次已查看原书对应页、公式及定义，版本哈希一致。能力卡是索引，不自动取得此状态。
- `computed-candidate`：已确认输入、单位、模型，脚本执行成功且残差满足预设要求；仍不是实测或全局稳定性保证。
- `estimated`：经验关联、假设参数或近似。列来源及适用区，不能替代实测。
- `needs-review`：缺原页、数据、相稳定性、模型参数或证据冲突。只给有条件的表达式，不给确定数值结论。
- `simulated` / `measured`：必须有真实软件运行输出 / 实验记录，包含模型版本、条件、单位和记录位置。未执行不得使用该标签。

## 2. 任务门禁
对于纯概念/选择题，只执行适用的来源、题干条件与逐项判断门禁；不强制编造数值输入。若选项涉及数值，则完整执行以下适用的计算门禁。
1. 明确物质、组成（摩尔/质量）、相、边界、已知/待求、参考态、标准态、绝压及绝对温度。摄氏温差等于 K 温差，绝对温度比和 RT 只能用 K。明确 Q/W 为体系收入正。
2. 选择模型前检验适用域；先检查数据来源和参数单位。缺 Tc、pc、omega、kij、活度模型参数、热容、相变数据等时，不用默认值替代。估算须经用户授权并标记。
3. 定量答案必须建立原始公式、逐项单位换算、计算过程；复杂公式先按源 PDF 页图核对上下标、分母、温度幂和正负号；未取得源页时注明。关键数值优先执行 calc.py 或可审计的独立计算。不得以抄写教材印刷答案代替复算。
4. 复核平衡/守恒残差、相稳定性、极限行为、模型适用性和有效数字；若任一失败则返工或给 needs-review。保留冲突，禁止放宽容差来匹配预期答案。工程分析不能代替规范设计与专业审查。
5. 输出清楚区分原书、用户输入、推导、假设、软件/脚本运行和讨论。页码须从原书或已核索引定位。严禁将公式索引中的出现位置当成准确推导证明。

## 3. 数值接口（Python 3.9+；立方方程与密度型维里求根依赖 NumPy）
示例：`python3 resources/calc.py --request examples/flash.json`。从 Skill 根目录运行；也可使用直接 Python import。CLI 只允许指定函数；缺参数、非有限值、越域、未确认基准或适用性时拒绝。`basis_confirmed` 与 `applicability_confirmed` 是调用者的核验承诺，不是自动量纲分析或模型认证。输入和输出不要混用绝对/相对温度、压力、浓度及基准。JSON 结果 `computed_candidate` 不是最终解。

```json
{"operation":"flash","inputs":{"z":[0.5,0.5],"K":[2,0.5]},"basis_confirmed":true,"applicability_confirmed":true}
```

| 函数 | 参数与基准 | 必须额外核验 |
|---|---|---|
| virial_p, virial_density | T K, p Pa, B m³/mol, C m⁶/mol；密度型仅气相候选 | 截断阶数、密度适用区，B 与 B′ 不混 |
| cubic, cubic_pressure | T/Tc K, p/pc Pa, V m³/mol, omega 无量纲（SRK/RKS/PR 必须显式给定），model RK/SRK/PR | 纯物质；候选根不等于稳定相；ln_phi 只适用同一纯组元 EOS |
| corresponding_virial, mixture_virial | Tr,pr,omega 无量纲；z 摩尔分数、B 矩阵同单位 | 经验关联适用区、B 交叉数据来源 |
| ideal_changes | T1,T2 K, p1,p2 Pa, Cp J/(mol K) | 理想气体且定 Cp；变 Cp 应积分 |
| quality | M,Ml,Mv 同状态与同基准；质量性质得到质量干度，摩尔性质得到摩尔分率 | 饱和两相、性质线性加和 |
| steady_energy | mdot kg/s,h1,h2 J/kg,Qdot W；轴功 W；摩尔基准也可但全套一致 | 单进单出稳流、动势能忽略；通用多股需完整衡算 |
| exergy | deltaH、deltaS、Q 全部同一物质/流量基准；T0 K | 单一环境 T0 换热，稳流、动势能忽略；多热源用完整熵衡算和热有效能；效率符号冲突/零功时不定义 |
| isentropic_T | T1 K, pr=p2/p1, k=Cp/Cv | 理想气体定 k、等熵 |
| rankine, refrigeration | h1..h4 同单位/基准，按能力卡状态编号 | 仅基本四状态循环；物性和等熵效率另求；COP 不是热机效率 |
| partial_binary, margules | x 为组分1摩尔分率，M/dMdx 同基准；A 无量纲 | 固定 T,p；单参数 Margules 的对称标准态 |
| raoult_bubble, raoult_dew | x/y 摩尔分数，psat 同压力单位 | 理想溶液+理想气相、给定 T；仅压力求解 |
| flash | z 摩尔分数、K 正数、tol 无量纲；返回相候选、beta、x/y 与残差 | 给定 K 的代数步骤；K 不固定时另作逸度迭代；临界或全 K≈1 不确定；泡/露点端点只是候选 |
| reaction_sum, lnK, vant_hoff | 化学计量 ν（产物正），标准 ΔG/ΔH J/mol-reaction，T K | 热化学相态和 p° 一致；van't Hoff 常 ΔH 近似 |
| reaction_ideal_gas | n0 mol, nu, K>0, T K, p/pstd Pa；默认 p°=100000 Pa 与教材一致 | 单一反应、理想气体，必须核元素守恒、相态、K 对应 T；边界极端值拒绝未认证数值 |
| joback | SB,ST,SP,SV 由表 7-2；nA 为含氢总原子数；输出 K、MPa、cm³/mol | 基团识别、增量来源、参数可用区；估算不是实测 |
| linde, claude | h 同质量基准，loss=温差损+冷损；Claude 的 M=节流支路质量分率 | 对应书图 4-33/34、膨胀机条件；液化率不得超过节流支路 |
| adsorption | cw mol/L, cs mol/kg, foc 0..1（>0）；Kd/Koc L/kg | 平衡吸附；非线性 Kd 随浓度 |
| henry_pc | Kaw=cg/cw（同 mol/m³），T K；输出 Pa·m³/mol | 稀溶液、理想气；勿与压力/摩尔分数形式混用 |

## 4. 工程软件边界
- CoolProp/thermo/Aspen Plus：先检查环境、库版本、流体/混合物支持和可用参数；不执行时只能提供操作方案或待执行脚本。使用同一参考态比较焓、熵的差值，明确 SI 或软件默认单位和物性方法。
- EOS 与活度模型不是通用任选：低压气体先验证理想性；非极性/轻烃可考虑 PR/SRK，强极性非理想液体需匹配可靠参数的 gamma-phi；电解质、缔合、临界、多液相另审。缺参数不自动设 kij=0。
- 双重数值校验：候选根必须代回原始方程，闪蒸检查归一/组分守恒/逸度，反应检查元素与约束、平衡残差；相平衡需要全局稳定性或相应验证，不能只凭局部根。

## 5. 已知冲突与范围
参见[数值差异](source-discrepancies.json)、[小节覆盖范围](coverage.csv)和[章节索引](section-index.csv)。三个教材数值差异未经官方勘误确认，报告两套数值和条件。原 PDF 不包含电子版物性附录；没有做全部公式、模型及真实 AI 宿主盲测。
