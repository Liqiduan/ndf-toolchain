.. _ARC-RST-001:

Markdown 到 RST 的 NDF 映射
============================

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CHR-000

本条目定义从原始基于 Markdown 的 NDF 语法（``normative_language.md``
§4）到基于 RST 的 NDF 的完整映射。每个 Markdown 构造都有对应的 RST
等价物，且更结构化、更可解析、更可扩展。

.. _ARC-RST-010:

条目身份标识
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

**Markdown NDF** 使用带内联锚点属性的标题：

.. code-block:: markdown

   ## Frame admission on ingress {#FWD-ADM-001}

**RST NDF** 使用引用标签后接节标题：

.. code-block:: rst

   .. _FWD-ADM-001:

   Frame admission on ingress
   ==========================

标签 ``.. _FWD-ADM-001:`` 是标准 RST 引用标签，docutils 将其解析为
文档树中的 ``target`` 节点。节标题提供人类可读的标题。标签和节
MUST 紧邻——解析器通过邻近性关联它们。

.. _ARC-RST-020:

条目元数据
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

**Markdown NDF** 使用含 key=value 对的 HTML 注释：

.. code-block:: markdown

   <!-- ndf: kind=req level=must layer=L1 status=stable since=0.3 -->

**RST NDF** 使用自定义 ``.. ndf-meta::`` 指令及字段列表选项：

.. code-block:: rst

   .. ndf-meta::
      :kind: req
      :level: must
      :layer: L1
      :status: stable
      :since: 0.3
      :refines: CHR-000

该指令 MUST 紧跟在节标题之后（正文之前）。``.. ndf-meta::`` 指令无
参数、无内容——仅有选项。所有选项为 key-value 对，由 docutils 解析为
``field_list``。

``.. ndf-meta::`` 指令 MUST 放置在条目正文内（节标题与下一个同级或
更高级节标题之间）。

.. _ARC-RST-021:

元数据字段
~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-020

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

.. _ARC-RST-030:

交叉引用
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

**Markdown NDF** 使用 wiki 风格的双括号语法：

.. code-block:: markdown

   [[ING-FCS-002]]
   [[CFG-PORT-007 | per-port configuration]]
   [[refs/ieee-802.1q#8.6.1 | 802.1Q §8.6.1]]

**RST NDF** 使用自定义 ``:ndf-ref:`` 角色：

.. code-block:: rst

   :ndf-ref:`ING-FCS-002`
   :ndf-ref:`per-port configuration <CFG-PORT-007>`
   :ndf-ref:`802.1Q §8.6.1 <refs/ieee-802.1q#8.6.1>`

``:ndf-ref:`` 角色 MUST 作为自定义解释文本角色注册到 docutils。解析器
将其解析为文档树中的 ``pending_xref`` 节点。``ndf check`` 命令 MUST
对悬空引用（引用了规范树中不存在为标签的 ID）报错。

.. _ARC-RST-040:

规范性代码块
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

**Markdown NDF** 使用带自定义 info 字符串的代码围栏：

.. code-block:: markdown

   ```python ndf:normative

**RST NDF** 使用标准 ``.. code-block::`` 指令及 ``:class:`` 选项：

.. code-block:: rst

   .. code-block:: python
      :class: ndf-normative

      def select_next(queues, deficit, quantum):
          ...

带有 ``:class: ndf-normative`` 的代码块是规范性的：它 *定义* 行为，
而不仅仅是举例说明。不带此类的代码块是信息性的（示例）。

.. _ARC-RST-050:

TBD 和 DSE 标记
---------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

**Markdown NDF** 使用 Unicode 尖括号：

.. code-block:: markdown

   ⟨TBD: debounce interval, see Q-001⟩
   ⟨DSE: buffer_depth default=64 range=32..128 → PRM-ROB-001⟩

**RST NDF** 使用自定义内联角色：

.. code-block:: rst

   :tbd:`debounce interval, see Q-001`
   :dse:`buffer_depth default=64 range=32..128 → PRM-ROB-001`

``:tbd:`` 和 ``:dse:`` 角色 MUST 注册到 docutils。解析器对它们进行
计数以供统计（:ndf-ref:`COV-000`）。

.. _ARC-RST-060:

设计依据块
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

**Markdown NDF** 使用带 ``rationale:`` 前缀的引用块：

.. code-block:: markdown

   > rationale: FCS-invalid frames must not consume pipeline credits;

**RST NDF** 使用自定义 ``.. rationale::`` 指令：

.. code-block:: rst

   .. rationale::

      FCS-invalid frames must not consume pipeline credits;
      see :ndf-ref:`D-0042` for the credit-accounting discussion.

``.. rationale::`` 指令将其内容标记为明确的非规范性内容。检查器 MUST NOT
标记 ``.. rationale::`` 指令内出现的规范性关键词（MUST、SHALL）。

.. _ARC-RST-070:

设计选项指令
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

**Markdown NDF** 将选项参数嵌入 ``<!-- ndf: -->`` 注释：

.. code-block:: markdown

   <!-- ndf: default=64 explore=32,48,64,96,128 unit=entries -->

**RST NDF** 使用专用的 ``.. ndf-option::`` 指令：

.. code-block:: rst

   .. ndf-option::
      :default: 64
      :explore: 32,48,64,96,128
      :unit: entries

``.. ndf-option::`` 指令 MUST 出现在 ``option`` 类型的条目中。它将设计
空间参数与条目的正文描述分离，使其无需解析内联标记即可被机器读取。

.. _ARC-RST-080:

决策记录
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

RST 中的决策记录使用相同的 ``.. ndf-meta::`` 指令，设置
``kind=decision`` 并使用结构化正文：

.. code-block:: rst

   .. _D-0042:

   Credit accounting excludes FCS-invalid frames
   ================================================

   .. ndf-meta::
      :kind: decision
      :date: 2026-07-14
      :affects: FWD-ADM-001,ING-FCS-002

   **Context.** ...

   **Decision.** ...

   **Alternatives rejected.** ...

   **Source.** ...

四个正文段落（背景、决策、被否决的替代方案、来源） SHOULD 出现在每条
决策记录中。

.. _ARC-RST-090:

待决问题
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: ARC-RST-001

待决问题使用 ``.. ndf-meta::`` 并设置 ``kind=question`` 和 ``:blocks:``
边：

.. code-block:: rst

   .. _Q-001:

   Debounce interval
   ==================

   .. ndf-meta::
      :kind: question
      :status: open
      :blocks: CTL-DEB-001
      :date: 2026-07-22

   Datasheet for the chosen buttons not yet available ...
