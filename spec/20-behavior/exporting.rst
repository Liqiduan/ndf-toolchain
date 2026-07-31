.. _EXP-000:

导出意图
========

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1
   :refines: CHR-000

``ndf export`` 命令将规范树序列化为 JSON，用于查询、RAG 索引和
仪表盘集成。

.. _EXP-001:

导出格式
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: EXP-000

导出命令 MUST 生成包含以下顶级键的 JSON 对象：

- ``config``——``NdfConfig`` 的 JSON 对象。
- ``clauses``——``Clause`` 对象数组，每个按 :ndf-ref:`ARC-DM-030`
  的所有字段序列化。
- ``edges``——来自 :ndf-ref:`ARC-DM-040` 的 ``Edge`` 对象数组。
- ``stats``——来自 :ndf-ref:`COV-000` 的统计摘要对象。

导出 MUST 是确定性的：对同一规范树运行相同命令 MUST 产生相同的
JSON 输出（除 ``file_path`` 字段可能因调用方式而为绝对或相对路径外）。

.. _EXP-002:

导出输出
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: stable
   :since: 0.1
   :refines: EXP-000

导出命令 MUST 默认写入 stdout。使用 ``--output`` 标志时，MUST 写入
指定文件路径。使用 ``--pretty`` 标志时，MUST 以缩进格式化 JSON。
