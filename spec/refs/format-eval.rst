.. _REF-FE-001:

格式选型评估报告
================

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :derived-from: CHR-004

本报告基于 :ndf-ref:`DEF-ELEM-001` ~ :ndf-ref:`DEF-ELEM-007` 的 7 个
NDF 元素，对 Markdown 和 RST 两种格式基底进行评估，覆盖三个维度：
语法亲和度、使用负担、实现难度。本报告为决策支撑材料，结论见
:ndf-ref:`D-0001`。

.. _REF-FE-010:

元素对照表
----------

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: REF-FE-001

=== ============ ============================== ============================== ========== ==========
编号 元素        Markdown 表达                  RST 表达                       MD 亲和度  RST 亲和度
=== ============ ============================== ============================== ========== ==========
E1  条目身份    ``## Title {#ID}``             ``.. _ID:`` + 节标题           需扩展     原生
E2  条目元数据  ``<!-- ndf: kind=... -->``     ``.. ndf-meta::`` + field list 需 hack    自定义指令
E3  交叉引用    ``[[ID]]`` / ``[[ID\|text]]``  ``:ndf-ref:`ID``              需扩展     自定义角色
E4  规范性代码  `` ```python ndf:normative ``  ``.. code-block::`` + :class:  原生       原生
E5  追踪标记    ``⟨TBD: ...⟩`` / ``⟨DSE: ...⟩`` ``:tbd:`...`` / ``:dse:`...`` 需 hack    自定义角色
E6  设计依据    ``> rationale: ...``           ``.. rationale::``             需 hack    自定义指令
E7  设计选项    ``<!-- ndf: default=... -->``  ``.. ndf-option::`` + field list 需 hack  自定义指令
=== ============ ============================== ============================== ========== ==========

**亲和度定义**：

- **原生**：该格式的标准语法即可表达，无需任何扩展。
- **需扩展**：需要公认扩展（如 Pandoc 属性、wiki-links 插件），但不需要
  hack。
- **需 hack**：需要借用非设计用途的语法（如 HTML 注释承载元数据、
  Unicode 尖括号做定界符）。
- **自定义指令/角色**：RST 的标准扩展机制——注册新的 directive 或 role，
  不修改解析器核心，这是 RST 设计的扩展方式。

**统计**：

- Markdown：1 原生、3 需扩展、3 需 hack
- RST：2 原生、5 自定义指令/角色（标准扩展点）

.. _REF-FE-020:

使用负担对比
------------

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: REF-FE-001

=== ============ ============ ===========
编号 元素        MD 使用负担  RST 使用负担
=== ============ ============ ===========
E1  条目身份    低           低
E2  条目元数据  低           低
E3  交叉引用    低           低
E4  规范性代码  低           低
E5  追踪标记    中           中
E6  设计依据    低           低
E7  设计选项    低           低
=== ============ ============ ===========

**关键差异**：

- Markdown 的 E2/E7 使用 HTML 注释，渲染时不可见，负担看似低——但
  编辑时需要手动维护 ``<!-- ndf: key=value key=value ... -->`` 的
  一行式 key=value 语法，无结构化提示，易出错。
- RST 的 E2/E7 使用 directive + field list，每个字段独占一行，有
  结构化提示，编辑体验更好。
- E5 是两者共同的负担点——内联标记在正文中可见，打断阅读节奏。
  Markdown 用 Unicode 尖括号 ``⟨⟩``，RST 用角色语法 ``:tbd:`...```)。
  RST 的角色语法与 ``:ref:``、``:code:`` 等原生角色视觉一致，
  Markdown 的尖括号则与正文风格不统一。

.. _REF-FE-030:

实现难度对比
------------

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: REF-FE-001

=== ============ ========================== ========================== ==========================
编号 元素        markdown-it-py             docutils                   mistune
=== ============ ========================== ========================== ==========================
E1  条目身份    attrs_plugin + 后处理       直接：target + section     无锚点支持，需 regex
E2  条目元数据  regex 后处理 HTML 注释      直接：自定义 directive     regex 后处理
E3  交叉引用    自定义插件或 regex          直接：自定义 role          自定义插件或 regex
E4  规范性代码  fence token + 后处理        直接：code-block + class   代码块 token + 后处理
E5  追踪标记    regex 扫描 inline token     直接：自定义 role          regex 扫描
E6  设计依据    blockquote + regex 检测前缀 直接：自定义 directive     同 markdown-it-py
E7  设计选项    regex 后处理 HTML 注释      直接：自定义 directive     regex 后处理
=== ============ ========================== ========================== ==========================

**实现架构差异**：

- **docutils**：所有 7 个元素通过标准扩展点（directive/role）在 AST 中
  直接获取类型化节点，行号自动携带。**纯净 AST 架构**。
- **markdown-it-py**：E1/E4/E6 可部分从 token stream 获取，但 E2/E3/E5/E7
  需 regex 后处理。**混合架构**（AST + regex），内联元素行号不精确。
- **mistune**：5/7 元素需 regex 后处理，扩展 API 最弱，行号追踪不完整。
  **regex 为主架构**。

**代码量估计**：

- docutils：**小**——注册 3 个 directive + 3 个 role + doctree 遍历
- markdown-it-py：**中**——基础解析 + attrs_plugin + regex 后处理层
- mistune：**大**——每个元素需 regex 或深度自定义插件

.. _REF-FE-040:

最小片段对比
------------

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: REF-FE-001

同一个 NDF 条目（以太网交换机帧准入规则，包含所有 E1~E7）在两种格式下
的完整表达：

**Markdown 版本**：

.. code-block:: markdown

   ## Frame Admission Control {#FWD-ADM-001}

   <!-- ndf: kind=req level=must layer=L1 status=stable since=0.3 refines=CHR-000 -->

   The forwarding pipeline MUST discard any frame that fails the FCS check
   performed at [[ING-FCS-002 | ingress FCS validation]] before the frame
   enters the shared buffer pool.

   For frames that pass FCS validation, the admission controller MUST apply
   the following decision logic:

   ```python ndf:normative
   def admit_frame(frame, buffer_depth):
       if not frame.fcs_valid:
           return DropReason.FCS_INVALID
       if buffer_usage() >= buffer_depth:
           return DropReason.BUFFER_EXHAUSTED
       return Admit()
   ```

   ⟨TBD: debounce interval for FCS-failure burst suppression, see Q-001⟩

   When the buffer nears capacity, the admission controller MUST apply
   backpressure. ⟨DSE: backpressure_threshold default=0.75 range=0.5..0.9 → PRM-BUF-003⟩

   > rationale: FCS-invalid frames must not consume pipeline credits; doing so
   > would allow a single misbehaving link to starve legitimate traffic across
   > all egress ports.

   <!-- ndf: default=64 explore=32,48,64,96,128 unit=entries couples-with=PRM-SMT-001 -->

**RST 版本**：

.. code-block:: rst

   .. _FWD-ADM-001:

   Frame Admission Control
   =======================

   .. ndf-meta::
      :kind: req
      :level: must
      :layer: L1
      :status: stable
      :since: 0.3
      :refines: CHR-000

   The forwarding pipeline MUST discard any frame that fails the FCS check
   performed at :ndf-ref:`ingress FCS validation <ING-FCS-002>` before the
   frame enters the shared buffer pool.

   For frames that pass FCS validation, the admission controller MUST apply
   the following decision logic:

   .. code-block:: python
      :class: ndf-normative

      def admit_frame(frame, buffer_depth):
          if not frame.fcs_valid:
              return DropReason.FCS_INVALID
          if buffer_usage() >= buffer_depth:
              return DropReason.BUFFER_EXHAUSTED
          return Admit()

   :tbd:`debounce interval for FCS-failure burst suppression, see Q-001`

   When the buffer nears capacity, the admission controller MUST apply
   backpressure. :dse:`backpressure_threshold default=0.75 range=0.5..0.9 → PRM-BUF-003`

   .. rationale::

      FCS-invalid frames must not consume pipeline credits; doing so
      would allow a single misbehaving link to starve legitimate traffic across
      all egress ports.

   .. ndf-option::
      :default: 64
      :explore: 32,48,64,96,128
      :unit: entries
      :couples-with: PRM-SMT-001

**直观对比**：

- Markdown 版本更紧凑（行数更少），但 E2/E7 的 HTML 注释是一行式
  key=value，无结构化提示，编辑易出错。
- RST 版本更结构化（每个字段独占一行），但行数更多。
- Markdown 的 E5 使用 Unicode 尖括号 ``⟨⟩``，与正文风格不统一；
  RST 的 E5 使用角色语法 ``:tbd:`...```)，与 ``:ndf-ref:` 一致。
- Markdown 的 E6 使用 blockquote + 前缀，语义模糊（blockquote 本意
  是引用他人文本）；RST 的 E6 使用专用 directive，语义明确。

.. _REF-FE-050:

综合评分
--------

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: REF-FE-001

=== ============ ===================== ===================== =====================
维度 权重        Markdown              RST                   说明
=== ============ ===================== ===================== =====================
亲和度 40%       ★★☆☆☆（3 需 hack）  ★★★★★（全部标准扩展） RST 的 directive/role
                                                               是 NDF 的精确映射
使用负担 30%     ★★★★☆（6 低 1 中）  ★★★★☆（6 低 1 中）   两者相近；RST 的
                                                               结构化字段编辑体验
                                                               更好
实现难度 30%     ★★☆☆☆（混合架构）   ★★★★★（纯净 AST）    docutils 无需 regex，
                                                               代码量最小
=== ============ ===================== ===================== =====================
加权总分          2.6 / 5              4.7 / 5

**结论**：RST + docutils 在三个维度上均优于 Markdown + markdown-it-py。
核心优势是 RST 的 directive/role 机制与 NDF 的 7 个元素精确对应——
每个元素都有正式的语法表达，无需 regex 后处理，实现纯净 AST 架构。
Markdown 的 HTML 注释 hack 和非标准语法导致混合解析器架构，增加
实现复杂度和维护负担。

该评估确认了 :ndf-ref:`D-0001` 的决策方向，但将其从"唯一格式基底"
调整为"当前首选格式基底"——CLI 抽象层（:ndf-ref:`CHR-004`）使得
未来可以添加 Markdown 适配器，不影响 CLI 接口和 Skill 行为。
