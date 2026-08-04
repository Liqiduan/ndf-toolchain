.. _ARC-DM-001:

NDF 数据模型
============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: CHR-000,ARC-FMT-001

本条目定义 NDF 工具链操作的内部数据模型。所有结构均为格式无关——
格式适配器（:ndf-ref:`ARC-FMT-030`）负责将格式特定的 AST 节点映射
到这些数据结构。

.. _ARC-DM-010:

NdfConfig
---------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :refines: ARC-DM-001

``NdfConfig`` 存储项目信息和:ref:`ARC-CUST-001`定义的用户扩展。MUST 包含：

.. code-block:: python
   :class: ndf-normative

   @dataclass
   class NdfConfig:
       project: str
       format: str
       id_prefixes: dict[str, str]
       layers: dict[str, str]
       kinds: dict[str, str]
       edge_types: dict[str, str]
       marker_types: dict[str, str]
       rules: dict

``format`` 文档格式（:ndf-ref:`ARC-FMT-020`）

核心集值（kind 的 ``req``/``def``/``info``、edge 的 ``refines``/``depends-on``、
marker 的 ``tbd``/``dse``）由工具链隐式提供，不存储在 ``NdfConfig`` 中。
``NdfConfig`` 仅记录项目自定义的值（:ndf-ref:`ARC-CUST-010`）。

.. _ARC-DM-020:

ClauseMeta
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-DM-001

``ClauseMeta`` 数据结构从条目元数据（:ndf-ref:`DEF-ELEM-002`）中提取。
MUST 包含：

.. code-block:: python
   :class: ndf-normative

   @dataclass
   class ClauseMeta:
       kind: str
       level: str
       layer: str
       status: str
       since: str
       refines: list[str] = field(default_factory=list)
       depends_on: list[str] = field(default_factory=list)
       conflicts_with: list[str] = field(default_factory=list)
       verifies: list[str] = field(default_factory=list)
       derived_from: list[str] = field(default_factory=list)
       couples_with: list[str] = field(default_factory=list)
       blocks: list[str] = field(default_factory=list)
       affects: list[str] = field(default_factory=list)
       origin: str | None = None
       origin_status: str | None = None
       model: str | None = None
       date: str | None = None

.. _ARC-DM-030:

Clause
------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-DM-001

``Clause`` 数据结构是主要的解析单元。MUST 包含：

.. code-block:: python
   :class: ndf-normative

   @dataclass
   class Clause:
       id: str
       heading: str
       meta: ClauseMeta
       body: str
       file_path: Path
       line_number: int
       cross_refs: list[CrossRef]
       tbd_markers: list[TbdMarker]
       dse_markers: list[DseMarker]
       normative_code_blocks: list[CodeBlock]
       option: OptionSpec | None = None

   @dataclass
   class CrossRef:
       target_id: str
       display_text: str | None
       line_number: int

   @dataclass
   class TbdMarker:
       description: str
       line_number: int

   @dataclass
   class DseMarker:
       description: str
       line_number: int

   @dataclass
   class CodeBlock:
       language: str
       is_normative: bool
       content: str
       line_number: int

   @dataclass
   class OptionSpec:
       default: str | None
       explore: list[str] | None
       unit: str | None

.. _ARC-DM-040:

Spec
----

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: draft
   :since: 0.3
   :refines: ARC-DM-001

``Spec`` 数据结构是完整加载的规范树。MUST 包含：

.. code-block:: python
   :class: ndf-normative

   @dataclass
   class Spec:
       config: NdfConfig
       root: Path
       clauses: dict[str, Clause]
       files: list[Path]

       def by_kind(self, kind: str) -> list[Clause]: ...
       def by_layer(self, layer: str) -> list[Clause]: ...
       def edges(self) -> list[Edge]: ...
       def backlinks(self, clause_id: str) -> list[Edge]: ...

   @dataclass
   class Edge:
       source: str
       target: str
       edge_type: str
       source_file: Path
       source_line: int
