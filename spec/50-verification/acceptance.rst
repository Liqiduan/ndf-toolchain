.. _VER-001:

解析验收准则
============

.. ndf-meta::
   :kind: verif
   :level: must
   :layer: L3
   :status: draft
   :since: 0.1
   :verifies: PARS-001,PARS-010,PARS-020,PARS-030

给定 NDF 工具链自身的规范树（本 ``spec/`` 目录），解析器 MUST 成功
提取所有条目、其元数据、交叉引用和标记，无错误。

.. _VER-002:

检查验收准则
============

.. ndf-meta::
   :kind: verif
   :level: must
   :layer: L3
   :status: draft
   :since: 0.1
   :verifies: CHK-001,CHK-002,CHK-003,CHK-005

对含有已知错误（重复 ID、悬空引用、缺失元数据、关键词违规）的规范树
运行 ``ndf check`` MUST 报告所有错误并以退出码 1 退出。对干净的规范
树运行 MUST 以退出码 0 退出。

.. _VER-003:

追踪验收准则
============

.. ndf-meta::
   :kind: verif
   :level: must
   :layer: L3
   :status: draft
   :since: 0.1
   :verifies: TRC-001

对本规范树运行 ``ndf trace CHR-000`` MUST 生成一棵树，显示所有精化
``CHR-000`` 的条目，及其层级、状态和验证标注。

.. _VER-004:

覆盖率验收准则
==============

.. ndf-meta::
   :kind: verif
   :level: must
   :layer: L3
   :status: draft
   :since: 0.1
   :verifies: COV-001,COV-002,COV-003

对本规范树运行 ``ndf coverage`` MUST 报告正确的 L1 must 条目计数、
已验证/未验证条目、TBD 标记和待决问题。
