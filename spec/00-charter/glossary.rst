.. _DEF-001:

术语定义
========

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1

条目（clause）
   原子级规范单元：规范文件中由节标题分隔的块，携带稳定的全局唯一
   ID、元数据指令和正文。条目的具体格式（RST/Markdown）由 CLI 抽象
   屏蔽，用户和 agent 通过 ``ndf`` 命令操作条目，不直接接触底层格式。

规范树（spec tree）
   以 ``spec/`` 为根的目录层级，包含所有 NDF 条目、模型、决策记录
   和待决问题。不同项目可定制目录结构和层级名称（:ndf-ref:`CHR-003`）。

方法论引导（methodology guidance）
   Skill 的核心职责：引导 agent 按照规范优先的工作流操作——创建条目、
   维护交叉引用、编译反馈为规范提交。与确定性操作（由 CLI 完成）互补
   （:ndf-ref:`CHR-002`）。

CLI 抽象层（CLI abstraction）
   ``ndf`` 命令行工具提供的稳定操作界面，屏蔽底层格式选型（RST 还是
   Markdown、用哪个 AST 库）和内部数据结构。``ndf trace``、
   ``ndf coverage`` 等命令的输出结构不随底层格式变化
   （:ndf-ref:`CHR-004`）。

ndf-meta
   自定义 RST 指令，为条目附加机器可读的元数据。字段包括
   ``kind``、``level``、``layer``、``status``、``since`` 及类型化边。

ndf-ref
   自定义 RST 角色，用于交叉引用条目 ID。写法为
   ``:ndf-ref:`ID``` 或 ``:ndf-ref:`显示文本 <ID>``。

ndf-option
   自定义 RST 指令，用于设计空间参数，包含 ``default``、``explore``
   和 ``unit`` 字段。

rationale
   自定义 RST 指令，标记规范条目内的非规范性设计依据。

tbd / dse
   自定义 RST 角色，分别用于追踪待决项（``:tbd:`描述```)和设计空间
   参数（``:dse:`描述```）。

docutils 文档树（doctree）
   docutils RST 解析器产生的文档树——带源码位置追踪的类型化嵌套节点
   结构，作为 NDF 解析的主 AST。

精化层（refinement layer）
   每个条目上的抽象层级标签（L0–L3），指示其在逐步精化序列中的位置：
   L0 意图，L1 契约，L2 机制，L3 可执行。

边（edge）
   条目间的类型化关系，编码在 ``.. ndf-meta::`` 选项中：
   ``refines``、``depends-on``、``conflicts-with``、``verifies``、
   ``derived-from``、``couples-with``、``blocks``。
