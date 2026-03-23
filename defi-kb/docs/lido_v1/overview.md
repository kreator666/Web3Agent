# Lido 协议概览

## 简介

Lido 是以太坊流动性质押协议。用户可：

- **Submit**：存入 ETH 获得 stETH（生息代币，自动 rebase）
- **Quote**：通过 shares ↔ stETH 换算预览金额
- **Query**：查询余额、总供应量、费率、缓冲池等

## 与本知识库分类的对应

| 分类 | 典型函数 |
|------|----------|
| 存入 deposit | `submit` |
| 询价 quote | `getPooledEthByShares`, `getSharesByPooledEth` |
| 查费率 rates | `getFee`, `getFeeDistribution` |
| 只读 read_state | `balanceOf`, `totalSupply`, `getTotalPooledEther`, `getTotalShares`, `sharesOf`, `getBufferedEther`, `permit` |

## 常见注意点

- **stETH 与 shares**：stETH 余额 = shares × totalPooledEther / totalShares，rebase 时 shares 不变、余额自动增长
- **submit**：payable，referral 可传 `address(0)`
- **取回 ETH**：需通过 Withdrawal Queue 请求赎回，本合约为 stETH 代币本身
- **wstETH**：包装版 stETH，无 rebase，常用于 DeFi 集成

## 参考

- [Lido 文档](https://docs.lido.fi/)
- [Lido 合约列表](https://docs.lido.fi/deployed-contracts/)
- StETH (Ethereum mainnet): `0xae7ab96520DE3A18E5e111B5EaAb095312D7fE84`
