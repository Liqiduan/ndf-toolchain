.. _CLI-000:

CLI 意图
========

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1
   :refines: CHR-000

``ndf`` CLI 工具提供 NDF 工具链的主要接口。它是一个通过
``pip install -e .`` 安装的 Python 包，提供 ``ndf`` 控制台入口点。

.. _CLI-001:

全局选项
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CLI-000

所有子命令 MUST 接受 ``--spec-root`` 选项，覆盖默认的规范根目录。
默认为当前工作目录下的 ``./spec``。

所有子命令 MUST 接受 ``--verbose`` / ``-v`` 标志，增加输出详细程度。

.. _CLI-002:

ndf check
---------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CLI-000

用法::

   ndf check [--spec-root PATH] [--verbose]

对规范树运行所有检查（:ndf-ref:`CHK-000`）。无错误时退出码 0，
发现错误时退出码 1，无法加载规范树时退出码 2。

.. _CLI-003:

ndf new-id
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CLI-000

用法::

   ndf new-id PREFIX [--spec-root PATH]

为给定前缀发出新的条目 ID（:ndf-ref:`IDM-001`）。前缀 MUST 在
``ndf.yaml`` 中声明。将新 ID 打印到 stdout。

.. _CLI-004:

ndf trace
---------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CLI-000

用法::

   ndf trace CLAUSE_ID [--spec-root PATH]

打印给定条目的精化/依赖子树（:ndf-ref:`TRC-001`）。条目 ID 未找到
时退出码 1。

.. _CLI-005:

ndf coverage
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CLI-000

用法::

   ndf coverage [--spec-root PATH] [--json]

打印覆盖率报告（:ndf-ref:`COV-000`）。使用 ``--json`` 时，以 JSON
对象输出报告。

.. _CLI-006:

ndf export
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CLI-000

用法::

   ndf export [--spec-root PATH] [--output FILE] [--pretty]

将规范树导出为 JSON（:ndf-ref:`EXP-001`）。
