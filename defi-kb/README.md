# DeFi 协议 ABI 知识库

面向 Cursor 的 DeFi 协议学习与 ABI 检索知识库。在 LLM 推理时，可自动引用协议 ABI，按能力分类生成可复制的 `cast`/ethers 调用模板（不连链、不发交易）。

## 目录结构

```
defi-kb/
  README.md           # 本文件
  taxonomy.md         # 分类定义与边界
  index/
    registry.yaml     # 协议→合约→函数→分类 总索引
  abis/
    <protocol>/
      <contract>.json # 标准 ABI
  docs/
    <protocol>/
      overview.md     # 协议学习笔记
```

## 使用方法

1. **人类查阅**：浏览 `docs/` 与 `taxonomy.md` 了解分类与协议。
2. **Cursor / Agent**：问题涉及具体协议时，模型会读取 `registry.yaml` 和 `abis/`，输出带占位符的 `cast` 模板。
3. **本地执行**：将模板中的占位符替换为真实参数后，用 `cast call` / `cast send` 或钱包执行。

## 如何贡献新协议

1. 在 `abis/<protocol>/` 下放入官方 ABI JSON 文件。
2. 在 `index/registry.yaml` 中新增条目：`protocol`、`abi_file`、`functions`（含 `name`、`categories`、`summary`）。
3. （可选）在 `docs/<protocol>/overview.md` 写学习笔记。
4. 运行 `python defi-kb/scripts/validate_registry.py`（或在 defi-kb 目录下运行 `python scripts/validate_registry.py`）校验索引与 ABI 一致性。

## 分类体系

见 [taxonomy.md](taxonomy.md)。

## Agent Skill

本项目引入了 **create-protocol-abi-kb** skill（位于 workspace 根目录的 `.cursor/skills/create-protocol-abi-kb/`）。当需要：

- 建立新的协议知识库
- 按 defi-kb 流程为 Lido、Compound 等协议建 ABI 索引
- 扩展 taxonomy、registry 或校验脚本

可在 Agent 聊天中输入 `/create-protocol-abi-kb` 或在描述需求时由 Agent 自动调用该 skill。

## 许可

ABI 来源于各协议官方仓库或 Etherscan，遵循原协议许可。
