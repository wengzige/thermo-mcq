# 核心术语（与教材符号尽量一致）

| 符号/术语 | 英文 | 含义与基准 |
|---|---|---|
| p | pressure | 绝对压力；Pa/kPa/MPa 显式换算 |
| T / t | temperature | K / 摄氏度；绝对温度比和RT用K |
| V | molar volume | 通常是 m³/mol；闪蒸V可能指汽相流量，核对局部定义 |
| U,H,S | internal energy, enthalpy, entropy | 状态量；同摩尔或质量基准 |
| A,G | Helmholtz, Gibbs energy | 自由能；EOS的A是另一个量 |
| Z | compressibility factor | pV/RT，无量纲 |
| Tc,pc,Vc,Zc | critical properties | 临界参数 |
| Tr,pr | reduced temperature, pressure | T/Tc、p/pc |
| ω | acentric factor | 以Tr=0.7的对比饱和蒸气压定义 |
| B,C | virial coefficients | 体积型；B m³/mol、C m⁶/mol；B′、C′为压力型 |
| EOS | equation of state | 状态方程 |
| RK/RKS/SRK/PR | cubic EOS | 立方状态方程，参数不可混 |
| M^R | residual property | 同T,p真实量减理想气体量 |
| Cp,Cv | heat capacities | 需分质量/摩尔、压力/体积 |
| q / quality | vapor quality | 饱和两相中汽相分率，与性质基准一致 |
| Q,W,Ws | heat, work, shaft work | 教材系统收入为正；非状态量 |
| Sgen | entropy generation | 不可逆熵产生，非负 |
| Wid,WL | ideal work, lost work | 理想功、损失功 |
| ηt | thermodynamic efficiency | 做功/耗功定义不同；不等于等熵效率 |
| Ex | exergy / available energy | 有效能，相对于指定环境基态 |
| COP | coefficient of performance | 制冷或供热系数，可大于1 |
| x,y,z | mole fraction | 液、汽、进料摩尔分数 |
| Mbar_i | partial molar property | 总量对组分摩尔数的偏导 |
| μ_i | chemical potential | 组分化学势，偏摩尔Gibbs能 |
| f, fhat_i | fugacity | 纯组元/混合组分逸度，压力单位 |
| φ, φhat_i | fugacity coefficient | 无量纲，区别纯物质和混合组分 |
| a_i, γ_i | activity, activity coefficient | 指定标准态下的无量纲量 |
| GE | excess Gibbs energy | 真实溶液相对于理想混合物的超额Gibbs自由能 |
| K_i | phase equilibrium ratio | yi/xi；与反应平衡K区别 |
| β | vapor fraction | 汽相摩尔流量/进料总摩尔流量 |
| VLE/LLE/VLLE | phase equilibria | 汽液/液液/汽液液平衡 |
| GLE/SLE/GSE | phase equilibria | 气液/固液/气固平衡 |
| psat | saturation vapor pressure | 给定纯物质温度下的饱和蒸气压 |
| H_i | Henry coefficient | 注意p/x与p/c单位不同 |
| ν_i,ξ | stoichiometry, extent | 计量系数与反应进度 |
| ΔrH°,ΔrG° | standard reaction changes | 对标准态、反应进度的变化量 |
| K,Qr | equilibrium constant, reaction quotient | K无量纲、随T；Qr依实际组成 |
| Kow,Kaw | partition coefficients | 辛醇/水、空气/水平衡浓度比 |
| Kd,Koc | distribution coefficients | 固液分配、按有机碳归一 |
| UNIFAC,ASOG | group contribution | 依据结构基团估计活度系数 |

源教材术语表见印刷pp.359–365。本表是核心术语子集，补充符号和实现约定，不是完整复录。
