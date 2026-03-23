---
name: create-protocol-abi-kb
description: >-
  Builds a structured protocol/contract ABI knowledge base for LLM retrieval, with taxonomy, registry, artifacts, docs, and Cursor rules. Use when the user asks to create a protocol knowledge base, DeFi ABI knowledge base, ABI index, registry taxonomy, or to replicate the defi-kb workflow for another protocol (e.g., Lido, Compound).
---

# Create Protocol ABI Knowledge Base

Guides the agent through building a domain-specific ABI knowledge base that LLMs can reliably query during inference. Outputs structured references and cast/ethers templates without chain connection.

## When to Use

- User says: "建立协议知识库", "创建 DeFi ABI 知识库", "按上次流程建一个 xxx 的 ABI 索引", "给 Lido/Compound 建知识库"
- User wants: taxonomy for ABIs, registry index, Cursor rules for retrieval, validation script

## Pre-Flight

Confirm with user (or infer from context):

1. **Root directory name**: e.g. `defi-kb`, `lido-kb`, `compound-kb`
2. **Taxonomy**: Reuse DeFi defaults (quote, swap, deposit, withdraw, borrow, rates, read_state) or custom categories
3. **Initial protocols**: Which protocols/contracts to add first (1–2 recommended)

## Step-by-Step Workflow

```
- [ ] Step 1: Scaffold directories
- [ ] Step 2: Define taxonomy
- [ ] Step 3: Create registry schema and first protocol entries
- [ ] Step 4: Add ABI files and docs
- [ ] Step 5: Write Cursor rules
- [ ] Step 6: Add validation script and run it
```

### Step 1: Scaffold Directories

Create under workspace root:

```
<kb-root>/
  README.md
  taxonomy.md
  index/
    registry.yaml
  abis/
    <protocol>/
  docs/
    <protocol>/
  .cursor/
    rules/
```

`README.md`: Brief intro, directory layout, how to contribute, link to taxonomy.

### Step 2: Define Taxonomy

Create `taxonomy.md` with classification table. Default DeFi schema (see references/reference.md):

| ID | Meaning | Example functions |
|----|---------|-------------------|
| quote | Price / path amounts | getAmountsOut, preview* |
| swap | Execute swap | swap*, exactInput* |
| deposit | Supply / add liquidity | deposit, mint, addLiquidity* |
| withdraw | Redeem / remove liquidity | withdraw, redeem, removeLiquidity* |
| borrow | Borrow | borrow, increaseDebt |
| rates | Interest / utilization | getReserveData, borrowRate |
| read_state | Other read-only | balanceOf, getPool, slot0 |

### Step 3: Registry Schema and First Entries

In `index/registry.yaml`:

```yaml
protocols:
  - protocol: <name>
    chain: ethereum
    contract_name: <Contract>
    address: "0x..."   # optional, docs only
    abi_file: abis/<protocol>/<contract>.json
    functions:
      - name: <fn>
        primary_category: quote|swap|deposit|withdraw|borrow|rates|read_state
        categories: [quote, read_state]
        summary: One-line Chinese description
        notes: Common pitfalls
```

See references/reference.md for full schema.

### Step 4: Add ABIs and Docs

- Put ABI JSON under `abis/<protocol>/<contract>.json` (from Etherscan or npm `@protocol/package`)
- Create `docs/<protocol>/overview.md` with protocol intro and category mapping

### Step 5: Cursor Rules

Create `.cursor/rules/<kb-name>.mdc` using templates/cursor-rule.mdc. Replace `<KB_ROOT>` and `<KB_NAME>` placeholders.

### Step 6: Validation Script

Run validation:

```bash
python scripts/validate_registry.py --root <kb-root>
```

Requires: `pip install pyyaml`

## Checklist Before Done

- [ ] `registry.yaml` lists all protocols and functions with categories
- [ ] Every `abi_file` exists and contains the listed function names
- [ ] Cursor rule glob matches the kb directory (e.g. `defi-kb/**`)
- [ ] Validation passes: `python scripts/validate_registry.py --root <kb-root>`

## Reference

Full registry schema, taxonomy template, and Cursor rule template: `references/reference.md`
