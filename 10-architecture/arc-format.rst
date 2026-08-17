.. _arc-fmt-001:

NDF 格式架构
============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: chr-000,chr-004

本条目定义 NDF 元素到格式基底的映射架构。遵循 :ref:`chr-004` 的
CLI 抽象原则，格式基底是实现细节，不暴露给用户和 agent。

.. _arc-fmt-010:

格式无关契约
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.3
   :refines: arc-fmt-001

CLI 工具链和 Skill 行为 MUST 仅依赖 :ref:`def-elem-001` ~
:ref:`def-elem-007` 定义的 7 个 NDF 元素的语义，不依赖任何
特定格式的语法细节。

格式适配器（:ref:`arc-fmt-030`）负责将格式特定的语法映射到
统一的内部数据模型（:ref:`q-012`）。如果未来添加新格式
适配器，CLI 接口和 Skill 行为 MUST NOT 变化。

.. _arc-fmt-020:

文档格式选型
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: arc-fmt-001

NDF 支持多种格式基底，选型依据 :ref:`d-0001`。当前已定义的格式：

- **RST**——reStructuredText，格式定义见 :ref:`def-rst-001`。
- **MyST**——MyST Markdown，格式定义见 :ref:`def-myst-001`。

未来可添加其他格式适配器（:ref:`arc-fmt-030`），
不影响 CLI 接口和 Skill 行为。

.. _arc-fmt-030:

格式适配器接口
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: arc-fmt-001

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

.. _arc-fmt-040:

RST 元素映射总览
----------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-010
   :since: 0.3

.. _arc-fmt-041:

RST 条目身份（E1）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-011
   :since: 0.3

.. _arc-fmt-042:

RST 条目元数据（E2）
~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-012
   :since: 0.3

.. _arc-fmt-043:

RST 交叉引用（E3）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-013
   :since: 0.3

.. _arc-fmt-044:

RST 规范性代码（E4）
~~~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-014
   :since: 0.3

.. _arc-fmt-045:

RST 追踪标记（E5）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-015
   :since: 0.3

.. _arc-fmt-046:

RST 设计依据（E6）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-016
   :since: 0.3

.. _arc-fmt-047:

RST 设计选项（E7）
~~~~~~~~~~~~~~~~~

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-017
   :since: 0.3

.. _arc-fmt-050:

RST 元数据字段定义
------------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-012
   :since: 0.3

.. _arc-fmt-060:

RST 条目解剖
------------

.. ndf-meta::
   :kind: def
   :level: must
   :layer: L2
   :status: superseded-by=def-rst-060
   :since: 0.3
