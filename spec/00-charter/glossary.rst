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
   原子级规范单元：RST 文件中由节标题分隔的块，携带稳定的全局唯一
   ID、``.. ndf-meta::`` 指令和正文。

规范树（spec tree）
   以 ``spec/`` 为根的目录层级，包含所有 NDF 条目、模型、决策记录
   和待决问题。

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
