.. _DEF-RST-001:

RST 格式定义
============

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: ARC-FMT-001,DEF-ELEM-001,DEF-ELEM-002,DEF-ELEM-003,DEF-ELEM-004,DEF-ELEM-005,DEF-ELEM-006,DEF-ELEM-007

本条目定义 NDF 元素到 RST 格式基底的映射——每个元素在 RST 中如何书写。

本条目仅定义格式语法和约束，不定义解析、检查等行为。

.. _DEF-RST-010:

RST 元素映射总览
----------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-001

RST 适配器将 NDF 的 7 个元素映射到以下 RST 构造。每个元素的语义由
:ndf-ref:`DEF-ELEM-001` ~ :ndf-ref:`DEF-ELEM-007` 定义，本条目及
子条目（DEF-RST-011 ~ DEF-RST-017）定义其 RST 语法表达方式。

元素 → RST 构造映射
^^^^^^^^^^^^^^^^^^

====== ============ =================== ========== ============
编号   元素         RST 构造            构造类型   NDF 自定义
====== ============ =================== ========== ============
E1     条目身份     ``.. _ID:`` + 标题  内置       否
E2     条目元数据   ``.. ndf-meta::``   directive  是
E3     交叉引用     ``:ref:`ID```       role       半*
E4     规范性代码   ``.. code-block::`` directive  否**
                    + ``:class: ndf-normative``
E5     追踪标记     ``:tbd:``           role       是
                    ``:dse:``           role       是
E6     设计依据     ``.. rationale::``  directive  是
E7     设计选项     ``.. ndf-option::`` directive  是
====== ============ =================== ========== ============

\* E3 交叉引用使用标准 ``:ref:`` 角色（:ndf-ref:`D-0002`）。

\*\* E4 规范性代码通过 ``:class: ndf-normative`` 选项区分规范性代码与信息性代码。

以下各子条目定义每个元素的 RST 语法规范。

.. _DEF-RST-011:

RST 条目身份（E1）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-010,DEF-ELEM-001

条目身份（:ndf-ref:`DEF-ELEM-001`）在 RST 中通过内置的显式外部
超链接目标和节标题联合表达。

语法
^^^^

.. code-block:: rst
   :class: ndf-normative

   .. _CLAUSE-ID:

   条目标题
   ========

构成要素：

- **显式超链接目标** ``.. _CLAUSE-ID:``——为条目分配全局唯一锚点。
  ID 格式为 ``{PREFIX}-{AREA}-{NUMBER}``，前缀由 ``ndf.yaml`` 的
  ``id-prefixes`` 声明。
- **节标题**——紧跟在目标之后，作为条目的人类可读名称。标题级别由
  RST 嵌套规则决定，不受 NDF 限制。

约束
^^^^

- 每个 ``.. _ID:`` 目标 MUST 与一个节标题关联，且该节 MUST 包含
  ``.. ndf-meta::`` 指令——独立的目标及不包含 ``.. ndf-meta::``
  的节不被视为条目。

.. _DEF-RST-012:

RST 条目元数据（E2）
~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-010,DEF-ELEM-002

条目元数据（:ndf-ref:`DEF-ELEM-002`）在 RST 中通过自定义指令
``.. ndf-meta::`` 表达，携带字段列表选项。

语法
^^^^

.. code-block:: rst
   :class: ndf-normative

   .. ndf-meta::
      :kind: req
      :level: must
      :layer: L1
      :status: draft
      :since: 0.3
      :refines: PARENT-ID

构成要素：

- **指令名** ``ndf-meta``——NDF 自定义 directive。
- **字段列表选项**——每个选项为 ``:field: value`` 格式。NDF 定义
  的元数据字段：kind, level, layer, status, since, refines,
  depends-on, origin, origin-status, model, date。

约束
^^^^

- ``.. ndf-meta::`` 指令 MUST 紧跟在节标题之后、正文之前。
- 每个条目 MUST 有一个且仅有一个 ``.. ndf-meta::`` 指令。
- 如果某个节不包含 ``.. ndf-meta::`` 指令，则该节默认为信息性的。

.. _DEF-RST-013:

RST 交叉引用（E3）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-010,DEF-ELEM-003

交叉引用（:ndf-ref:`DEF-ELEM-003`）在 RST 中使用标准 ``:ref:``
角色（:ndf-ref:`D-0002`）。

语法
^^^^

两种形式：

.. code-block:: rst
   :class: ndf-normative

   :ref:`CLAUSE-ID`
   :ref:`显示文本 <CLAUSE-ID>`

构成要素：

- **角色名** ``ref``——标准 RST 角色。
- **目标 ID**——被引用条目的 ID，必须指向规范树中存在的
  ``.. _ID:`` 目标。
- **显示文本**（可选）——用尖括号包裹，替代 ID 在正文中显示。

.. _DEF-RST-014:

RST 规范性代码（E4）
~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-010,DEF-ELEM-004

规范性代码（:ndf-ref:`DEF-ELEM-004`）在 RST 中通过 ``.. code-block::``
指令加 ``:class: ndf-normative`` 选项区分规范性代码与信息性代码。

语法
^^^^

.. code-block:: rst
   :class: ndf-normative

   .. code-block:: python
      :class: ndf-normative

      def my_function():
          ...

构成要素：

- **指令名** ``code-block``——RST 代码指令，携带语言参数。
- **:class: 选项**——``ndf-normative`` 标记此代码块为规范性
  （定义行为），不带此标记的代码块为信息性（举例说明）。

约束
^^^^

- 规范性代码块 MUST 携带 ``:class: ndf-normative`` 选项。
- 不带此选项的代码块为信息性。

.. _DEF-RST-015:

RST 追踪标记（E5）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-010,DEF-ELEM-005

追踪标记（:ndf-ref:`DEF-ELEM-005`）在 RST 中通过两个自定义内联
角色 ``:tbd:`` 和 ``:dse:`` 表达。

语法
^^^^

**TBD 标记**：

.. code-block:: rst
   :class: ndf-normative

   :tbd:`描述文本`

**DSE 标记**：

.. code-block:: rst
   :class: ndf-normative

   :dse:`参数名 default=X range=..→TARGET-ID`

构成要素：

- **角色名** ``tbd`` / ``dse``——NDF 自定义 role。
- **角色内容**——对于 ``:tbd:``，描述待定内容；对于 ``:dse:``，
  结构化参数表达式。

DSE 角色内容格式：

``参数名 default=默认值 range=范围→关联选项ID``

各部分均为可选，但 ``default`` SHOULD 提供以使实现不被阻塞。

.. _DEF-RST-016:

RST 设计依据（E6）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-010,DEF-ELEM-006

设计依据（:ndf-ref:`DEF-ELEM-006`）在 RST 中通过自定义指令
``.. rationale::`` 表达。

语法
^^^^

.. code-block:: rst
   :class: ndf-normative

   .. rationale::

      解释性文本，说明为什么做出此设计选择。

构成要素：

- **指令名** ``rationale``——NDF 自定义 directive。
- **指令内容**——缩进的解释性文本，标记为非规范性。

约束
^^^^

- ``.. rationale::`` SHOULD 出现在规范性陈述之后。

.. _DEF-RST-017:

RST 设计选项（E7）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-010,DEF-ELEM-007

设计选项（:ndf-ref:`DEF-ELEM-007`）在 RST 中通过自定义指令
``.. ndf-option::`` 表达，携带字段列表选项。

语法
^^^^

.. code-block:: rst
   :class: ndf-normative

   .. ndf-option::
      :default: 64
      :explore: 32,48,64,96,128
      :unit: entries

构成要素：

- **指令名** ``ndf-option``——NDF 自定义 directive。
- **字段列表选项**：
  - ``default``——在 DSE 关闭此选项前应使用的默认值。
  - ``explore``——允许的取值，离散集合或连续区间。
  - ``unit``（可选）——值的量纲。

.. _DEF-RST-060:

RST 条目解剖
------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: DEF-RST-001

RST 中 NDF 条目的完整结构：

.. code-block:: rst
   :class: ndf-normative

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
