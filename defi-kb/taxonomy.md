# DeFi ABI 分类体系 (Taxonomy)

本文件定义 ABI 函数的能力分类。同一函数可打多个 tag；冲突时以 `primary_category` 为准。

## 分类 ID 与含义

| 分类 ID     | 中文含义                    | 典型函数形态（示例）                          | 说明 |
| ----------- | --------------------------- | --------------------------------------------- | ---- |
| `quote`     | 询价 / 报价 / 路径金额      | `getAmountsOut`, `getAmountsIn`, `preview*`, `quote*` | 只读，计算兑换或存取预览 |
| `swap`      | 交换 / 路由执行             | `swap*`, `exactInput*`, `exactOutput*`        | 写入，执行代币兑换 |
| `deposit`   | 存入 / 供应流动性 / stake   | `deposit`, `mint`, `addLiquidity*`, `supply`  | 写入，存入资产或添加流动性 |
| `withdraw`  | 取出 / 赎回 / unstake       | `withdraw`, `redeem`, `removeLiquidity*`      | 写入，取出资产或移除流动性 |
| `borrow`    | 借款 / 开仓                 | `borrow`, `increaseDebt`                      | 写入，借入资产 |
| `rates`     | 查利率 / 指数 / 利用率      | `getReserveData`, `borrowRate`, `liquidityRate`, `getReserves` | 只读，查询利率或储备数据 |
| `read_state`| 其它只读状态（兜底）        | `balanceOf`, `getPool`, `slot0`, `totalSupply` | 只读，通用状态查询 |

## 判定原则

- **quote vs swap**：只算金额/预览 → `quote`；实际执行交易 → `swap`。
- **deposit vs withdraw**：资金流入协议 → `deposit`；流出 → `withdraw`。
- **rates vs read_state**：与利率、利用率、储备指数相关 → `rates`；其它只读 → `read_state`。
- 同一函数可同时属于 `quote` + `read_state` 等；主用途用 `primary_category` 标注。

## 示例

- `getAmountsOut`：`quote`（主）, `read_state`
- `swapExactTokensForTokens`：`swap`
- `addLiquidity`：`deposit`
- `withdraw`：`withdraw`
- `borrow`：`borrow`
- `getReserveData`：`rates`（主）, `read_state`
