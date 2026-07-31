.. _IDE-000:

IDE 集成意图
============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: draft
   :since: 0.3
   :refines: CHR-000

NDF 工具链 MUST 生成就 IDE 可消费的导航产物，使规范树中的条目 ID
和交叉引用可在编辑器中直接跳转。规范树是活的文档，不是静态文件——
编辑者必须能从引用跳到定义、从定义查到引用者，否则交叉引用的
价值仅停留在检查层面。

.. _IDE-001:

跨引用跳转
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: IDE-000

NDF 工具链 MUST 支持以下跳转操作：

- **正向跳转**——从 ``:ndf-ref:`ID```` 或 ``.. ndf-meta::`` 边字段中的
  条目 ID，跳转到对应 ``.. _ID:`` 定义的位置（文件 + 行号）。
- **反向查找**——从 ``.. _ID:`` 定义处，查找所有引用该 ID 的
  ``:ndf-ref:`` 角色和边字段。
- **目标端点**——跳转的目标 MUST 是条目 ID 的定义位置（``.. _ID:``
  target 节点），MUST NOT 是文件级别的粗粒度定位。

.. _IDE-002:

IDE 支持
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: IDE-000

NDF 工具链 MUST 支持以下 IDE 的导航集成：

- **VSCode**——通过扩展或通用协议（如 LSP、ctags）提供跳转。
- **Vim / Neovim**——通过 ctags 或 LSP 提供跳转。

两者 MUST NOT 依赖 Sphinx——遵循 :ndf-ref:`CON-001`。

MUST NOT 依赖特定 IDE 的专有扩展作为唯一导航方式——NDF 的导航
产物 MUST 基于开放协议或标准格式，使任何支持该协议的编辑器均可
使用。

.. _IDE-003:

ctags 产物
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: IDE-000

NDF 工具链 MUST 支持生成 ctags 格式的产物，覆盖所有条目 ID 和
交叉引用。ctags 是 VSCode 和 Vim 均原生支持的最低成本导航方案。

产物 MUST 包含以下条目：

- **定义**——每个 ``.. _ID:`` target 节点生成一个定义条目，``kind``
  为 ``d``（定义），``scope`` 为所在文件路径。
- **引用**——每个 ``:ndf-ref:`ID```` 角色生成一个引用条目，``kind``
  为 ``r``（引用），``scope`` 为所在条目 ID。

产物 MUST 使用 ``--extras=+r`` 扩展格式，使 ``:ndf-ref:`` 角色同时
作为引用条目被索引，支持反向查找（Vim 的 ``:ts`` / ``:cs find c``，
VSCode 的 Find All References）。

默认输出到 ``spec/.tags``（规范根目录下）。使用 ``--output`` 标志时，
MUST 写入指定路径。

.. _IDE-004:

LSP 支持
--------

.. ndf-meta::
   :kind: req
   :level: should
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: IDE-000

NDF 工具链 SHOULD 提供 Language Server Protocol (LSP) 实现，支持
以下能力：

- ``textDocument/definition``——正向跳转（:ndf-ref:`IDE-001`）。
- ``textDocument/references``——反向查找（:ndf-ref:`IDE-001`）。
- ``textDocument/completion``——输入 ``:ndf-ref:` `` 时，补全已有条目
  ID。
- ``textDocument/publishDiagnostics``——实时报告 :ndf-ref:`CHK-000`
  的检查结果。

LSP 服务器 MUST NOT 依赖 Sphinx（:ndf-ref:`CON-001`）。MUST 基于
docutils 解析和 :ndf-ref:`ARC-DM-040` 的 ``Spec`` 数据结构。

此条目为 ``should`` 级别——ctags 产物（:ndf-ref:`IDE-003`）满足
基本跳转需求，LSP 是增强体验而非必需。
