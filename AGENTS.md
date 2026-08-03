# AGENTS.md

## Project

NDF (Normative Description Format) — a Python CLI tool + opencode agent skill for spec-first engineering. The spec tree IS the product definition; there is no application code yet.

## Language

- Spec files are written in **Chinese** (RST). Comments, commit messages, and agent output should use Chinese unless the user switches.
- Code (when implemented) will be Python 3.10+.

## Spec tree structure

```
spec/
  ndf.yaml              # manifest: project, format, id-prefixes, layers
  00-charter/           # scope, goals, glossary
  10-architecture/      # format architecture, data model, element definitions
  20-behavior/          # parsing, checking, tracing, coverage, export
  30-interfaces/        # CLI commands
  40-constraints/       # compatibility, dependencies
  50-verification/      # acceptance criteria
  decisions/            # ADR-style decision records (D-XXXX)
  open/                 # open questions (Q-XXXX)
  refs/                 # reference material & decision-support research (REF-XXXX)
```

## Key conventions

- **Every clause has an ID** with a prefix from `ndf.yaml`. Use `ndf new-id PREFIX` — never invent IDs manually.
- **Every clause has `.. ndf-meta::`** with required fields: `kind`, `level`, `layer`, `status`, `since`.
- **Cross-references use `:ndf-ref:`or`:ref:`** role — never plain text references.
- **RST is the current format**, but the CLI abstracts it (D-0001). Spec files at L1 are format-independent; RST specifics live at L2 (ARC-FMT-040+).

## Dependencies (planned)

```
docutils >= 0.21
pyyaml >= 6.0
typer >= 0.12
rich >= 13.0
```

## Workflow

1. Design changes MUST produce a clause edit or decision record (`D-XXXX`), not just chat output.
2. Open questions go in `spec/open/Q-XXXX.rst`.
3. Run `ndf check` after spec edits (not yet implemented).
4. Refinement layers: L0 (intent) → L1 (contract) → L2 (mechanism) → L3 (executable). L0 is never deleted when L2 exists. 避免过深入，当L0的状态不是stable时，不应该过度精化到L1，以此类推，除非为了探索设计选型进行深度探索。
5. **人审门（human review gate）**：Agent 完成修改后，MUST 执行以下步骤，MUST NOT 直接 `git commit`：
   - `git add` 暂存变更。
   - 按社区开发者向github社区提交PR的风格，说明动机，修改，检视说明等，创建一个.change.rst用于检视。
   - 将建议的 commit message 写入 `.git/COMMIT_EDITMSG`。
   - 等待用户确认后，由用户自行 commit。
   - 项目配置了 `.githooks/pre-commit`，pre-commit hook 会阻断非交互式终端的 commit（即 agent 无法绕过此规则）。

## Others

1. git信息格式，按github默认格式用`前缀：修改总结`作为首行，不体现版本号，版本号通过单独的commit消息主动添加。
