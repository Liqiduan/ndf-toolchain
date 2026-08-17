# AGENTS.md

## Project

NDF (Normative Description Format) — a Python CLI tool + opencode agent skill for spec-first engineering. The spec tree IS the product definition; there is no application code yet.

## Language

- Spec files are written in **Chinese** (RST). Comments, commit messages, and agent output should use Chinese unless the user switches.
- Code (when implemented) will be Python 3.10+.

## Spec tree structure

项目根即 NDF 工作空间：

```
ndf.yaml                # manifest: project, format, id-prefixes, layers
00-charter/             # scope, goals, glossary
10-architecture/        # format architecture, data model, element definitions
20-specification/       # requirements
  usecases/             #   functional requirements + acceptance
  interfaces/           #   external contracts (CLI, IDE config)
  nfr/                  #   non-functional requirements
30-implementation/      # implementation design (HOW)
decisions/              # ADR-style decision records (D-XXXX)
open/                   # open questions (Q-XXXX)
rfc/                    # change proposals (RFC-XXXX)
refs/                   # reference material & decision-support research (REF-XXXX)
models/                 # executable prototypes
```

## Key conventions

- **Every clause has an ID** with a prefix from `ndf.yaml`. Use `ndf new-id PREFIX` — never invent IDs manually.
- **Every clause has `.. ndf-meta::`** with required fields: `kind`, `level`, `layer`, `status`, `since`.
- **Cross-references use `:ref:`** role — never plain text references.
- **RST is the current format**, but the CLI abstracts it (D-0001). Spec files at L1 are format-independent; RST specifics live at L2 (ARC-FMT-040+).
- **单向依赖**：ndf条目之间是单向依赖关系，沿着spec层次和Level进化方向单一稳定无环的依赖

## Dependencies (planned)

```
docutils >= 0.21
pyyaml >= 6.0
typer >= 0.12
rich >= 13.0
```

## Workflow

1. Design changes MUST produce a clause edit or decision record (`D-XXXX`), not just chat output.
2. Open questions go in `open/Q-XXXX.rst`.
3. Change proposals go in `rfc/RFC-XXXX.rst`. Flow: open → rfc → spec (optional; simple changes may skip rfc).
4. Run `ndf check` after spec edits (not yet implemented).
5. Refinement layers: L0 (intent) → L1 (contract) → L2 (mechanism) → L3 (executable). L0 is never deleted when L2 exists. 避免过深入，当L0的状态不是stable时，不应该过度精化到L1，以此类推，除非为了探索设计选型进行深度探索。
6. **人审门（human review gate）**：Agent 完成修改后，MUST 执行以下步骤，MUST NOT 直接 `git commit`：
   - `git add` 暂存变更。
   - 按社区开发者向github社区提交PR的风格，说明动机，修改，检视说明等，创建一个.change.rst用于检视。
   - 将建议的 commit message 写入 `.git/COMMIT_EDITMSG`。
   - 等待用户确认后，由用户自行 commit。
   - 项目配置了 `.githooks/pre-commit`，pre-commit hook 会阻断非交互式终端的 commit（即 agent 无法绕过此规则）。

## 开发经验

### 依赖与边界

1. **稳定方向依赖**——依赖方向从稳定到不稳定，同级可互引，不反向依赖不稳定的下层。定义层不引用行为层，用"不定义 X"声明边界。
2. **最小依赖**——不轻易引入新概念。一个设计空间只管自己的事，不越界定义其他空间的职责。
3. **设计聚集**——相关设计聚集在同一空间，不相关的不混入。混合关注点时拆分文件，各自聚焦。一个文件一个关注点，ID 前缀/区域与关注点对应。
4. **第一性原理**——从元素本身出发描述，不引入实现库/框架名称等外部概念。只说"是什么"和"怎么写"，不说"用什么库解析"。引用上游架构定义而非硬编码值。
5. **不重复**——上游已定义的语义，下游只引用不重复。字段用行内列表，规则在各自条目维护，不在汇总条目重述。

### NDF 用法规则

6. **stable/solved 条目不可修改**——新增条目通过 refines/depends-on 单向关联，不反向修改。稳定条目只做生命周期变更，不改内容。
7. **kind/layer 准确反映条目性质**——架构设计不是 L0 intent，应标 L1 + kind: arch；接口定义用 kind: interface，需先在 ndf.yaml 声明。
8. **前缀命名体现层级-子域关系**——如 INTF-CFG（接口层-配置子域），而非单层 CFG。
9. **各层定义各层的事**——接口层定义格式契约，不定义工具链行为（行为归 20-behavior），不重复上游约束（约束归上游条目）。
10. **superseded-by 处理**——删除条目用 `superseded-by=NEW-ID`，移除正文和不用 meta，保留 kind/level/layer/status/since。不直接删除 ID。

### 人审门流程

11. **`.change.rst` 即 commit 消息源**——结构为动机→修改内容→检视说明。评审通过后，前两部分直接作为 commit message（首行 `前缀：修改总结`），检视说明为检视者提供边界和后续处理项。
12. **动机写"为什么"**——解决什么问题，不是"做了什么"。
13. **检视说明写"没做什么"**——划定变更边界，列出后续处理项，防止检视者误判范围。

### 项目约定

14. **接口层条目粒度**——意图 + 定义 + 示例，单个字段不独立成条目。
15. **YAML 映射格式优先**——`KEY: 描述` 优于 `[{kind: x, description: y}]`。
16. **字段定义格式**——一行简要说明 + 规范性代码块，避免冗长表格。
