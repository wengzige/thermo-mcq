# 计算与工程分析选用指南

下表用于计算、推导、工程分析及确需详细公式的选择题；常规概念选择题无需加载。

## 按问题选用 32 张能力卡

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 纯物质相态判定与状态模型选择；相图相关计算与校验 | [phase-state](capabilities/phase-state.md) | [virial-eos](capabilities/virial-eos.md)、[cubic-eos](capabilities/cubic-eos.md)、[property-data](capabilities/property-data.md) |
| 维里方程与低密度气体体积；维里相关计算与校验 | [virial-eos](capabilities/virial-eos.md) | [cubic-eos](capabilities/cubic-eos.md)、[phase-state](capabilities/phase-state.md)、[mixture-eos](capabilities/mixture-eos.md) |
| RK／RKS(SRK)／PR 状态方程计算；PR相关计算与校验 | [cubic-eos](capabilities/cubic-eos.md) | [phase-state](capabilities/phase-state.md)、[mixture-eos](capabilities/mixture-eos.md)、[fugacity](capabilities/fugacity.md) |
| 对比态与普遍化维里估算；对比态相关计算与校验 | [corresponding-states](capabilities/corresponding-states.md) | [virial-eos](capabilities/virial-eos.md)、[phase-state](capabilities/phase-state.md)、[property-data](capabilities/property-data.md) |
| 混合物状态方程与混合规则；混合规则相关计算与校验 | [mixture-eos](capabilities/mixture-eos.md) | [cubic-eos](capabilities/cubic-eos.md)、[fugacity](capabilities/fugacity.md)、[vle-model](capabilities/vle-model.md) |
| 液体体积与密度估算；Rackett相关计算与校验 | [liquid-volume](capabilities/liquid-volume.md) | [phase-state](capabilities/phase-state.md)、[property-data](capabilities/property-data.md) |
| 基本热力学方程与 Maxwell 关系；Maxwell相关计算与校验 | [state-relations](capabilities/state-relations.md) | [enthalpy-entropy](capabilities/enthalpy-entropy.md)、[partial-molar](capabilities/partial-molar.md) |
| 焓变熵变与剩余性质路径；焓变相关计算与校验 | [enthalpy-entropy](capabilities/enthalpy-entropy.md) | [state-relations](capabilities/state-relations.md)、[phase-change](capabilities/phase-change.md)、[energy-balance](capabilities/energy-balance.md) |
| 相变焓熵、热力性质图表与干度；蒸发焓相关计算与校验 | [phase-change](capabilities/phase-change.md) | [enthalpy-entropy](capabilities/enthalpy-entropy.md)、[phase-state](capabilities/phase-state.md)、[steam-cycle](capabilities/steam-cycle.md) |
| 第一定律：封闭与稳流能量衡算；能量衡算相关计算与校验 | [energy-balance](capabilities/energy-balance.md) | [enthalpy-entropy](capabilities/enthalpy-entropy.md)、[exergy](capabilities/exergy.md)、[compression-expansion](capabilities/compression-expansion.md) |
| 第二定律、理想功、损失功与有效能；熵产生相关计算与校验 | [exergy](capabilities/exergy.md) | [energy-balance](capabilities/energy-balance.md)、[compression-expansion](capabilities/compression-expansion.md)、[steam-cycle](capabilities/steam-cycle.md) |
| 压缩、节流与绝热做功膨胀；压缩机相关计算与校验 | [compression-expansion](capabilities/compression-expansion.md) | [enthalpy-entropy](capabilities/enthalpy-entropy.md)、[energy-balance](capabilities/energy-balance.md)、[exergy](capabilities/exergy.md) |
| 蒸汽系统与 Rankine 动力循环；蒸汽相关计算与校验 | [steam-cycle](capabilities/steam-cycle.md) | [phase-change](capabilities/phase-change.md)、[compression-expansion](capabilities/compression-expansion.md)、[energy-balance](capabilities/energy-balance.md) |
| 蒸气压缩制冷与热泵 COP；制冷相关计算与校验 | [refrigeration-heat-pump](capabilities/refrigeration-heat-pump.md) | [compression-expansion](capabilities/compression-expansion.md)、[phase-change](capabilities/phase-change.md)、[energy-balance](capabilities/energy-balance.md) |
| 偏摩尔量、混合性质与 Gibbs-Duhem；偏摩尔相关计算与校验 | [partial-molar](capabilities/partial-molar.md) | [state-relations](capabilities/state-relations.md)、[fugacity](capabilities/fugacity.md)、[activity](capabilities/activity.md) |
| 纯组元与混合物逸度计算；逸度相关计算与校验 | [fugacity](capabilities/fugacity.md) | [cubic-eos](capabilities/cubic-eos.md)、[mixture-eos](capabilities/mixture-eos.md)、[activity](capabilities/activity.md)、[vle-model](capabilities/vle-model.md) |
| 活度、标准态与超额 Gibbs 自由能；活度相关计算与校验 | [activity](capabilities/activity.md) | [partial-molar](capabilities/partial-molar.md)、[fugacity](capabilities/fugacity.md)、[unifac](capabilities/unifac.md)、[vle-model](capabilities/vle-model.md) |
| 汽液平衡判据与模型选择；相平衡相关计算与校验 | [vle-model](capabilities/vle-model.md) | [fugacity](capabilities/fugacity.md)、[activity](capabilities/activity.md)、[bubble-dew](capabilities/bubble-dew.md)、[flash-vle](capabilities/flash-vle.md)、[phase-stability](capabilities/phase-stability.md) |
| 泡露点计算与迭代；泡点相关计算与校验 | [bubble-dew](capabilities/bubble-dew.md) | [vle-model](capabilities/vle-model.md)、[flash-vle](capabilities/flash-vle.md)、[phase-stability](capabilities/phase-stability.md) |
| 定温定压闪蒸与 K 值法；闪蒸相关计算与校验 | [flash-vle](capabilities/flash-vle.md) | [bubble-dew](capabilities/bubble-dew.md)、[vle-model](capabilities/vle-model.md)、[phase-stability](capabilities/phase-stability.md) |
| 相稳定性与汽液数据一致性检查；Gibbs-Duhem相关计算与校验 | [phase-stability](capabilities/phase-stability.md) | [vle-model](capabilities/vle-model.md)、[activity](capabilities/activity.md)、[flash-vle](capabilities/flash-vle.md) |
| 气液溶解、液液及固液／气固平衡入口；Henry相关计算与校验 | [other-equilibria](capabilities/other-equilibria.md) | [phase-stability](capabilities/phase-stability.md)、[activity](capabilities/activity.md)、[environment-partition](capabilities/environment-partition.md) |
| 物性数据选择、估算与溯源；物性相关计算与校验 | [property-data](capabilities/property-data.md) | [corresponding-states](capabilities/corresponding-states.md)、[liquid-volume](capabilities/liquid-volume.md)、[unifac](capabilities/unifac.md)、[software-audit](capabilities/software-audit.md) |
| 标准反应热与温度校正；反应焓相关计算与校验 | [reaction-heat](capabilities/reaction-heat.md) | [energy-balance](capabilities/energy-balance.md)、[reaction-equilibrium](capabilities/reaction-equilibrium.md)、[property-data](capabilities/property-data.md) |
| 单一化学反应平衡及平衡转化率；反应平衡相关计算与校验 | [reaction-equilibrium](capabilities/reaction-equilibrium.md) | [reaction-heat](capabilities/reaction-heat.md)、[fugacity](capabilities/fugacity.md)、[activity](capabilities/activity.md)、[multi-reaction](capabilities/multi-reaction.md) |
| 复杂反应平衡与 Gibbs 最小化；多反应相关计算与校验 | [multi-reaction](capabilities/multi-reaction.md) | [reaction-equilibrium](capabilities/reaction-equilibrium.md)、[phase-stability](capabilities/phase-stability.md)、[software-audit](capabilities/software-audit.md) |
| 环境分配系数、空气水分配与吸附入口；Kow相关计算与校验 | [environment-partition](capabilities/environment-partition.md) | [other-equilibria](capabilities/other-equilibria.md)、[activity](capabilities/activity.md)、[property-data](capabilities/property-data.md) |
| ASOG／UNIFAC 与 GE-EOS 选择；UNIFAC相关计算与校验 | [unifac](capabilities/unifac.md) | [activity](capabilities/activity.md)、[property-data](capabilities/property-data.md)、[vle-model](capabilities/vle-model.md) |
| 工程软件与 AI 协作计算审计；Aspen相关计算与校验 | [software-audit](capabilities/software-audit.md) | [property-data](capabilities/property-data.md)、[energy-balance](capabilities/energy-balance.md)、[vle-model](capabilities/vle-model.md)、[reaction-equilibrium](capabilities/reaction-equilibrium.md) |
| Linde／Claude 深冷循环与液化率；深冷相关计算与校验 | [cryogenic-liquefaction](capabilities/cryogenic-liquefaction.md) | [compression-expansion](capabilities/compression-expansion.md)、[refrigeration-heat-pump](capabilities/refrigeration-heat-pump.md)、[energy-balance](capabilities/energy-balance.md) |
| Joback 基团法估算沸点和临界性质；Joback相关计算与校验 | [joback-estimation](capabilities/joback-estimation.md) | [property-data](capabilities/property-data.md)、[corresponding-states](capabilities/corresponding-states.md)、[unifac](capabilities/unifac.md) |
| 固相吸附等温线与土壤分配系数；Freundlich相关计算与校验 | [adsorption](capabilities/adsorption.md) | [environment-partition](capabilities/environment-partition.md)、[property-data](capabilities/property-data.md) |

**非能力类查询**：
- 书名/作者/章节/整书概览 → overview.md
- 术语解释 → glossary.md
- 决策规则速查（不需要原文依据时） → cheatsheet.md
- 完整意图与关键词索引（本表未覆盖的意图先查这里） → capability-index.md
