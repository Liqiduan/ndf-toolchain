.. _PARS-000:

规范树解析意图
==============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: draft
   :since: 0.3
   :refines: CHR-000,CHR-004

解析器读取规范树并生成 ``Spec`` 对象（:ndf-ref:`ARC-DM-040`）——包含
元数据、交叉引用和追踪标记的完整索引条目集合。解析行为通过格式适配器
（:ndf-ref:`ARC-FMT-030`）实现，格式基底不暴露给 CLI 和 Skill。

.. _PARS-001:

规范树发现
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: PARS-000

解析器 MUST 发现规范根目录下所有格式适配器支持的文件。规范根目录由以下
方式确定：

1. ``--spec-root`` CLI 参数，如果提供了的话。
2. 当前工作目录下存在 ``ndf.yaml`` 的 ``spec/`` 目录。
3. 如果两者均未找到，MUST 报错。

解析器 MUST 从规范根目录读取 ``ndf.yaml`` 以获取 ``NdfConfig``
（:ndf-ref:`ARC-DM-010`）。如果 ``ndf.yaml`` 缺失或格式错误，解析器
MUST 失败。

``models/``、``refs/`` 及不含格式适配器支持的文件的目录在条目提取时
MUST 跳过，但 MUST 记录在 ``Spec.files`` 列表中以供来源追踪。

.. _PARS-010:

RST 解析器配置
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: PARS-000,ARC-FMT-040

RST 适配器 MUST 使用 docutils 的 ``publish_doctree``（或等价方法）将
每个 ``.rst`` 文件解析为文档树。解析器 MUST 在解析前注册以下自定义构造：

- ``.. ndf-meta::`` 指令——提取字段列表选项为 ``ClauseMeta``
  （:ndf-ref:`ARC-DM-020`）。
- ``.. ndf-option::`` 指令——提取 ``default``、``explore``、``unit``
  为 ``OptionSpec``。
- ``.. rationale::`` 指令——将内容标记为非规范性。
- ``:ref:`` 角色——生成包含目标 ID 和可选显示文本的
  ``pending_xref`` 节点（:ndf-ref:`D-0002`）。
- ``:tbd:`` 角色——生成 ``TbdMarker`` 节点。
- ``:dse:`` 角色——生成 ``DseMarker`` 节点。

解析器 MUST 将 docutils 配置为 ``report_level=SEVERE``，在解析期间
抑制非致命警告，并将错误单独收集供检查器使用
（:ndf-ref:`CHK-000`）。

.. _PARS-020:

条目提取
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: PARS-000

RST 适配器 MUST 通过遍历以下节点模式从文档树中提取条目：

1. 名称匹配已注册 ID 前缀（来自 ``ndf.yaml`` ``id-prefixes``）的
   ``target`` 节点——这是条目 ID。
2. 紧跟在 target 之后的 ``section`` 节点——这是条目标题和边界。
3. section 内的 ``.. ndf-meta::`` 指令节点——这是条目元数据。

条目正文是 ``.. ndf-meta::`` 指令与下一个同级或更高级节标题之间的
RST 源文本。解析器 MUST 保留 target 节点的源行号作为条目的
``line_number`` 字段。

如果某个节不包含 ``.. ndf-meta::`` 指令，则默认为信息性的——它不是
条目，解析器 MUST NOT 为其创建 ``Clause`` 对象。

.. _PARS-030:

交叉引用提取
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: PARS-000

RST 适配器 MUST 从文档树中的 ``:ref:`` 角色节点提取交叉引用（:ndf-ref:`D-0002`）。
每个 ``:ref:`` 角色生成一个 ``CrossRef`` 对象
（:ndf-ref:`ARC-DM-030`），包含：

- ``target_id``——被引用的条目 ID。
- ``display_text``——显示文本（如果提供了 ``:ref:`text <ID>```），
  否则为 ``None``。
- ``line_number``——角色的源行号。

解析器 MUST 同时从 ``.. ndf-meta::`` 选项（``refines``、
``depends-on`` 等）中提取类型化边，并添加到 ``Spec.edges`` 集合中。

.. _PARS-040:

规范性代码块检测
----------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: PARS-000

RST 适配器 MUST 检测条目正文中带有 ``:class: ndf-normative`` 的
``.. code-block::`` 指令。每个此类代码块生成一个 ``CodeBlock`` 对象
（:ndf-ref:`ARC-DM-030`），``is_normative=True``。不带此类的代码块
以 ``is_normative=False`` 记录（信息性示例）。

.. _PARS-050:

TBD 和 DSE 标记提取
--------------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: PARS-000

RST 适配器 MUST 从文档树中提取 ``:tbd:`` 和 ``:dse:`` 角色节点。每个
分别生成 ``TbdMarker`` 或 ``DseMarker`` 对象，记录描述文本和源行号。

解析器 MUST 同时按条目统计这些标记以供统计使用
（:ndf-ref:`COV-000`）。
