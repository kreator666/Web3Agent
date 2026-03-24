# zhuanzhuan Skill 实施计划（Forge 模拟盘版）

## 目标与边界
- 目标：把自然语言意图转为可执行 DeFi 策略，并通过日志与知识库增量实现持续进化。
- 首期范围：以太坊主网，协议仅 `Lido` / `Aave V3` / `Uniswap V2`。
- 执行模式：先 Forge 模拟盘，再小额实盘。

## Phase 0：规格与风控固化（1-2 天）
- 将 `zhuanzhuan.md` 固化为可执行规格：输入、输出、失败处理、熔断规则。
- 定义策略 DSL：目标收益、最大回撤、滑点上限、单笔金额上限、单日亏损上限、gas 上限。
- 明确验收指标：模拟收益、最大回撤、失败率、风控拦截覆盖率。

## Phase 1：Forge 模拟盘闭环（3-5 天）
- 建立流程：`NL -> Intent -> StrategyPlan -> TxPlan`。
- 用 Foundry 进行主网仿真：
  - `forge test --fork-url <RPC_URL>` 做场景回放与断言
  - `forge script` 做执行路径 dry-run（不广播）
  - fuzz / invariant 验证风控边界
- 覆盖首批场景：
  - Lido：`submit`、shares 与 stETH 换算
  - Aave：`supply/borrow/withdraw/repay` 组合
  - Uniswap：`quote + swap` 路由模拟
- 产出标准化模拟日志：请求、决策依据、候选路径、拒绝原因、PnL、风险指标。

## Phase 2：小额实盘执行（3-5 天）
- 增加执行网关：nonce 管理、重试策略、失败分类。
- 启用硬风控（链上执行前二次拦截）：
  - 协议与函数白名单
  - 单笔上限 / 日亏损上限
  - 最大滑点 / 最大 gas
- 上线策略：先“人工确认执行”，稳定后切“自动执行”。

## Phase 3：自进化机制（持续）
- 日志驱动改进：自动聚类失败（报价过期、滑点超限、路由失败、gas 异常）并生成修复任务。
- 知识库变更检测：对比 `registry/abi/docs` 更新，自动触发回归测试与能力扩展提示。
- 策略评估与调参：按协议/策略维度评估 alpha、风险暴露、稳定性。

## 建议落地结构
- 保留现有知识库：
  - `d:/ml/defi-kb/index/registry.yaml`
  - `d:/ml/defi-kb/taxonomy.md`
  - `d:/ml/defi-kb/.cursor/rules/defi-kb.mdc`
- 新增运行工程（Foundry）：
  - `d:/ml/zhuanzhuan/foundry.toml`
  - `d:/ml/zhuanzhuan/src/`（策略与风控合约/库）
  - `d:/ml/zhuanzhuan/script/`（模拟执行脚本）
  - `d:/ml/zhuanzhuan/test/`（fork 场景、fuzz、invariant）
  - `d:/ml/zhuanzhuan/runtime/`（日志与评估产物）
- 新增 Skill：
  - `d:/ml/.cursor/skills/zhuanzhuan/SKILL.md`
  - `d:/ml/.cursor/skills/zhuanzhuan/templates/`

## 验收标准（首期）
- 能把自然语言请求稳定转换为可执行 `TxPlan`。
- Forge fork 测试覆盖 Lido/Aave/Uniswap 核心路径，关键断言通过。
- 风控命中率 100%，超阈值交易零执行。
- 知识库更新后可自动识别变更并触发回归。
