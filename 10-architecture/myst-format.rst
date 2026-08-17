.. _def-myst-001:

MyST 格式定义
=============

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: arc-fmt-001,def-elem-001,def-elem-002,def-elem-003,def-elem-004,def-elem-005,def-elem-006,def-elem-007

本条目定义 NDF 元素到 MyST Markdown 格式基底的映射——每个元素在 MyST 中如何书写。

本条目仅定义格式语法和约束，不定义解析、检查等行为。

.. _def-myst-010:

MyST 元素映射总览
-----------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-001

MyST 适配器将 NDF 的 7 个元素映射到以下 MyST 构造。每个元素的语义由
:ref:`def-elem-001` ~ :ref:`def-elem-007` 定义，本条目及
子条目（def-myst-011 ~ def-myst-017）定义其 MyST 语法表达方式。

元素 → MyST 构造映射
^^^^^^^^^^^^^^^^^^

====== ============ ========================== ========== ============
编号   元素         MyST 构造                 构造类型   NDF 自定义
====== ============ ========================== ========== ============
E1     条目身份     ``(ID)=`` + ATX 标题      内置       否
E2     条目元数据   ``:::{ndf-meta}`` fence  directive  是
E3     交叉引用     ``[](#ID)`` Markdown link link       否*
E4     规范性代码   fenced code +             built-in   否**
                     ``{.ndf-normative}`` attr
E5     追踪标记     ``{tbd}`` role            role       是
                     ``{dse}`` role            role       是
E6     设计依据     ``:::{rationale}`` fence  directive  是
E7     设计选项     ``:::{ndf-option}`` fence directive  是
====== ============ ========================== ========== ============

\* E3 交叉引用使用 Markdown 链接语法——MyST 文档推荐的原生方式，
  比 ``{ref}`` 角色更易输入且同样支持自动解析目标标题。

\*\* E4 规范性代码通过 ``{.ndf-normative}`` 属性（attrs_block 扩展）
  区分规范性代码与信息性代码。信息性代码为标准 Markdown fenced code，
  无属性标记。

NDF directive 统一使用 colon fence（``:::``）而非 triple-backtick
围栏。colon fence 是 MyST 的 extended syntax，在标准 Markdown 编辑器
中渲染为纯文本而非代码块，兼容性更好。

以下各子条目定义每个元素的 MyST 语法规范。

.. _def-myst-011:

MyST 条目身份（E1）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-010,def-elem-001

条目身份（:ref:`def-elem-001`）在 MyST 中通过显式 target 标记和
ATX 标题联合表达。

语法
^^^^

.. code-block:: markdown
   :class: ndf-normative

   (CLAUSE-ID)=
   ## 条目标题

语法说明

``(ID)=`` 是 MyST 的 **target** 语法，定义于 MyST 规范的"创建显式
目标"机制。MyST 提供三种创建 target 的方式，``(label)=`` 是其一，
等价于 RST 的 ``.. _label:`` 超链接目标。

target 置于一个块元素（通常是标题）上方独立一行，创建一个可引用的
锚点。锚点**附着到紧随其后的块元素**——不是修饰段落，而是为下一个
块创建命名引用点。当通过 ``[](#ID)`` 引用时，链接跳转到该块。

``=`` 号是语法标记，将 ``(label)=`` 与普通括号表达式区分。标签
放在 ``()`` 内，成为引用 ID。

构成要素：

- **锚点标记** ``(CLAUSE-ID)=``——为条目分配全局唯一锚点，
  置于标题上方独立一行。ID 格式为 ``{PREFIX}-{AREA}-{NUMBER}``，
  前缀由 ``ndf.yaml`` 的 ``id-prefixes`` 声明。
- **ATX 标题**——紧跟在锚点之后，作为条目的人类可读名称。标题级别由
  ``#`` 数量决定（``#`` 到 ``######``），不受 NDF 限制。

约束
^^^^

- 每个 ``(ID)=`` 锚点 MUST 与一个 ATX 标题关联，且该节 MUST 包含
  ``{ndf-meta}`` 指令——独立的锚点及不包含 ``{ndf-meta}``
  的节不被视为条目。

.. _def-myst-012:

MyST 条目元数据（E2）
~~~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-010,def-elem-002

条目元数据（:ref:`def-elem-002`）在 MyST 中通过自定义指令
``{ndf-meta}`` 表达，携带字段列表选项。使用 colon fence
（``:::``）围栏以获得标准 Markdown 兼容性。

语法
^^^^

.. code-block:: markdown
   :class: ndf-normative

   :::{ndf-meta}
   :kind: req
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: PARENT-ID
   :::

语法说明

``:field: value`` 是 MyST 规范定义的 directive 选项块标准语法——
选项块从指令体的第一行开始，由 ``:`` 前缀的行组成，遵循 YAML-like
映射语法（``key: value``）。

MyST 同时支持一种替代格式（old-style options block）：用 ``---``
分隔符包裹、无 ``:`` 前缀的纯 ``key: value``。两种格式均为 MyST
原生支持。NDF 选用 ``:field: value`` 标准格式，因为它更广泛使用、
IDE 兼容性更好。

``:::`` colon fence 是 MyST 的 extended syntax，等价于
```` ``` ```` triple-backtick 围栏，但在标准 Markdown 编辑器中
渲染为纯文本而非代码块，兼容性更好。NDF 统一使用 colon fence
表达所有 directive。

构成要素：

- **指令名** ``ndf-meta``——NDF 自定义 directive，在 MyST 中以
  ``:::{ndf-meta}`` colon fence 标记。
- **字段列表选项**——每个选项为 ``:field: value`` 格式，位于围栏
  开标记之后。NDF 定义的元数据字段：kind, level, layer, status,
  since, refines, depends-on, origin, origin-status, model, date。

约束
^^^^

- ``:::{ndf-meta}`` 指令 MUST 紧跟在标题之后、正文之前。
- 每个条目 MUST 有一个且仅有一个 ``:::{ndf-meta}`` 指令。
- 如果某个节不包含 ``:::{ndf-meta}`` 指令，则该节默认为信息性的。

.. _def-myst-013:

MyST 交叉引用（E3）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-010,def-elem-003

交叉引用（:ref:`def-elem-003`）在 MyST 中使用 Markdown 链接语法。
MyST 文档推荐使用 Markdown 原生链接而非 ``{ref}`` 角色——
"it is recommended to use the Markdown syntax where possible, which
is more portable and native to MyST"。

语法
^^^^

两种形式：

.. code-block:: markdown
   :class: ndf-normative

   [](#CLAUSE-ID)
   [显示文本](#CLAUSE-ID)

构成要素：

- **链接语法**——标准 Markdown 链接，``#`` 前缀表示内部引用。
- **目标 ID**——被引用条目的 ID，必须指向规范树中存在的
  ``(ID)=`` 锚点。
- **显示文本**（可选）——不提供时，MyST 自动解析目标的标题文本
  作为显示内容；提供时显示给定文本。

.. _def-myst-014:

MyST 规范性代码（E4）
~~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-010,def-elem-004

规范性代码（:ref:`def-elem-004`）在 MyST 中使用标准 Markdown
fenced code（```` ```lang ````），通过 ``{.ndf-normative}`` 属性
（MyST attrs_block 扩展）区分规范性代码与信息性代码。

语法
^^^^

**规范性代码**：

.. code-block:: markdown
   :class: ndf-normative

   {.ndf-normative}
   ```python
   def my_function():
       ...
   ```

**信息性代码**：

.. code-block:: markdown

   ```python
   def example():
       ...
   ```

构成要素：

- **fenced code**——标准 Markdown 代码围栏，携带语言参数。
  无需 directive 包装，是原生 Markdown 语法。
- **``{.ndf-normative}`` 属性**——置于代码围栏上方独立一行，
  通过 MyST attrs_block 扩展为代码块添加 ``ndf-normative`` class。
  标记此代码块为规范性（定义行为）。

约束
^^^^

- 规范性代码块 MUST 在围栏上方标注 ``{.ndf-normative}`` 属性。
- 不带此属性的代码块为信息性。
- attrs_block 扩展需在项目配置中启用。

.. _def-myst-015:

MyST 追踪标记（E5）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-010,def-elem-005

追踪标记（:ref:`def-elem-005`）在 MyST 中通过两个自定义内联
角色 ``{tbd}`` 和 ``{dse}`` 表达。

语法
^^^^

**TBD 标记**：

.. code-block:: markdown
   :class: ndf-normative

   {tbd}`描述文本`

**DSE 标记**：

.. code-block:: markdown
   :class: ndf-normative

   {dse}`参数名 default=X range=..→TARGET-ID`

构成要素：

- **角色名** ``tbd`` / ``dse``——NDF 自定义 role。
- **角色内容**——对于 ``{tbd}``，描述待定内容；对于 ``{dse}``，
  结构化参数表达式。

DSE 角色内容格式：

``参数名 default=默认值 range=范围→关联选项ID``

各部分均为可选，但 ``default`` SHOULD 提供以使实现不被阻塞。

.. _def-myst-016:

MyST 设计依据（E6）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-010,def-elem-006

设计依据（:ref:`def-elem-006`）在 MyST 中通过自定义指令
``{rationale}`` 表达。使用 colon fence 围栏。

语法
^^^^

.. code-block:: markdown
   :class: ndf-normative

   :::{rationale}
   解释性文本，说明为什么做出此设计选择。
   :::

构成要素：

- **指令名** ``rationale``——NDF 自定义 directive。
- **指令内容**——围栏内的解释性文本，标记为非规范性。

约束
^^^^

- ``:::{rationale}`` 指令 SHOULD 出现在规范性陈述之后。

.. _def-myst-017:

MyST 设计选项（E7）
~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-010,def-elem-007

设计选项（:ref:`def-elem-007`）在 MyST 中通过自定义指令
``{ndf-option}`` 表达，携带字段列表选项。使用 colon fence 围栏。

语法
^^^^

.. code-block:: markdown
   :class: ndf-normative

   :::{ndf-option}
   :default: 64
   :explore: 32,48,64,96,128
   :unit: entries
   :::

构成要素：

- **指令名** ``ndf-option``——NDF 自定义 directive。
- **字段列表选项**：
  - ``default``——在 DSE 关闭此选项前应使用的默认值。
  - ``explore``——允许的取值，离散集合或连续区间。
  - ``unit``（可选）——值的量纲。

.. _def-myst-060:

MyST 条目解剖
-------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: def-myst-001

MyST 中 NDF 条目的完整结构：

.. code-block:: markdown
   :class: ndf-normative

   (CLAUSE-ID)=
   ## Clause heading

   :::{ndf-meta}
   :kind: req
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: PARENT-ID
   :::

   Body text with [](#OTHER-ID) references.

   {tbd}`description of what is undecided`

   {dse}`parameter_name default=X range=..→TARGET-ID`

   {.ndf-normative}
   ```python
   def my_function():
       ...
   ```

   :::{rationale}
   Explanation of why this decision was made.
   :::

   :::{ndf-option}
   :default: 64
   :explore: 32,48,64,96,128
   :unit: entries
   :::
