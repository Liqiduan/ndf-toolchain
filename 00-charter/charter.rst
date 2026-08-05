.. _chr-000:

NDF 工具链意图
==============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1

本项目的目标是**将 NDF 方法论产品化**——把
:ref:`normative_language` 中提出的规范性描述方法，变成用户和
agent 可以直接使用的工具链和 skill。

原始 NDF 文档阐述了动机、思考历程和提议方案（见
:ref:`normative_language`）。本项目不是重述理论，而是将其转化为
可执行的工具和引导流程，使 NDF 从"一篇提案"变为"一套可操作的工作
方式"。

.. _chr-007:

工作基础场景
------------

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.3
   :refines: chr-000
   :derived-from: q-017

用 ``NDF工作空间`` 作为NDF的方法的载体，承载设计规范、
models等NDF方法论的内容，例如是一个git管理的repo.

实现项目引用 ``NDF工作空间`` 实现满足其定义规范的产品、软件等交付件，
例如基于其定义创建若干交付件的 git repo，通过git submodule来引用。

人和 AI 通过各自的方式操作 ``NDF 工作空间`` 来协同完成设计：

**人** -> IDE / CLI / Doc / AI 交互 -> ``NDF 工作空间``
**AI Agent** -> Skill / Harness -> ``NDF 工作空间``
**NDF 工作空间** -> 配置库引用 -> 各实现项目仓库 

其中：

- **Document**：供人了解 NDF 工作方式和工具链能力
- **IDE**：供人浏览、编辑条目，与 AI 交互
- **CLI**：供人执行检查、发放 ID 等确定性操作
- **Skill**：引导 AI 按 NDF 方法论进行工作
- **Harness**：AI 的运行环境，如 git hook 实现人审查门、
  修改条目后自动提示影响范围等

.. _chr-008:

功能意图
--------

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: draft
   :since: 0.3
   :refines: chr-000

通过这个产品，需要得到什么，从:doc:`ref/normative_language.md`中出发，
分析各个章节识别功能意图，用 ``§`` 引用章节：

MUST 级别——NDF中没有工具就很难做或做不了的事（§1.2–1.3）：

- **项目初始化与定制**——NDF 的配置格式、ID 签发、层级定义等
  手工配置繁琐易错，工具 MUST 提供初始化和校验支持（§4.2）
- **关系检查**——跨层精化冲突、反向依赖、悬空引用、ID 冲突等
  手工逐一查找不现实，工具 MUST 提供自动化检查（§4.2、§4.6、§5.3）
- **完整性可见**——TBD、开放问题、覆盖率缺口等跨整个规范树的
  统计，不完美必须被显式管理，工具 MUST 使其可计数、可追踪（§2.4、§4.7）
- **AI协作环境**——skill 引导 AI 遵循 NDF 方法论，harness 提供人审查门、
  修改提示等自动化支持，否则人–AI 协作中规范描述散落、不可回溯（§1.3、§7）
- **文档**——用户不了解 NDF 就无法使用，工具 MUST 提供最简明的文档
  指导用户使用

SHOULD 级别——有了工具更好，但靠现有生态也能勉强做到：

- **条目浏览与导航**——现有编辑器可浏览文件，但 NDF 特有的
  跳转引用、查看精化树等导航能力 SHOULD 由工具提供（§4.3）
- **演进追踪**——git 提供基础历史，但 NDF 感知的条目级追踪
  SHOULD 由工具提供（§5.1）
- **规范发布**——将规范树渲染为人可读的文档（§7）
- **外部参考引入**——将人类文档转换为 NDF 条目（§6）

MAY 级别——锦上添花，不是 MVP 所必需：

- **语义差异**——跨基线的变更日志（§5.1）
- **设计空间探索**——参数化选项的追踪和耦合分析（§4.8）

.. _chr-001:

产品定位
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.2
   :refines: chr-000

本产品由两个互补部分组成：

**CLI 工具（``ndf``）**——将确定性工作脚本化。所有格式解析、ID 发放、
规范检查、覆盖率统计、追踪树生成等操作，都由 CLI 命令完成。CLI 屏蔽
底层实现选型（RST 还是 Markdown、用哪个 AST 库、内部数据结构如何
表示），用户和 agent 只需调用 CLI 命令，即可获得一致的、结构化的
结果。

**Agent Skill（``ndf`` skill）**——将方法论引导技能化。Skill 不重复
NDF 的理论背景，而是聚焦于"做什么"和"怎么做"：引导 agent 按照规范
优先的工作流进行操作——创建条目、编写元数据、维护交叉引用、编译反馈
为规范提交。Skill 调用 CLI 完成确定性工作，自身只负责方法论层面的
判断和引导。

.. _chr-002:

Skill 的职责边界
----------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.2
   :refines: chr-000

Skill 负责**方法论引导**，不负责**确定性操作**。具体边界：

Skill 做的：

- 引导 agent 按规范优先的工作流工作（先写规范，再实现）。
- 引导用户搭建适合自己项目的规范树结构和工作流。
- 在 agent 需要创建条目时，告知正确的格式和元数据要求。
- 在 agent 发现设计变更时，引导其编译为规范提交或决策记录。
- 判断何时需要调用 CLI 命令完成确定性工作。

Skill 不做的（由 CLI 完成）：

- 解析 RST/Markdown 文件、提取条目。
- 检测重复 ID、悬空引用。
- 生成追踪树、覆盖率报告。
- 发放新 ID。
- 序列化规范树。

这样 Skill 保持精简，不随工具实现细节膨胀；CLI 保持稳定，不随
方法论讨论变化。

.. _chr-003:

工作流引导
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.2
   :refines: chr-000

原始 NDF 提案围绕一个具体例子（以太网交换机）展开。但实际应用中，
不同项目的架构层级、工作流节奏、团队规模各不相同。本产品 MUST
引导用户完成以下工作流搭建：

1. **初始化**——交互式生成 ``ndf.yaml`` 和规范树骨架，用户定义自己
   的 ID 前缀、层级名称、目录结构。
2. **编写规范**——Skill 引导 agent 按条目格式编写规范，CLI 工具
   发放 ID、验证格式。
3. **设计迭代**——人–AI 协作循环中，Skill 引导将设计输出和反馈
   编译为规范提交，而非散落在聊天记录中。
4. **演进追踪**——CLI 工具让规范的精化关系和完整性前沿可见，
   支持跨周期的演进。
5. **调研与决策**——选型评估、技术调研等决策支撑材料 MUST 放在
   ``refs/`` 目录下，标记为 ``kind: info``（非规范性），决策结论
   MUST 记录在 ``decisions/`` 中。规范树编号目录（00-50）MUST 仅
   包含规范性内容。

不同项目可以有不同的精化层级（如 L0–L3 或 L0–L5）、不同的条目
分类（如增加 ``safety``、``security`` 类型）、不同的目录结构。CLI
和 Skill MUST 适配这些定制，而非硬编码。

.. _chr-004:

实现选型的抽象
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.2
   :refines: chr-000

本项目的实现过程中会进行选型和优化——RST 还是 Markdown、用哪个 AST
库、内部数据结构如何表示。这些选型 MUST 通过 CLI 抽象层屏蔽：

- 用户和 agent 通过 ``ndf`` 命令操作规范树，不直接接触底层格式。
- ``ndf trace``、``ndf coverage`` 等命令的输出结构是稳定的，不随
  底层格式变化。无论底层是 RST 还是 Markdown，追踪树和覆盖率报告
  的结构相同。
- ``ndf export`` 输出的 JSON 结构是稳定的，不随内部数据模型变化。
- Skill 只依赖 CLI 命令的输入输出契约，不依赖底层实现细节。

这使得底层格式可以替换（如未来支持 Markdown 作为替代基底），而
CLI 接口和 Skill 行为保持不变。

.. _chr-005:

目标
----

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: chr-000

- 提供 ``ndf`` CLI 工具，将规范解析、检查、追踪、覆盖率统计等
  确定性工作脚本化。
- 提供 ``ndf`` agent skill，将 NDF 方法论引导技能化，聚焦"做什么"
  和"怎么做"，不重复理论背景。
- 支持用户自定义工作流——``ndf init`` 引导搭建规范树骨架，
  CLI 和 Skill 适配不同项目的定制（:ref:`chr-003`）。
- 通过 CLI 抽象层屏蔽实现选型，使用户和 agent 的操作界面稳定
  （:ref:`chr-004`）。
- 使不完整性前沿可见——CLI 工具让规范的精化关系和覆盖情况
  一目了然。
- 使规范树在编辑器中可导航——从交叉引用跳转到定义、从定义查找
  引用者，支持主流编辑器。

.. _chr-006:

非目标
------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: chr-000

- 对规范一致性进行完全形式化验证（中道路线，参见
  :ref:`normative_language` §2.1）。
- 基于 Web 的编辑器或数据库后端——纯文件 + git 足矣。
- 在 Skill 中重复 NDF 的理论背景——Skill 聚焦方法论引导，
  理论参见 :ref:`normative_language`。
- 限定唯一的架构层级或目录结构——不同项目有不同的定制。
- 将底层格式选择暴露给用户——CLI 屏蔽 RST/Markdown 等选型
  （:ref:`chr-004`）。
