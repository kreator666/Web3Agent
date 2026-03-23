# Uniswap V2 协议概览

## 简介

Uniswap V2 是基于恒定乘积 (x*y=k) 的 AMM DEX。核心概念：

- **Pair**：每个交易对一个 Pair 合约，持有两种代币的流动性
- **Router**：用户入口，封装 swap/addLiquidity/removeLiquidity 等操作
- **Factory**：创建 Pair 的工厂合约

## 与本知识库分类的对应

| 分类 | 典型函数 |
|------|----------|
| 询价 quote | `getAmountsOut`, `getAmountsIn`, `quote`, `getAmountOut`, `getAmountIn` |
| 交换 swap | `swapExactTokensForTokens`, `swapExactETHForTokens`, `swapExactTokensForETH` 等 |
| 存钱 deposit | `addLiquidity`, `addLiquidityETH` |
| 取钱 withdraw | `removeLiquidity`, `removeLiquidityETH` |
| 只读 read_state | `factory`, `WETH` |

## 常见注意点

- **path**：多跳路由时 path=[tokenIn, tokenMid, ..., tokenOut]，如 [USDC, WETH, DAI]
- **deadline**：Unix 时间戳，建议 `block.timestamp + 300` 以上
- **amountOutMin / amountAMin**：滑点保护，可根据 `getAmountsOut` 结果乘 (1 - slippageBps/10000)
- **ETH vs WETH**：Router 接收的是 WETH，用 ETH 的 swap 会先 wrap 再路由

## 参考

- [Uniswap V2 文档](https://docs.uniswap.org/contracts/v2/overview)
- Router02: `0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D` (Ethereum mainnet)
