.. _CHK-000:

检查意图
========

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1
   :refines: CHR-000

``ndf check`` 命令依据 NDF 格式规则验证规范树。发现错误时返回非零
退出码，规范无问题时返回零退出码。

.. _CHK-001:

重复 ID 检测
------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CHK-000

检查器 MUST 检测重复的条目 ID。条目 ID 是文档树中 ``target`` 节点的
名称。如果两个或多个 ``target`` 节点共享相同名称，检查器 MUST 对每个
重复项报告错误，包括文件路径和行号。

.. _CHK-002:

悬空交叉引用检测
----------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CHK-000

检查器 MUST 检测悬空的交叉引用。交叉引用（``:ndf-ref:`` 角色或
``.. ndf-meta::`` 边字段）如果其目标 ID 不作为规范树中任何 ``.rst``
文件的 ``target`` 节点存在，则为悬空。检查器 MUST 对每个悬空引用报告
错误，包括源文件、行号和目标 ID。

.. _CHK-003:

规范性关键词纪律
----------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CHK-000

检查器 MUST 执行 RFC 2119 关键词纪律：

- ``level=must`` 或 ``level=should`` 的 ``req`` 类型条目 MUST 在其
  正文中包含至少一个规范性关键词（MUST、MUST NOT、SHOULD、
  SHOULD NOT、MAY）。如果未找到，检查器 MUST 报告警告。
- ``info`` 类型条目 MUST NOT 包含规范性关键词。如果发现任何
  规范性关键词，检查器 MUST 报告警告。
- ``.. rationale::`` 指令内的规范性关键词 MUST NOT 被标记——依据
  是明确的非规范性内容。

.. _CHK-004:

层级一致性
----------

.. ndf-meta::
   :kind: req
   :level: should
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CHK-000

检查器 SHOULD 标记层级不一致：

- 带有 ``refines=X`` 的条目，其中 X 的层级编号更高（例如，L2 条目
  精化 L1 条目是正确的；L1 条目精化 L2 条目是可疑的）。
- ``req`` 类型条目带有 ``layer=L0``（L0 仅用于意图；``req`` 条目
  应为 L1+）。

这些是警告，不是错误——规范仍然有效，但结构可能需要审查。

.. _CHK-005:

必需元数据字段
--------------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: CHK-000

检查器 MUST 验证每个 ``.. ndf-meta::`` 指令包含必需字段：``kind``、
``level``、``layer``、``status``、``since``。如果缺少任何必需字段，
检查器 MUST 报告错误。

检查器 MUST 验证 ``kind`` 值来自允许集合（:ndf-ref:`ARC-RST-021`），
``level`` 值来自 ``must|should|may|tbd``，``layer`` 值来自
``ndf.yaml`` 中定义的层级，``status`` 来自
``draft|stable|deprecated|superseded-by=ID``。
