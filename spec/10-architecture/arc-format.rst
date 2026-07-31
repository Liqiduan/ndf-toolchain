.. _ARC-FMT-001:

NDF 格式架构
============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L1
   :status: stable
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
   :status: stable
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

RST 元素映射总览
----------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-020

RST 适配器将 NDF 的 7 个元素映射到以下 RST 构造。每个元素的语义由
:ndf-ref:`DEF-ELEM-001` ~ :ndf-ref:`DEF-ELEM-007` 定义，本条目及
子条目（ARC-FMT-041 ~ ARC-FMT-047）定义其 RST 语法表达方式。

元素 → RST 构造映射
^^^^^^^^^^^^^^^^^^^

===== ============ =================== ========== ============ ==============================
编号  元素         RST 构造            构造类型   NDF 自定义   docutils 节点类型
===== ============ =================== ========== ============ ==============================
E1    条目身份     ``.. _ID:`` + 标题  内置       否           target + section
E2    条目元数据   ``.. ndf-meta::``   directive  是           自定义 directive
E3    交叉引用     ``:ref:`ID```       role       半*          pending_xref
E4    规范性代码   ``.. code-block::`` directive  否**         literal_block
                   + ``:class: ndf-normative``
E5    追踪标记     ``:tbd:``           role       是           自定义 role
                   ``:dse:``           role       是           自定义 role
E6    设计依据     ``.. rationale::``  directive  是           自定义 directive
E7    设计选项     ``.. ndf-option::`` directive  是           自定义 directive
===== ============ =================== ========== ============ ==============================

\* E3 交叉引用使用标准 ``:ref:`` 角色（:ndf-ref:`D-0002`）。在
Sphinx/Esbonio 环境中 ``:ref:`` 是内置角色，获得原生 IDE 支持
（F12 跳转、自动补全、反向查找）；在 docutils 环境中需注册为
自定义角色，语义与 ``:ndf-ref:`` 完全相同。

\*\* E4 规范性代码使用 ``.. code-block::`` 指令（由 Pygments 扩展
提供），规范性标记通过 ``:class: ndf-normative`` 选项区分，无需
自定义 directive。

自定义构造注册清单
^^^^^^^^^^^^^^^^^^

RST 适配器 MUST 在解析前注册以下自定义构造：

- 3 个自定义 directive：``ndf-meta``、``ndf-option``、``rationale``
- 3 个自定义 role：``ref``（docutils 环境下注册）、``tbd``、``dse``

这是标准的 docutils 扩展方式，无需修改解析器核心（:ndf-ref:`Q-001`）。

以下各子条目定义每个元素的 RST 语法规范。

.. _ARC-FMT-041:

RST 条目身份（E1）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-040,DEF-ELEM-001

条目身份（:ndf-ref:`DEF-ELEM-001`）在 RST 中通过内置的显式外部
超链接目标和节标题联合表达。

语法
^^^^

.. code-block:: rst

   .. _CLAUSE-ID:

   条目标题
   ========

构成要素：

- **显式超链接目标** ``.. _CLAUSE-ID:``——为条目分配全局唯一锚点。
  ID 格式为 ``{PREFIX}-{AREA}-{NUMBER}``，前缀由 ``ndf.yaml`` 的
  ``id-prefixes`` 声明。
- **节标题**——紧跟在目标之后，作为条目的人类可读名称。标题级别由
  RST 嵌套规则决定，不受 NDF 限制。

docutils 映射
^^^^^^^^^^^^^

- ``.. _ID:`` → ``target`` 节点（name 属性为 ID）
- 节标题 → ``section`` 节点（包含标题文本）

约束
^^^^

- 每个 ``.. _ID:`` 目标 MUST 与一个节标题关联——独立的目标不被
  视为条目。
- ID MUST 匹配 ``ndf.yaml`` 中声明的某个前缀模式。
- 同一 ID MUST NOT 在规范树中出现多次（重复 ID 由检查器报告）。

.. _ARC-FMT-042:

RST 条目元数据（E2）
~~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-040,DEF-ELEM-002

条目元数据（:ndf-ref:`DEF-ELEM-002`）在 RST 中通过自定义指令
``.. ndf-meta::`` 表达，携带字段列表选项。

语法
^^^^

.. code-block:: rst

   .. ndf-meta::
      :kind: req
      :level: must
      :layer: L1
      :status: draft
      :since: 0.3
      :refines: PARENT-ID

构成要素：

- **指令名** ``ndf-meta``——NDF 自定义 directive，在解析前注册
  （:ndf-ref:`ARC-FMT-040`）。
- **字段列表选项**——每个选项为 ``:field: value`` 格式。
  字段定义见 :ndf-ref:`ARC-FMT-050`。

docutils 映射
^^^^^^^^^^^^^

- ``.. ndf-meta::`` → 自定义 directive 节点，其选项映射为
  ``ClauseMeta`` 数据结构（:ndf-ref:`ARC-DM-020`）。

约束
^^^^

- ``.. ndf-meta::`` 指令 MUST 紧跟在节标题之后、正文之前。
- 每个条目 MUST 有一个且仅一个 ``.. ndf-meta::`` 指令。
- 如果某个节不包含 ``.. ndf-meta::`` 指令，则该节默认为信息性的——
  解析器 MUST NOT 为其创建 ``Clause`` 对象。

.. _ARC-FMT-043:

RST 交叉引用（E3）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-040,DEF-ELEM-003

交叉引用（:ndf-ref:`DEF-ELEM-003`）在 RST 中使用标准 ``:ref:``
角色（:ndf-ref:`D-0002`）。

语法
^^^^

两种形式：

.. code-block:: rst

   :ref:`CLAUSE-ID`
   :ref:`显示文本 <CLAUSE-ID>`

构成要素：

- **角色名** ``ref``——Sphinx 标准 role，在 docutils 环境下注册为
  自定义角色。
- **目标 ID**——被引用条目的 ID，必须指向规范树中存在的
  ``.. _ID:`` 目标。
- **显示文本**（可选）——用尖括号包裹，替代 ID 在正文中显示。

docutils 映射
^^^^^^^^^^^^^

- ``:ref:`ID``` → ``pending_xref`` 节点（refdomain="std",
  reftype="ref"）
- 在 Sphinx/Esbonio 中，``:ref:`` 是内置角色，获得原生 IDE 支持
  （F12 跳转、自动补全、反向查找）。
- 在 docutils 中，NDF 工具链注册 ``:ref:`` 为自定义角色，行为与
  原 ``:ndf-ref:`` 完全相同。

约束
^^^^

- 目标 ID MUST 指向规范树中存在的 ``.. _ID:`` 目标——悬空引用由
  检查器报告（:ndf-ref:`CHK-000`）。
- 类型化边（refines、depends-on 等）MUST NOT 通过 ``:ref:``
  表达——它们在 ``.. ndf-meta::`` 的边字段中表达
  （:ndf-ref:`ARC-FMT-050`）。

.. _ARC-FMT-044:

RST 规范性代码（E4）
~~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-040,DEF-ELEM-004

规范性代码（:ndf-ref:`DEF-ELEM-004`）在 RST 中通过 ``.. code-block::``
指令加 ``:class: ndf-normative`` 选项区分规范性代码与信息性代码。

语法
^^^^

.. code-block:: rst

   .. code-block:: python
      :class: ndf-normative

      def my_function():
          ...

构成要素：

- **指令名** ``code-block``——由 Pygments 扩展提供（非 docutils 核心），
  用于语法高亮。
- **语言参数**——代码的编程语言（如 ``python``、``rst``）。
- **:class: 选项**——``ndf-normative`` 标记此代码块为规范性
  （定义行为），不带此标记的代码块为信息性（举例说明）。

docutils 映射
^^^^^^^^^^^^^

- ``.. code-block::`` → ``literal_block`` 节点
- ``:class: ndf-normative`` → 节点的 ``classes`` 属性中包含
  ``ndf-normative``

约束
^^^^

- 规范性代码块 MUST 携带 ``:class: ndf-normative`` 选项。
- 不带此选项的代码块 MUST 视为信息性（``is_normative=False``）。
- 检查器 MUST NOT 标记信息性代码块中的规范性关键词。

.. _ARC-FMT-045:

RST 追踪标记（E5）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-040,DEF-ELEM-005

追踪标记（:ndf-ref:`DEF-ELEM-005`）在 RST 中通过两个自定义内联
角色 ``:tbd:`` 和 ``:dse:`` 表达。

语法
^^^^

**TBD 标记**：

.. code-block:: rst

   :tbd:`描述文本`

**DSE 标记**：

.. code-block:: rst

   :dse:`参数名 default=X range=..→TARGET-ID`

构成要素：

- **角色名** ``tbd`` / ``dse``——NDF 自定义 role，在解析前注册
  （:ndf-ref:`ARC-FMT-040`）。
- **角色内容**——对于 ``:tbd:``，描述待定内容；对于 ``:dse:``，
  结构化参数表达式。

DSE 角色内容格式：

``参数名 default=默认值 range=范围→关联选项ID``

各部分均为可选，但 ``default`` SHOULD 提供以使实现不被阻塞。

docutils 映射
^^^^^^^^^^^^^

- ``:tbd:`...``` → 自定义 role 节点，生成 ``TbdMarker`` 对象
  （:ndf-ref:`ARC-DM-030`）。
- ``:dse:`...``` → 自定义 role 节点，生成 ``DseMarker`` 对象
  （:ndf-ref:`ARC-DM-030`）。

约束
^^^^

- ``:tbd:`` 和 ``:dse:`` MUST 出现在 ``.. ndf-meta::`` 之后的
  条目正文中。
- 解析器 MUST 按条目统计这些标记以供覆盖率统计
  （:ndf-ref:`COV-000`）。

.. _ARC-FMT-046:

RST 设计依据（E6）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-040,DEF-ELEM-006

设计依据（:ndf-ref:`DEF-ELEM-006`）在 RST 中通过自定义指令
``.. rationale::`` 表达。

语法
^^^^

.. code-block:: rst

   .. rationale::

      解释性文本，说明为什么做出此设计选择。

构成要素：

- **指令名** ``rationale``——NDF 自定义 directive，在解析前注册
  （:ndf-ref:`ARC-FMT-040`）。
- **指令内容**——缩进的解释性文本，标记为非规范性。

docutils 映射
^^^^^^^^^^^^^

- ``.. rationale::`` → 自定义 directive 节点，其内容被标记为
  非规范性（``is_normative=False``）。

约束
^^^^

- ``.. rationale::`` 指令将其内容标记为非规范性——检查器 MUST NOT
  标记其中的规范性关键词（MUST、SHALL 等）。
- ``.. rationale::`` SHOULD 出现在规范性陈述之后，解释"为什么"
  而非"做什么"。

.. _ARC-FMT-047:

RST 设计选项（E7）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-040,DEF-ELEM-007

设计选项（:ndf-ref:`DEF-ELEM-007`）在 RST 中通过自定义指令
``.. ndf-option::`` 表达，携带字段列表选项。

语法
^^^^

.. code-block:: rst

   .. ndf-option::
      :default: 64
      :explore: 32,48,64,96,128
      :unit: entries

构成要素：

- **指令名** ``ndf-option``——NDF 自定义 directive，在解析前注册
  （:ndf-ref:`ARC-FMT-040`）。
- **字段列表选项**：
  - ``default``——在 DSE 关闭此选项前应使用的默认值。
  - ``explore``——允许的取值，离散集合或连续区间。
  - ``unit``（可选）——值的量纲。

docutils 映射
^^^^^^^^^^^^^

- ``.. ndf-option::`` → 自定义 directive 节点，其选项映射为
  ``OptionSpec`` 数据结构（:ndf-ref:`ARC-DM-030`）。

约束
^^^^

- ``.. ndf-option::`` 指令 MUST 出现在 ``kind=option`` 的条目中。
- ``default`` 选项 SHOULD 提供以使实现不被阻塞。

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

:tbd:`需要基于Q-0002来判断下，哪些是需要固定在工程中，哪些是默认扩展的`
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

   Body text with :ref:`OTHER-ID` references.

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
