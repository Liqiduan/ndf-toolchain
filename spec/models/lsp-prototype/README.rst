.. _LSP-PROTO-001:

Esbonio + Sphinx LSP 跳转原型实验
=================================

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :derived-from: IDE-004

实验目标
--------

验证通过 Esbonio（LSP）+ 最小 Sphinx 扩展，NDF 的 ``:ndf-ref:`ID````
交叉引用是否能在 VSCode 中实现 F12 跳转。

实验方案
--------

1. 编写最小 Sphinx 扩展（``ndf_sphinx_ext.py``），注册 NDF 的 3 个
   directive（``ndf-meta``、``ndf-option``、``rationale``）和 3 个
   role（``ndf-ref``、``tbd``、``dse``）。
2. 创建最小 Sphinx 项目（``conf.py`` + ``index.rst``），使用与
   ctags 原型相同的自洽示例。
3. 验证 Sphinx build 成功。
4. 在 VSCode 中安装 Esbonio 扩展，配置 Sphinx 项目路径。
5. 测试 F12 跳转。

文件清单
--------

``ndf_sphinx_ext.py``
   最小 Sphinx 扩展。注册 3 个 directive（渲染为 comment 节点，
   不影响输出）和 3 个 role（``:ndf-ref:`` 解析为 ``reference``
   节点，``:tbd:`` 和 ``:dse:`` 解析为 ``emphasis`` 节点）。

``conf.py``
   Sphinx 配置。加载 ``ndf_sphinx_ext``，通过 ``sys.path`` 引用
   本地扩展文件。

``index.rst``
   自洽示例文档，与 ctags 原型相同的 4 个条目 + 1 个待决问题，
   覆盖所有 7 个 NDF 元素。

VSCode 集成步骤
---------------

1. 安装 VSCode 扩展：

   - ``esbonio``（Swyddfa）—— RST Language Server
   - ``reStructuredText``（LeXtudio）—— 可选，提供语法高亮和预览

2. 在 VSCode 中打开本项目的根目录（``M:\projects\ndf``）。

3. 在 VSCode 设置中配置 Esbonio 的 Sphinx 项目路径::

     "esbonio.sphinx.confDir": "spec/models/lsp-prototype"

4. 打开 ``index.rst``，将光标放在 ``:ndf-ref:`TST-002```` 上，
   按 F12 测试跳转。

5. 反向查找：在 ``.. _TST-001:`` 上右键 → "Go to References"（Shift+F12）。

Vim 集成步骤
------------

Neovim 0.11+ ::

    vim.lsp.config('esbonio', {
      cmd = {'esbonio', 'server'},
      root_markers = {'conf.py'},
    })

然后::

    :lua vim.lsp.start({name='esbonio'})
    gd    " 跳转到定义
    gr    " 查找引用

实验结果
--------

**v1 实验（docutils role）**：**失败**。使用 ``roles.register_local_role()``
注册的 ``:ndf-ref:`` 产生 ``reference`` 节点，Esbonio 无法追踪，
编辑器内 F12 不跳转。

**v2 实验（Sphinx XRefRole）**：使用 ``app.add_crossref_type()``
注册 ``:ndf-ref:`` 为 Sphinx 交叉引用角色，产生 ``pending_xref``
节点。**仍然失败**——Esbonio 的 definition provider 硬编码只支持
``:ref:`` 和 ``:doc:``，不会解析其他类型的 ``pending_xref``。

**结论**：Esbonio 对 ``:ndf-ref:`` 的编辑器内跳转**不可行**，
无论用哪种注册方式。

**v1 失败原因**：

1. Esbonio 的 ``textDocument/definition`` provider 仅内置支持 ``:ref:``
   和 ``:doc:`` 角色。自定义 role 不在支持范围内。
2. Esbonio 的 LanguageFeature 扩展 API（用于注册自定义 definition
   provider）标注为 "Coming soon™"，尚未可用。
3. 预览中的跳转是 HTML 渲染结果（``<a href>`` 标签），不是 LSP
   能力——它与编辑器中的 F12 跳转是不同的机制。

**结论**：Esbonio 对 ``:ndf-ref:`` 的编辑器内跳转**不可用**。

**与 ctags 方案的对比**：

=== ============ ============================== ==============================
维度 ctags 方案   LSP (Esbonio) 方案
=== ============ ============================== ==============================
跳转方式     ctags 扩展读取 .tags 文件      LSP 原生 F12 / gd
实时性       需手动运行 generate_tags.py     文件保存后自动更新
反向查找     kind=r 条目（部分扩展不支持）   LSP textDocument/references
自动补全     不支持                         LSP textDocument/completion
诊断         不支持                         LSP publishDiagnostics
依赖         无                             Sphinx（违反 CON-001）
实现成本     ~100 行 Python                 ~100 行 Python 扩展 + Sphinx
=== ============ ============================== ==============================

已知局限
--------

1. **硬依赖 Sphinx**——Esbonio 的跳转能力完全依赖 Sphinx build 的
   输出（SQLite 数据库）。没有 Sphinx = 没有 LSP 跳转。这违反
   :ndf-ref:`CON-001`。

2. **:ndf-ref: 的 Go to Definition 不开箱即用**——Esbonio 当前仅
   内置 ``:ref:`` 和 ``:doc:`` 的 definition provider。自定义 role
   的跳转需要 Esbonio 的 LanguageFeature 扩展 API（尚未稳定）。

3. **Sphinx build 开销**——每次修改后 Esbonio 需要重新运行 Sphinx
   build 来更新数据库，对于大型规范树可能有延迟。

结论
----

Esbonio + Sphinx 扩展方案**编辑器内跳转不可用**：

1. **违反 CON-001**——Sphinx 是硬依赖，NDF 工具链明确禁止
   Sphinx 依赖。
2. **自定义 role 跳转不支持**——Esbonio 仅支持 ``:ref:`` 和 ``:doc:``
   的 Go to Definition，``:ndf-ref:`` 不在支持范围内。
3. **预览跳转 ≠ 编辑器跳转**——预览中的可点击链接是 HTML 渲染，
   不等同于 LSP 的 ``textDocument/definition`` 能力。

**两种原型的实际评估**：

=== ============ ============================== ==============================
维度 ctags 方案   LSP (Esbonio) 方案
=== ============ ============================== ==============================
编辑器内 F12    部分支持（需 ctags 扩展）       **不支持** ``:ndf-ref:``
预览跳转       不适用                          支持（HTML 渲染）
实时性         需手动运行脚本                   保存后自动更新
反向查找       kind=r 条目（部分扩展不支持）   **不支持** ``:ndf-ref:``
自动补全       不支持                           **不支持** ``:ndf-ref:``
Sphinx 依赖    无                               是（违反 CON-001）
=== ============ ============================== ==============================

**D-0002 决策后的更新**：

D-0002 决定将 NDF 交叉引用角色从 ``:ndf-ref:`` 改为标准 ``:ref:``。
此决策使 Esbonio 方案重新可行：

- ``:ref:`` 是 Esbonio 原生支持的角色，F12 跳转开箱即用
- ``:ref:`` 的自动补全和反向查找也由 Esbonio 原生提供
- Sphinx 依赖仅用于 IDE 集成，``ndf check`` 核心工具链仍用 docutils

**推荐路径**（D-0002 后）：

- **IDE 集成**：Esbonio + Sphinx，利用 ``:ref:`` 原生跳转/补全/反向查找
- **核心工具链**：docutils + 自定义 ``:ref:`` role 注册，``ndf check``
  不依赖 Sphinx
- **ctags 方案**：降级为低依赖备选（Vim/无 IDE 场景）
- **ndf-lsp 方案**：不再需要自建 LSP 服务器处理基础跳转，
  未来可考虑为 NDF 特有功能（如边字段引用、``:tbd:`` 跳转）提供增强
