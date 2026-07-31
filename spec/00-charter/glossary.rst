.. _DEF-001:

术语定义
========

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3

条目（clause）
   原子级规范单元：规范文件中由节标题分隔的块，携带稳定的全局唯一
   ID、元数据和正文。条目的具体格式由 CLI 抽象屏蔽，用户和 agent
   通过 ``ndf`` 命令操作条目，不直接接触底层格式。

规范树（spec tree）
   以 ``spec/`` 为根的目录层级，包含所有 NDF 条目、模型、决策记录
   和待决问题。不同项目可定制目录结构和层级名称（:ndf-ref:`CHR-003`）。

方法论引导（methodology guidance）
   Skill 的核心职责：引导 agent 按照规范优先的工作流操作——创建条目、
   维护交叉引用、编译反馈为规范提交。与确定性操作（由 CLI 完成）互补
   （:ndf-ref:`CHR-002`）。

CLI 抽象层（CLI abstraction）
   ``ndf`` 命令行工具提供的稳定操作界面，屏蔽底层格式选型和内部数据
   结构。``ndf trace``、``ndf coverage`` 等命令的输出结构不随底层
   格式变化（:ndf-ref:`CHR-004`）。

条目身份（clause identity）
   条目的全局唯一标识和边界标记。详见 :ndf-ref:`DEF-ELEM-001`。

条目元数据（clause metadata）
   条目的机器可读分类和关系信息，包括 kind/level/layer/status/since
   及类型化边。详见 :ndf-ref:`DEF-ELEM-002`。

交叉引用（cross-reference）
   条目正文内对其他条目 ID 的引用，建立规范图的链接关系。
   详见 :ndf-ref:`DEF-ELEM-003`。

规范性代码（normative code）
   条目正文中定义行为的代码块（非举例说明）。
   详见 :ndf-ref:`DEF-ELEM-004`。

追踪标记（tracking markers）
   条目正文内标记已知不完整性的内联标记（TBD/DSE）。
   详见 :ndf-ref:`DEF-ELEM-005`。

设计依据（rationale）
   条目正文内标记非规范性决策解释的块——"为什么"而非"做什么"。
   详见 :ndf-ref:`DEF-ELEM-006`。

设计选项（design option）
   条目级的参数化声明，记录被推迟到 DSE 的值或机制选择。
   详见 :ndf-ref:`DEF-ELEM-007`。

精化层（refinement layer）
   每个条目上的抽象层级标签（L0–L3），指示其在逐步精化序列中的位置：
   L0 意图，L1 契约，L2 机制，L3 可执行。

边（edge）
   条目间的类型化关系，编码在条目元数据中：
   ``refines``、``depends-on``、``conflicts-with``、``verifies``、
   ``derived-from``、``couples-with``、``blocks``。

格式基底（format substrate）
   NDF 规范文件的底层标记语言（如 Markdown 或 RST）。CLI 抽象层屏蔽
   格式基底的选择，用户和 agent 不直接接触（:ndf-ref:`CHR-004`）。
