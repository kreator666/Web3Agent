# Aave V3 协议概览

## 简介

Aave V3 是借贷与流动性协议。用户可：

- **Supply**：存入资产获得 aToken（生息代币）
- **Borrow**：以抵押品借入其他资产
- **Withdraw**：取回供应资产
- **Repay**：偿还借款
- **Flash Loan**：在同一交易内借还的闪电贷

## 与本知识库分类的对应

| 分类 | 典型函数 |
|------|----------|
| 存钱 deposit | `supply`, `deposit` |
| 取钱 withdraw | `withdraw`, `repay` |
| 借钱 borrow | `borrow`, `flashLoan` |
| 查利率 rates | `getReserveData` |
| 只读 read_state | `getUserAccountData`, `getReservesList` |

## 常见注意点

- **interestRateMode**：1 = 稳定利率，2 = 浮动利率
- **referralCode**：推荐码，通常传 0
- **onBehalfOf**：aToken 记在谁名下，通常传自己
- **amount -1 / type(uint256).max**：在 withdraw、repay 中表示「全部」
- **健康因子**：通过 `getUserAccountData` 获取，<1 可被清算

## 参考

- [Aave V3 文档](https://docs.aave.com/developers/getting-started/readme)
- Pool (Ethereum mainnet): `0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2`
