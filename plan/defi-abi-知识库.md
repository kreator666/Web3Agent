---
name: DeFi ABI 知识库
overview: 在仓库中建立面向 Cursor 的 DeFi 协议知识库：用结构化索引把 ABI 按「询价/交换/存钱/取钱/借钱/查利率」等能力分类，配套学习文档与 Cursor 规则，使大模型在回答时能检索到正确函数签名并生成可复制的调用模板（不连链、不发交易）。
todos:
  - id: scaffold-dirs
    content: 创建 defi-kb/ 目录：README、taxonomy.md、index/registry.yaml、abis/、docs/、.cursor/rules/defi-kb.mdc
    status: pending
  - id: define-registry-schema
    content: 在 registry.yaml 中定稿字段与 2～3 个示例协议（如 UniswapV2 + AaveV3 子集）
    status: pending
  - id: add-sample-abis
    content: 放入官方/公开的标准 ABI JSON，并与 registry 中函数列表一一对应
    status: pending
  - id: cursor-rules
    content: 编写 defi-kb.mdc：检索顺序、输出格式（分类→函数→参数→cast 模板）、禁止编造 ABI
    status: pending
  - id: optional-validator
    content: （可选）Python 脚本校验 registry 与 ABI 一致性
    status: pending
isProject: false
---

# DeFi 协议 ABI 知识库（Cursor 文档型）

## 目标与边界

- **目标**：学习 DeFi 协议 + 在推理时**可靠引用**标准 ABI（函数名、参数类型、返回值、典型用途）。
- **边界（你已选）**：不连链、不发交易；输出以**说明 + `cast`/ethers 风格模板**为主，由你在本地用 [Foundry `cast`](https://book.getfoundry.sh/reference/cast/) 或钱包自行执行。

## 推荐目录结构（在 `d:\ml` 下新建根目录，例如 `defi-kb/`）

```text
defi-kb/
  README.md                 # 人类说明：怎么用、如何贡献新协议
  taxonomy.md               # 分类定义与边界（避免「交换」和「询价」重叠）
  index/
    registry.yaml           # 机器可读总索引（协议→合约→函数→分类）
  abis/
    <protocol>/
      <contract>.json       # 完整标准 ABI（可从 Etherscan / 官方 repo 复制）
  docs/
    <protocol>/
      overview.md           # 协议级学习笔记（非链上执行说明）
      <capability>.md       # 按能力写的说明（可选，与分类对齐）
  .cursor/
    rules/
      defi-kb.mdc           # Cursor 规则：何时查 registry、如何输出模板
```

## 分类体系（初版）

在 [defi-kb/taxonomy.md](defi-kb/taxonomy.md) 中**写死**中英文与判定规则，例如：

| 分类 ID        | 含义                 | 典型函数形态（示例）                                      |
| ------------ | ------------------ | ----------------------------------------------- |
| `quote`      | 询价 / 报价 / 路径金额     | `quote*`, `getAmountsOut`, `preview*`           |
| `swap`       | 交换 / 路由执行          | `swap*`, `exactInput*`                          |
| `deposit`    | 存入 / 供应流动性 / stake | `deposit`, `mint`, `addLiquidity*`              |
| `withdraw`   | 取出 / 赎回 / unstake  | `withdraw`, `redeem`, `removeLiquidity*`        |
| `borrow`     | 借款 / 开仓（若适用）       | `borrow`, `increaseDebt`                        |
| `rates`      | 查利率 / 指数 / 利用率     | `getReserveData`, `borrowRate`, `liquidityRate` |
| `read_state` | 其它只读状态（兜底）         | `balanceOf`, `getPool`, `slot0`                 |

**原则**：同一函数可打多个 tag（如既是 `read_state` 又带 `rates`）；冲突时在 `registry.yaml` 里用 `primary_category` 指定主用途。

## 核心数据：`registry.yaml`  schema（建议）

用 YAML 便于人读、Git diff 友好。每条记录至少包含：

- `protocol`, `chain`（如 `ethereum`）, `contract_name`
- `address`（可选，仅作文档引用；**不用于自动链上调用**）
- `abi_file`：相对路径指向 [defi-kb/abis/](defi-kb/abis/)
- `functions`：列表，每项含：
  - `name`（必须与 ABI 中一致）
  - `categories`: `["swap"]` 等
  - `summary`：一两句中文，给模型当「工具说明」
  - `notes`：常见坑（reentrancy、deadline、slippage、ETH vs WETH）

后续若条目变多，可拆成 `index/protocols/aave_v3.yaml` 再由脚本合并；初版单文件即可。

## Cursor 侧：如何让模型「自动用到」知识库

在 [defi-kb/.cursor/rules/defi-kb.mdc](defi-kb/.cursor/rules/defi-kb.mdc) 中约定：

1. 用户问题涉及具体协议/合约时：**先读** `registry.yaml` 与对应 `abis/**/*.json`，**禁止臆造**函数名与参数顺序。
2. 回答结构：**分类 → 选中函数 → 参数含义 → 只读模板示例**（例如 `cast calldata` / `cast call` 占位符，不含真实 RPC 与私钥）。
3. 若 ABI 中不存在某函数：明确说「当前知识库未收录」，并建议从何处导入 ABI。

这样满足「推理时自动调用这些协议的 ABI」在**无链**场景下的含义：**检索 + 结构化引用 + 生成可执行模板**。

## 首批可收录示例（建议从只读/学习价值高开始）

- **Uniswap V2 Router / Factory / Pair**（经典 swap + 询价 `getAmountsOut`）
- **Aave V3 Pool / PoolDataProvider**（`rates`、`borrow`、`deposit`/`withdraw` 语义清晰）
- **Compound V3（若你关心借贷）**

每个协议：1 个 `overview.md` + 若干 ABI 文件 + `registry.yaml` 中对应 `functions` 条目。

## 可选的轻量校验（确认计划后再实现）

- 小脚本（Python）：读取 `registry.yaml`，校验 `abi_file` 存在且所列 `name` 均在 ABI 的 `function` 列表中；避免索引与 ABI 脱节。

## 数据流（概念）

```mermaid
flowchart LR
  UserQ[User_question]
  Rules[Cursor_rules]
  Reg[registry_yaml]
  Abi[abi_json]
  Out[Answer_with_templates]
  UserQ --> Rules
  Rules --> Reg
  Reg --> Abi
  Abi --> Out
```

## 验收标准

- 打开仓库后，在 Cursor 中问：「Uniswap V2 如何询价、如何 swap，对应哪些函数？」模型应引用 `registry.yaml` 与 ABI 中的真实名称，并给出带占位符的 `cast` 模板。
- 新增一个协议时：只加 ABI + 若干 `functions` 行 +（可选）`docs`，不改动规则文件。
