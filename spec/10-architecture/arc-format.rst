.. _ARC-FMT-001:

NDF 格式架构
============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: CHR-000,CHR-004

本条目定义 NDF 元素到格式基底的映射架构。遵循 :ndf-ref:`CHR-004` 的
CLI 抽象原则，格式基底是实现细节，不暴露给用户和 agent。

.. _ARC-FMT-010:

格式无关契约
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: ARC-FMT-001

CLI 工具链和 Skill 行为 MUST 仅依赖 :ndf-ref:`DEF-ELEM-001` ~
:ndf-ref:`DEF-ELEM-007` 定义的 7 个 NDF 元素的语义，不依赖任何
特定格式的语法细节。

格式适配器（:ndf-ref:`ARC-FMT-030`）负责将格式特定的语法映射到
统一的内部数据模型（:ndf-ref:`ARC-DM-001`）。如果未来添加新格式
适配器，CLI 接口和 Skill 行为 MUST NOT 变化。

.. _ARC-FMT-020:

当前首选格式
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-FMT-001

当前首选格式基底为 reStructuredText (RST)，首选解析库为 docutils。
依据 :ndf-ref:`REF-FE-050` 的综合评分（RST 4.7/5 vs MD 2.6/5），
RST 的 directive/role 机制与 NDF 的 7 个元素精确对应。

此决策记录在 :ndf-ref:`D-0001`。未来可以添加 Markdown 适配器
（:ndf-ref:`ARC-FMT-030`），不影响 CLI 接口和 Skill 行为。

.. _ARC-FMT-030:

格式适配器接口
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-FMT-001

每个格式适配器 MUST 实现以下接口：

.. code-block:: python
   :class: ndf-normative

   class FormatAdapter(Protocol):
       file_extension: str

       def load_spec(self, spec_root: Path, config: NdfConfig) -> Spec: ...
       def extract_clauses(self, doc_tree: Any, file_path: Path) -> list[Clause]: ...
       def extract_cross_refs(self, doc_tree: Any, file_path: Path) -> list[CrossRef]: ...
       def extract_tbd_markers(self, doc_tree: Any, file_path: Path) -> list[TbdMarker]: ...
       def extract_dse_markers(self, doc_tree: Any, file_path: Path) -> list[DseMarker]: ...
       def extract_code_blocks(self, doc_tree: Any, file_path: Path) -> list[CodeBlock]: ...

适配器通过 ``ndf.yaml`` 的 ``format`` 字段选择。当前仅支持 ``rst``。

.. _ARC-FMT-040:

RST 适配器映射
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-FMT-020

RST 适配器将 NDF 的 7 个元素映射到以下 RST 构造：

=== ============ ============================== ==============================
编号 元素        RST 构造                       docutils 节点类型
=== ============ ============================== ==============================
E1  条目身份    ``.. _ID:`` + 节标题           target + section
E2  条目元数据  ``.. ndf-meta::`` + field list  自定义 directive
E3  交叉引用    ``:ndf-ref:`ID``               自定义 role → pending_xref
E4  规范性代码  ``.. code-block::`` + :class:  literal_block
E5  追踪标记    ``:tbd:`...`` / ``:dse:`...``  自定义 role
E6  设计依据    ``.. rationale::``             自定义 directive
E7  设计选项    ``.. ndf-option::`` + field list 自定义 directive
=== ============ ============================== ==============================

RST 适配器 MUST 在解析前注册 3 个自定义 directive（``ndf-meta``、
``ndf-option``、``rationale``）和 3 个自定义 role（``ndf-ref``、
``tbd``、``dse``）。这是标准的 docutils 扩展方式，无需修改解析器核心。

.. _ARC-FMT-050:

RST 元数据字段定义
------------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-FMT-040

``.. ndf-meta::`` 指令识别以下字段。除非另有说明，所有字段均为可选。

核心字段（每个条目 SHOULD 具备）：

====== ======== ============================================================
字段   必需     描述
====== ======== ============================================================
kind   是       ``req``、``def``、``arch``、``constraint``、``option``、
               ``verif``、``info``、``decision``、``question``
level  是       ``must``、``should``、``may``、``tbd``
layer  是       ``L0``、``L1``、``L2``、``L3``（依 ``ndf.yaml``）
status 是       ``draft``、``stable``、``deprecated``、
               ``superseded-by=ID``
since  是       条目进入当前内容的规范版本
====== ======== ============================================================

边字段（条目间的类型化关系）：

=============== ============================================================
字段            描述
=============== ============================================================
refines         本条目精化（细化）目标条目
depends-on      本条目依赖于目标条目
conflicts-with  本条目与目标条目冲突
verifies        本条目验证目标条目
derived-from    本条目派生自目标条目
couples-with    本设计选项与目标选项耦合
blocks          本待决问题阻塞目标条目
affects         （决策记录）本决策影响的条目
=============== ============================================================

来源字段（用于摄入的参考材料）：

============== ============================================================
字段           描述
============== ============================================================
origin         精确来源条目和版本（如 "IEEE 802.3-2022 §3.2.9"）
origin-status  ``verbatim``、``paraphrase`` 或 ``interpretation``
model          ``models/`` 下可执行参考模型的路径
date           （决策记录）决策日期
============== ============================================================

.. _ARC-FMT-060:

RST 条目解剖
------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-FMT-040

RST 中 NDF 条目的完整结构：

.. code-block:: rst

   .. _CLAUSE-ID:

   Clause heading
   ==============

   .. ndf-meta::
      :kind: req
      :level: must
      :layer: L1
      :status: draft
      :since: 0.3
      :refines: PARENT-ID

   Body text with :ndf-ref:`OTHER-ID` references.

   :tbd:`description of what is undecided`

   :dse:`parameter_name default=X range=..→TARGET-ID`

   .. code-block:: python
      :class: ndf-normative

      def my_function():
          ...

   .. rationale::

      Explanation of why this decision was made.

   .. ndf-option::
      :default: 64
      :explore: 32,48,64,96,128
      :unit: entries

规则：

- ``.. ndf-meta::`` 指令 MUST 紧跟在节标题之后（正文之前）。
- ``.. ndf-option::`` 指令 MUST 出现在 ``kind=option`` 的条目中。
- ``.. rationale::`` 指令将其内容标记为非规范性——检查器 MUST NOT
  标记其中的规范性关键词（MUST、SHALL）。
- 如果某个节不包含 ``.. ndf-meta::`` 指令，则默认为信息性的——
  解析器 MUST NOT 为其创建 ``Clause`` 对象。
