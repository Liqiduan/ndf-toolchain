.. _CON-001:

解析器兼容性
============

.. ndf-meta::
   :kind: constraint
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1

NDF 工具链 MUST 在 Python 3.10+ 上运行，除标准库和以下包外无平台
特定依赖：

- ``docutils`` >= 0.21——RST 解析器和文档树
- ``pyyaml`` >= 6.0——``ndf.yaml`` 解析
- ``typer`` >= 0.12——CLI 框架
- ``rich`` >= 13.0——终端输出格式化

工具链 MUST NOT 依赖 Sphinx——它直接使用 docutils。Sphinx 集成是
未来的扩展点，不是需求。
