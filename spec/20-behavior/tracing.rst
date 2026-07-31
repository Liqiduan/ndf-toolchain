.. _TRC-000:

追踪意图
========

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1
   :refines: CHR-000

``ndf trace`` 命令打印给定条目的精化/依赖子树，展示该行为的"程序
序列"。

.. _TRC-001:

追踪输出格式
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: TRC-000

给定条目 ID，命令 MUST：

1. 以指定条目为根。
2. 递归查找所有具有 ``refines`` 边指向树中已有条目的条目。
3. 对每个条目，同时显示 ``verifies`` 边（验证该条目的验收准则）。
4. 使用缩进打印树，显示条目 ID、层级、状态和任何标注（TBD 计数、
   被阻塞、验证状态）。

输出示例::

   CHR-000 (L0 intent)
   ├── CTL-SS-001 (L1) ── verified by VER-CTL-001
   ├── CTL-RST-001 (L1) ── verified by VER-CTL-001
   ├── CTL-DEB-001 (L1, draft, 1 TBD, blocked by Q-001)   ⚠ unverified
   └── CNT-001 (L1) ── verified by VER-CTL-001, VER-CNT-002
       ├── CNT-TCK-010 (L2)
       └── CNT-BCD-010 (L2) ── verified by VER-CNT-002

.. _TRC-002:

追踪边类型
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: TRC-000

追踪 MUST 在树中跟随以下边类型：

- ``refines``——主要的树构建边。精化另一条目的条目是树中的子节点。
- ``verifies``——作为被验证条目上的标注显示，而非树子节点。

追踪 MUST NOT 将 ``depends-on`` 或 ``conflicts-with`` 边跟随进树中——
这些仅作为标注报告。
