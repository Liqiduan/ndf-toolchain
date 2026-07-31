.. _COV-000:

覆盖率意图
==========

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1
   :refines: CHR-000

``ndf coverage`` 命令报告规范的不完整性前沿：哪些 L1 must 条目已验证、
还剩多少 TBD、存在哪些待决问题。

.. _COV-001:

验证覆盖率
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: COV-000

覆盖率命令 MUST 报告：

- L1 ``must`` 级别条目总数。
- 已验证数（至少有一个来自 ``verif`` 类型条目的 ``verifies`` 边）。
- 未验证数（无 ``verifies`` 边）。
- 未验证条目 ID 列表。

.. _COV-002:

TBD 和 DSE 统计
----------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: COV-000

覆盖率命令 MUST 报告：

- 规范中 ``:tbd:`` 标记总数，按条目分组。
- 规范中 ``:dse:`` 标记总数，按条目分组。
- ``level=tbd`` 的 ``option`` 类型条目总数（开放的设计空间参数）。

.. _COV-003:

待决问题和冲突
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: COV-000

覆盖率命令 MUST 报告：

- ``status=open`` 的 ``question`` 类型条目总数。
- 规范中 ``conflicts-with`` 边总数。
- 对每个待决问题，其阻塞的条目（通过 ``:blocks:``）。

.. _COV-004:

覆盖率输出格式
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L2
   :status: stable
   :since: 0.1
   :refines: COV-000

输出示例::

   L1 must-clauses: 6   verified: 5   unverified: 1 (CTL-DEB-001)
   TBD holes: 1 (CTL-DEB-001)   open questions: 1 (Q-001)   conflicts: 0
