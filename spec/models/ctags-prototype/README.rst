.. _CTAGS-PROTO-001:

ctags 跳转原型实验
==================

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :derived-from: IDE-003

实验目标
--------

验证 NDF 规范树的条目 ID 交叉引用可以通过 ctags 产物在 VSCode 和
Vim 中实现跳转导航。本实验使用自洽的示例规范树，不依赖外部文件。

自洽示例规范树
--------------

``spec/`` 子目录包含一个最小的、自洽的 NDF 规范树，覆盖所有 7 个
NDF 元素（DEF-ELEM-001~007）和所有引用形式：

``spec/ndf.yaml``
   项目清单（TST、TD 前缀）。

``spec/forwarding.rst``
   包含 4 个条目（TST-000~003），覆盖：

   - E1 条目身份：``.. _TST-001:`` 等 4 个 target
   - E2 条目元数据：``.. ndf-meta::`` 含 refines、depends-on、
     couples-with 边字段
   - E3 交叉引用：``:ndf-ref:`TST-002``` 和 ``:ndf-ref:`TST-001```
   - E4 规范性代码：``:class: ndf-normative`` 的代码块
   - E5 追踪标记：``:tbd:`...```` 和 ``:dse:`...````
   - E6 设计依据：``.. rationale::`` 指令
   - E7 设计选项：``.. ndf-option::`` 指令

``spec/open-questions.rst``
   包含 1 个待决问题（TD-001），含 ``:blocks:`` 边字段和
   ``:ndf-ref:`TST-001```` 交叉引用。

实验方案
--------

编写 Python 脚本（``generate_tags.py``），直接解析 RST 文件中的
``.. _ID:`` 目标和 ``:ndf-ref:`ID```` 引用，生成 Universal CTags
格式的 tags 文件。不依赖 universal-ctags 工具本身。

运行方式::

    python spec/models/ctags-prototype/generate_tags.py \
        spec/models/ctags-prototype/spec \
        spec/models/ctags-prototype/spec/.tags

实验结果
--------

**生成产物**：``spec/.tags``，包含 5 个定义（``kind=d``）和 8 个
引用（``kind=r``）。

**自洽验证**——所有跳转场景：

=== ======== ============================== =====================================
编号 跳转方向                         引用形式
=== ======== ============================== =====================================
1    正向跳转 ``:ndf-ref:`TST-002```      → TST-002 定义（forwarding.rst）
2    跨文件跳转 ``:ndf-ref:`TST-001```    → TST-001 定义（open-questions.rst → forwarding.rst）
3    边字段跳转 ``refines: TST-000``      → TST-000 定义（TST-001 元数据中）
4    边字段跳转 ``depends-on: TST-001``   → TST-001 定义（TST-002 元数据中）
5    边字段跳转 ``blocks: TST-001``       → TST-001 定义（TD-001 元数据中）
6    DSE 跳转 ``:dse:`...→TST-003````     → TST-003 定义（E5 标记中）
7    选项耦合 ``couples-with: TST-003``   → TST-003 定义（E7 选项中）
=== ======== ============================== =====================================

**7 元素覆盖**：

=== ============ ========
编号 元素         覆盖
=== ============ ========
E1  条目身份     OK
E2  条目元数据   OK
E3  交叉引用     OK
E4  规范性代码   OK
E5  追踪标记     OK
E6  设计依据     OK
E7  设计选项     OK
=== ============ ========

**格式示例**：

- 定义条目::

    TST-001  forwarding.rst  /^.. _TST-001:$/;"  d  line:15  language:Rst

- 引用条目::

    TST-001  open-questions.rst  /^:ndf-ref:.*$/;"  r  line:14  language:Rst

VSCode 集成步骤
---------------

1. 安装 VSCode 扩展：``ctags`` 或 ``vscode-ctags``
2. 在项目根目录运行::

     python spec/models/ctags-prototype/generate_tags.py spec spec/.tags

3. 在 VSCode 设置中配置 ctags 路径和 tags 文件路径
4. 打开任意 ``.rst`` 文件，将光标放在 ``:ndf-ref:`ID```` 上，按 F12
   跳转到 ``.. _ID:`` 定义处

Vim 集成步骤
------------

1. 在项目根目录运行 ``generate_tags.py`` 生成 ``spec/.tags``
2. 在 Vim 中::

     :set tags=spec/.tags
     :tag TST-001          " 跳转到定义
     :ts TST-001           " 列出所有引用
     :cs find c TST-001    " cscope 风格查找（如已配置 cscope）

已知局限
--------

1. **引用条目的 pattern 不精确**——所有 ``:ndf-ref:`` 引用条目使用
   同一 pattern ``/^:ndf-ref:.*$/``，无法区分具体引用了哪个 ID。
   ctags 的 pattern 匹配是按行号 + 正则定位的，实际跳转时依赖行号
   而非 pattern 精确匹配，因此不影响功能，但不够优雅。

2. **需要手动运行**——每次修改规范树后需要重新运行脚本。未来可
   集成到 ``ndf check`` 或通过文件监视器自动运行。

3. **VSCode ctags 扩展成熟度**——ctags 扩展的跳转体验不如 LSP 原生
   实现（如 Esbonio），部分扩展可能不支持 ``kind=r`` 的反向查找。

结论
----

ctags 方案**可行**，满足 IDE-003 的基本需求（正向跳转 + 反向查找）。
实现成本低（~100 行 Python），无需 Sphinx 依赖，符合 CON-001。
自洽示例验证了所有 7 个 NDF 元素的跳转场景。

**D-0002 决策后的定位**：

D-0002 决定将 NDF 交叉引用角色从 ``:ndf-ref:`` 改为标准 ``:ref:``，
使 Esbonio 可原生提供 ``:ref:`` 的跳转/补全/反向查找。ctags 方案
降级为低依赖备选（Vim/无 IDE 场景）。

建议将 ``generate_tags.py`` 的逻辑整合到 ``ndf tags`` 命令
（:ref:`CLI-008`），作为 NDF 工具链的低依赖备选功能。
