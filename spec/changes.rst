.. _CHANGE-v0.3:

v0.2 → v0.3 变更说明
=====================

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3

本文档记录 v0.2 到 v0.3 的全部变更，供审阅确认。

核心变更
--------

1. **DEF-ELEM-001~007：7 个 NDF 元素的格式无关语义定义**（``ndf-elements.rst``）
   - 条目身份、条目元数据、交叉引用、规范性代码、追踪标记、设计依据、设计选项
   - 每个元素定义"语义""结构角色""必须携带的信息""不涉及"，不绑定任何格式

2. **ARC-FMT-001~060：格式无关架构**（``arc-format.rst``，替代已删除的 ``rst-mapping.rst``）
   - ARC-FMT-010：格式无关契约（CLI/Skill 不依赖格式细节）
   - ARC-FMT-020：当前首选格式（RST，可替换）
   - ARC-FMT-030：FormatAdapter 接口（Protocol）
   - ARC-FMT-040：RST 适配器映射表
   - ARC-FMT-050/060：RST 元数据字段定义 + 条目解剖

3. **REF-FE-001~050：格式选型评估报告**（``refs/format-eval.rst``）
   - 元素对照表、使用负担对比、实现难度对比、最小片段对比、综合评分
   - RST 4.7/5 vs MD 2.6/5，结论见 :ndf-ref:`D-0001`

4. **D-0001 更新**："RST 作为格式基底" → "RST 为当前首选格式基底"
   - 背景从"Markdown hack" → "CLI 抽象层屏蔽格式选型"
   - 新增"与 charter 对齐"段落
   - 引用格式评估报告 :ndf-ref:`REF-FE-050`

5. **数据模型降级**（``data-model.rst``）
   - 层级 L1 → L2，refines 增加 ARC-FMT-001
   - ``NdfConfig`` 移除 ``RstConfig`` 字段（由适配器内部管理）
   - ``ClauseMeta`` 来源从"ndf-meta 指令选项" → "条目元数据(DEF-ELEM-002)"

6. **解析行为格式无关化**（``parsing.rst``）
   - 标题"RST 解析意图" → "规范树解析意图"
   - "解析器" → "RST 适配器"
   - "所有 .rst 文件" → "格式适配器支持的文件"

7. **CLI-007：ndf init**（``cli.rst``）
   - 初始化规范树骨架：``ndf.yaml`` + 目录结构 + ``.gitkeep``

8. **Q-001 已解决**：编程式注册 3 directive + 3 role

9. **Q-002~Q-007：新增开放问题**
   - Q-002：E5 追踪标记使用负担
   - Q-003：Markdown 适配器时机
   - Q-004：ndf.yaml 格式特定配置归属
   - Q-005：FormatAdapter 与 ndf init 交互
   - Q-006：CHK-005 悬空引用 ARC-RST-021（应改为 ARC-FMT-050）
   - Q-007：最小可用 CLI 的实现范围

文件变更清单
------------

=== ============ ========================================== ===========
编号 文件         变更                                       操作
=== ============ ========================================== ===========
1   ndf-elements.rst   DEF-ELEM-001~007                  新增
2   arc-format.rst     ARC-FMT-001~060                   新增
3   refs/format-eval.rst REF-FE-001~050                  新增
4   rst-mapping.rst    ARC-RST-0xx 系列，由 arc-format 替代  删除
5   glossary.rst       术语改为格式无关，引用 DEF-ELEM     修改
6   D-0001.rst         RST 为当前首选格式基底              修改
7   data-model.rst     降级为 L2，移除 RstConfig          修改
8   parsing.rst        格式无关解析行为                    修改
9   cli.rst            新增 CLI-007 ndf init              修改
10  ndf.yaml           移除 rst 配置节，新增 REF 前缀     修改
11  Q-001.rst          标记为 resolved                    修改
12  Q-002~Q-007.rst    新增开放问题                       新增
13  charter.rst        CHR-003 工作流第5步：调研归属       修改
=== ============ ========================================== ===========

ID 重映射
--------

v0.3 重构中以下 ID 发生变更：

=== ========== ========== ===========
编号 旧 ID      新 ID      说明
=== ========== ========== ===========
1    ARC-FE-001 REF-FE-001 格式评估报告 → 参考材料
2    ARC-FE-010 REF-FE-010 元素对照表
3    ARC-FE-020 REF-FE-020 使用负担对比
4    ARC-FE-030 REF-FE-030 实现难度对比
5    ARC-FE-040 REF-FE-040 最小片段对比
6    ARC-FE-050 REF-FE-050 综合评分
7    ARC-RST-0xx —          已删除，由 ARC-FMT-0xx 替代
=== ========== ========== ===========

人审门机制
---------

本版本新增人审门（human review gate），防止 agent 未经用户确认直接提交：

- **``.githooks/pre-commit``**：检测非交互式终端，阻断 agent commit
- **``git config core.hooksPath .githooks``**：hook 文件纳入版本控制
- **AGENTS.md Workflow 第5条**：人审门规则——暂存→展示→用户 commit
- **SKILL.md Workflow 第9条**：同步人审门规则

调研归属规则
---------

本版本新增规则，明确调研材料在规范树中的位置：

- **CHR-003 工作流第5步**：选型评估、技术调研等决策支撑材料 MUST 放在 ``refs/`` 下，标记为 ``kind: info``，决策结论 MUST 记录在 ``decisions/`` 中
- **SKILL.md Workflow 第10条**：调研归属 refs/，编号目录仅含规范性内容
- **``refs/`` 目录描述更新**：从"ingested external reference material" → "reference material & decision-support research"

遗留问题
--------

- CHK-005 仍引用已删除的 ``ARC-RST-021``，应为 ``ARC-FMT-050``（Q-006 已记录但未修复）

v0.3 补充变更
------------

1. **ARC-FMT-040~047：RST 元素定义细化**（``arc-format.rst``）
   - ARC-FMT-040：扩展映射总览表，新增构造类型、NDF 自定义/标准、
     docutils 节点类型三列，明确元素 ↔ RST 构造对应关系
   - ARC-FMT-041：RST 条目身份语法（E1 → ``.. _ID:`` + 标题）
   - ARC-FMT-042：RST 条目元数据语法（E2 → ``.. ndf-meta::``）
   - ARC-FMT-043：RST 交叉引用语法（E3 → ``:ref:``，应用 D-0002）
   - ARC-FMT-044：RST 规范性代码语法（E4 → ``.. code-block::`` + ``:class: ndf-normative``）
   - ARC-FMT-045：RST 追踪标记语法（E5 → ``:tbd:`` / ``:dse:``）
   - ARC-FMT-046：RST 设计依据语法（E6 → ``.. rationale::``）
   - ARC-FMT-047：RST 设计选项语法（E7 → ``.. ndf-option::``）

2. **D-0002 部分应用**：交叉引用角色从 ``:ndf-ref:`` 改为 ``:ref:``
   - ARC-FMT-040/043/060：RST 元素定义和条目解剖更新
   - PARS-010/030：解析器注册清单和交叉引用提取逻辑更新
   - Q-001：注册清单更新
   - 注：规范树其余文件的 ``:ndf-ref:`` 引用待统一迁移
