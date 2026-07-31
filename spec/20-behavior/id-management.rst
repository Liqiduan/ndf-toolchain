.. _IDM-000:

ID 管理意图
============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1
   :refines: CHR-000

``ndf new-id`` 命令从 ``ndf.yaml`` 中声明的前缀发出无碰撞的条目 ID。

.. _IDM-001:

ID 发出
-------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: IDM-000

给定前缀（如 ``FWD-ADM``），命令 MUST：

1. 扫描规范树中所有匹配前缀模式 ``{PREFIX}-{NUMBER}`` 的现有条目 ID。
2. 找到匹配 ID 中的最大数字后缀。
3. 发出下一个 ID：``{PREFIX}-{max+1:03d}``（零填充到 3 位，如果现有
   ID 使用更多位数则使用更多）。

如果前缀未在 ``ndf.yaml`` ``id-prefixes`` 中声明，命令 MUST 拒绝发出
ID。如果发出的 ID 会与现有 ID 碰撞，命令 MUST 拒绝发出。

.. _IDM-002:

ID 格式
-------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: IDM-000

条目 ID MUST 匹配模式 ``{PREFIX}-{AREA}-{NUMBER}``，其中：

- ``PREFIX`` 是来自 ``id-prefixes`` 的短大写标识符。
- ``AREA`` 是可选的子区域标识符（大写，连字符分隔）。
- ``NUMBER`` 是零填充的十进制数。

例如：``FWD-ADM-001``、``CHR-000``、``D-0042``、``Q-001``。

决策记录前缀 ``D`` 和问题前缀 ``Q`` 使用简化格式：
``{PREFIX}-{NUMBER}``（无区域段）。
