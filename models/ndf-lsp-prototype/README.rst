.. _ndf-lsp-proto-001:

NDF LSP 原型实验
================

.. ndf-meta::
   :kind: info
   :level: must
   :layer: L2
   :status: stable
   :since: 0.3
   :derived-from: ide-004

实验目标
--------

验证基于 pygls + docutils 的自建 LSP 服务器，能否在 VSCode 中实现
``:ndf-ref:`ID```` 的 F12 跳转、反向查找和 ID 补全。

架构
----

::

    ┌─────────────┐   LSP (stdio)   ┌──────────────────┐
    │  VSCode /    │ ◄─────────────►│  ndf_lsp.py      │
    │  Neovim      │                │  (pygls + docutils)│
    │              │                │                   │
    │  F12 → definition             │  SpecIndex:       │
    │  补全 → completion            │  解析 RST → 索引   │
    │  诊断 → diagnostics           │  查找 → 返回位置   │
    └─────────────┘                └──────────────────┘

**不依赖 Sphinx**。使用 docutils 解析 RST 文件，构建 SpecIndex
数据结构，通过 LSP 协议提供导航能力。

LSP 能力
--------

``textDocument/definition``
   正向跳转——光标在 ``:ndf-ref:`ID```` 或 ``.. _ID:`` 上，F12 跳转
   到定义位置。

``textDocument/references``
   反向查找——光标在 ``.. _ID:`` 上，Shift+F12 列出所有
   ``:ndf-ref:`ID```` 和元数据边字段引用。

``textDocument/completion``
   ID 补全——输入 ``:ndf-ref:` `` 后，自动列出所有已有条目 ID。
   Directive 补全——输入 ``.. ndf-`` 后，提示 ``.. ndf-meta::``、
   ``.. ndf-option::``、``.. rationale::``。
   Role 补全——输入 ``:ndf-`` 后，提示 ``:ndf-ref:``、``:tbd:``、
   ``:dse:``。
   字段补全——在 ``.. ndf-meta::`` 或 ``.. ndf-option::`` 内，
   输入 ``:`` 后提示字段名（kind、level、refines 等）。

实现文件
--------

``ndf_lsp.py``
   LSP 服务器主文件。SpecIndex 类负责解析 RST 文件并构建索引，
   pygls 提供 LSP 协议通信。

VSCode 集成步骤
---------------

**方式 A：配置式（无需写扩展）**

1. 安装依赖::

     pip install pygls lsprotocol

2. 在 VSCode 设置中添加::

     "esbonio.server.enabled": false

3. 使用 VSCode 的 "LSP Client" 扩展（如 ``vscode-lsp-client``）或
   手动配置 LSP 启动命令。

**方式 B：VSCode 扩展（推荐）**

创建一个最小 VSCode 扩展，启动 ``ndf_lsp.py`` 作为子进程：

1. 创建扩展目录::

     mkdir -p ~/.vscode/extensions/ndf-lsp

2. 创建 ``package.json``::

     {
       "name": "ndf-lsp",
       "displayName": "NDF Language Server",
       "version": "0.1.0",
       "engines": {"vscode": "^1.75.0"},
       "categories": ["Programming Languages"],
       "activationEvents": ["onLanguage:restructuredtext"],
       "main": "./extension.js",
       "contributes": {
         "languages": [{
           "id": "restructuredtext",
           "extensions": [".rst"]
         }]
       }
     }

3. 创建 ``extension.js``::

     const { LanguageClient, TransportKind } = require('vscode-languageclient/node');
     const path = require('path');

     function activate(context) {
       const serverPath = path.join('<NDF项目路径>',
         'spec', 'models', 'ndf-lsp-prototype', 'ndf_lsp.py');
       const specRoot = path.join('<NDF项目路径>',
         'spec', 'models', 'ctags-prototype', 'spec');

       const serverOptions = {
         run: {
           command: 'python',
           args: [serverPath, specRoot],
           transport: TransportKind.stdio
         },
         debug: {
           command: 'python',
           args: [serverPath, specRoot],
           transport: TransportKind.stdio
         }
       };

       const clientOptions = {
         documentSelector: [{ scheme: 'file', language: 'restructuredtext' }]
       };

       const client = new LanguageClient(
         'ndfLsp', 'NDF Language Server', serverOptions, clientOptions
       );
       context.subscriptions.push(client.start());
     }

     function deactivate() {}

     module.exports = { activate, deactivate };

4. 重启 VSCode，打开 ``.rst`` 文件，F12 测试跳转。

Vim 集成步骤
------------

Neovim 0.11+ ::

    vim.lsp.config('ndf', {
      cmd = {'python', '/path/to/ndf_lsp.py', '/path/to/spec'},
      filetypes = {'rst'},
    })

测试结果
--------

**SpecIndex 索引**：5 个定义 + 4 个引用，与 ctags 原型一致。

**Sphinx build**：不需要。直接使用 docutils 解析 + regex 索引。

**LSP 服务器启动**：需要你手动在 VSCode 中配置并测试。

**与 Esbonio/ctags 的对比**：

=== ============ ============================== ============================== ==============================
维度 ctags 方案   Esbonio 方案                   ndf-lsp 方案
=== ============ ============================== ============================== ==============================
编辑器内 F12    部分支持（需 ctags 扩展）       **不支持** ``:ndf-ref:``       **原生支持** ``:ndf-ref:``
反向查找       部分扩展不支持                   **不支持** ``:ndf-ref:``       **原生支持**
自动补全       不支持                           **不支持** ``:ndf-ref:``       **原生支持**
实时性         需手动运行脚本                   保存后自动更新                  保存后自动 rebuild
Sphinx 依赖    无                               是（违反 con-001）             无
实现成本       ~100 行 Python                   ~100 行 Python 扩展 + Sphinx   ~200 行 Python
=== ============ ============================== ============================== ==============================

结论
----

d-0002 决定将 NDF 交叉引用角色从 ``:ndf-ref:`` 改为标准 ``:ref:``。
此决策使基础跳转/补全可由 Esbonio 原生提供，ndf-lsp 方案**不再需要
处理基础跳转**。

ndf-lsp 原型的价值保留为：

1. **NDF 特有增强**——边字段引用（``refines:``、``depends-on:``）
   的跳转、``:tbd:`` / ``:dse:`` 标记的跳转，这些 Esbonio 不支持。
2. **docutils-only 场景**——不安装 Sphinx 时的 IDE 集成备选。
3. **诊断能力**——悬空引用检测、元数据完整性检查等。

**d-0002 后的 IDE 集成策略**：

- **主力**：Esbonio + Sphinx，利用 ``:ref:`` 原生跳转/补全
- **增强**：ndf-lsp 提供 NDF 特有的边字段跳转和诊断
- **备选**：ctags（``ndf tags``）用于无 IDE 场景
