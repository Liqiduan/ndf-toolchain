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

- **Every clause has an ID** with a prefix from `ndf.yaml` (CHR, DEF, ARC, PARS, CHK, IDM, TRC, COV, EXP, CLI, API, CON, VER, REF, D, Q). Use `ndf new-id PREFIX` — never invent IDs manually.
- **Every clause has `.. ndf-meta::`** with required fields: `kind`, `level`, `layer`, `status`, `since`.
- **Cross-references use `:ndf-ref:`** role — never plain text references.
- **RST is the current format**, but the CLI abstracts it (D-0001). Spec files at L1 are format-independent; RST specifics live at L2 (ARC-FMT-040+).
- **No Sphinx dependency** — docutils only (CON-001).

## Known issues

- `checking.rst` CHK-005 references deleted `ARC-RST-021`; should be `ARC-FMT-050` (Q-006).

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
4. Refinement layers: L0 (intent) → L1 (contract) → L2 (mechanism) → L3 (executable). L0 is never deleted when L2 exists.
5. **人审门（human review gate）**：Agent 完成修改后，MUST 执行以下步骤，MUST NOT 直接 `git commit`：
   - `git add` 暂存变更。
   - 将建议的 commit message 写入 `.git/COMMIT_EDITMSG`（用户在 VSCode Git 面板中可见预填的提交信息）。
   - 向用户展示变更清单：涉及文件、条目 ID、决策摘要。
   - 等待用户确认后，由用户自行 commit。
   - 项目配置了 `.githooks/pre-commit`，pre-commit hook 会阻断非交互式终端的 commit（即 agent 无法绕过此规则）。

## OpenCode config

- `opencode.json` points `instructions` at `spec/` and defines a reference to the spec tree.
- `.opencode/skills/ndf/SKILL.md` defines the NDF skill — it guides methodology, delegates deterministic work to CLI.
