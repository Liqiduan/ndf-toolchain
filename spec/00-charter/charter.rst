.. _CHR-000:

NDF 工具链意图
==============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1

NDF 工具链是一个 Python CLI 包和 opencode agent skill，实现了
:ndf-ref:`normative_language` 中定义的规范性描述格式（NDF）。它提供
用于编写、检查、查询和演进复杂系统规范性描述的工具——以 *NDF 自身的
RST 格式*编写，使本项目成为该方法论的第一次 dogfood。

目标
----

- 提供 ``ndf`` CLI 工具，解析 RST 格式的 NDF 规范树并验证
  (:ndf-ref:`CHK-000`)。
- 支持增量式、规范优先的开发工作流，适用于人–AI 协作设计
  (:ndf-ref:`PARS-000`)。
- 通过覆盖率和统计命令，使不完整性的前沿可见
  (:ndf-ref:`COV-000`)。
- 使 agent（opencode）能够通过专用 skill 操作 NDF 规范树
  (:ndf-ref:`CLI-000`)。

非目标
------

- 对规范一致性进行完全形式化验证（中道路线）。
- 基于 Web 的编辑器或数据库后端——纯文件 + git 足矣。
- 基于 Markdown 的 NDF——RST 是唯一支持的格式基底
  (:ndf-ref:`D-0001`)。
- 规范本身的多语言支持（暂仅中文）。
