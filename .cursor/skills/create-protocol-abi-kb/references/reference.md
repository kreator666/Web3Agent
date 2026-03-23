# Reference: Registry Schema, Taxonomy, Cursor Rule

## Registry YAML Schema

Paths are relative to the knowledge base root.

| Field | Required | Description |
|-------|----------|-------------|
| `protocols` | yes | List of protocol entries |
| `protocol` | yes | Protocol identifier (e.g. uniswap_v2, aave_v3) |
| `chain` | yes | Chain (e.g. ethereum) |
| `contract_name` | yes | Contract name |
| `address` | no | Contract address, docs only, not for chain calls |
| `abi_file` | yes | Path like `abis/<protocol>/<contract>.json` |
| `functions` | yes | List of function entries |
| `functions[].name` | yes | Must match ABI exactly |
| `functions[].primary_category` | yes | Main category ID |
| `functions[].categories` | yes | List of category IDs |
| `functions[].summary` | yes | One-line Chinese description |
| `functions[].notes` | no | Common pitfalls (deadline, slippage, ETH vs WETH, etc.) |

Example:

```yaml
protocols:
  - protocol: uniswap_v2
    chain: ethereum
    contract_name: Router02
    address: "0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D"
    abi_file: abis/uniswap_v2/Router02.json
    functions:
      - name: getAmountsOut
        primary_category: quote
        categories: [quote, read_state]
        summary: 按给定 amountIn 和 path 计算路径上每跳的输出金额。
        notes: 只读 view。path 为 [tokenIn, tokenMid, ..., tokenOut]。
```

## Taxonomy Template (DeFi Default)

Copy and adapt. Same function can have multiple tags; use `primary_category` for conflicts.

| 分类 ID | 含义 | 典型函数形态 |
|---------|------|--------------|
| `quote` | 询价 / 报价 / 路径金额 | `getAmountsOut`, `getAmountsIn`, `preview*`, `quote*` |
| `swap` | 交换 / 路由执行 | `swap*`, `exactInput*`, `exactOutput*` |
| `deposit` | 存入 / 供应流动性 / stake | `deposit`, `mint`, `addLiquidity*`, `supply` |
| `withdraw` | 取出 / 赎回 / unstake | `withdraw`, `redeem`, `removeLiquidity*` |
| `borrow` | 借款 / 开仓 | `borrow`, `increaseDebt` |
| `rates` | 查利率 / 指数 / 利用率 | `getReserveData`, `borrowRate`, `liquidityRate` |
| `read_state` | 其它只读状态（兜底） | `balanceOf`, `getPool`, `slot0`, `totalSupply` |

Rules:

- quote vs swap: preview only → quote; execute tx → swap
- deposit vs withdraw: inflow → deposit; outflow → withdraw
- rates vs read_state: interest/utilization → rates; else → read_state

## Cursor Rule Template (.mdc)

Replace `<KB_ROOT>` with the actual kb directory (e.g. `defi-kb`).

```markdown
---
description: <KB_NAME> 协议 ABI 知识库 - 检索与输出规则。当用户问题涉及具体协议或合约时适用。
globs: ["<KB_ROOT>/**"]
---

# <KB_NAME> ABI 知识库规则

当用户问题涉及具体协议、合约、或「如何调用某函数」时，必须遵循本规则。

## 1. 检索顺序

1. **先读** `<KB_ROOT>/index/registry.yaml`，按 `protocol`、`contract_name`、`functions` 定位相关条目。
2. **再读** 对应 `<KB_ROOT>/abis/<protocol>/<contract>.json`，确认函数签名、参数类型与 ABI 中完全一致。
3. **可选** 查阅 `<KB_ROOT>/docs/<protocol>/overview.md` 与 `<KB_ROOT>/taxonomy.md` 获取背景说明。
4. **禁止臆造** 函数名、参数顺序、类型。仅引用 registry 与 ABI 中实际存在的内容。

## 2. 输出格式

1. **分类**：标明所选函数属于 taxonomy 中的哪一类。
2. **选中函数**：完整函数名、参数列表，引用 `registry.yaml` 的 `summary`、`notes`。
3. **参数含义**：逐参解释用途与典型取值。
4. **只读模板示例**：给出占位符模板，不含真实 RPC、私钥：

\`\`\`bash
cast call <CONTRACT_ADDRESS> "<function>(type1,type2,...)" <arg1> <arg2> --rpc-url <RPC_URL>
cast calldata "<function>(type1,type2,...)" <arg1> <arg2>
\`\`\`

## 3. 禁止编造 ABI

- 若函数在 registry 与 ABI 中不存在，明确回复：「当前知识库未收录该函数。」
- 可建议从 Etherscan 或官方仓库获取 ABI，并按 README 贡献。
- 不得推测函数签名或参数。

## 4. 多协议/多函数场景

- 多协议时分别引用各协议条目与 ABI，说明调用顺序。
- 同能力多函数时按 `summary` 区分场景，分别给出模板。
```
