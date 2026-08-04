.. _INTF-CFG-000:

ndf.yaml 配置架构
================

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: CHR-000,ARC-CUST-001

``ndf.yaml`` 是 NDF 项目的配置清单，位于规范根目录下。它声明项目身份、
文档格式和显示化定义所有可定制化维度，是工具链加载规范树的唯一入口。

定制化的原则和核心集定义在 :ndf-ref:`ARC-CUST-001`，本条目及子条目
定义这些原则在 YAML 配置中的具体表达方式。核心集值
（:ndf-ref:`ARC-CUST-010`）由工具链隐式提供，不在 ``ndf.yaml`` 中
声明——项目配置仅声明自定义值。

:tbd:`本条目当前位于 30-interfaces 层，待架构层有明确的配置架构条目后应移至该处并降级为 refines 引用`

.. _INTF-CFG-001:

ndf.yaml 字段定义
-----------------

.. ndf-meta::
   :kind: interface
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: INTF-CFG-000

**project**：非空字符串，表示项目名称。

.. code-block:: yaml
   :class: ndf-normative

   project: name

**format**：采用文档格式（:ndf-ref:`ARC-FMT-020`）。

.. code-block:: yaml
   :class: ndf-normative

   format: rst

**id-prefixes**：映射，键为前缀（大写字母），值为描述。无核心集，
完全由项目定义（:ndf-ref:`ARC-CUST-040`）。

.. code-block:: yaml
   :class: ndf-normative

   id-prefixes:
     CHR: 章程与意图
     Q: 开放问题

**layers**：映射，键为层级编号（``L0``、``L1``、……），值为层级描述
（:ndf-ref:`ARC-CUST-050`）。

.. code-block:: yaml
   :class: ndf-normative

   layers:
     L0: intent
     L1: contract
     L2: mechanism

**kinds**：可选。映射，键为 kind 值（小写字母或连字符），值为描述。
核心集 ``req``、``def``、``info`` 由工具链隐式提供（:ndf-ref:`ARC-CUST-020`）。

.. code-block:: yaml
   :class: ndf-normative

   kinds:
     arch: 架构设计
     constraint: 约束条件

**edge-types**：可选。映射，键为关系类型名称（小写字母或连字符），值为描述。
核心集 ``refines``、``depends-on`` 由工具链隐式提供（:ndf-ref:`ARC-CUST-030`）。

.. code-block:: yaml
   :class: ndf-normative

   edge-types:
     verifies: 验证关系——本条目验证目标条目
     blocks: 阻塞关系——本待决问题阻塞目标条目

**marker-types**：可选。映射，键为标记类型名称（小写字母或连字符），值为描述。
核心集 ``tbd``、``dse`` 由工具链隐式提供（:ndf-ref:`ARC-CUST-060`）。

.. code-block:: yaml
   :class: ndf-normative

   marker-types:
     risk: 风险标记——标记已知的风险项

**rules**：可选。保留字段，当前为空映射。

.. code-block:: yaml
   :class: ndf-normative

   rules: {}

.. _INTF-CFG-002:

ndf.yaml 示例
-------------

.. ndf-meta::
   :kind: interface
   :level: must
   :layer: L1
   :status: draft
   :since: 0.3
   :refines: INTF-CFG-001

最小配置（仅使用核心集）::

   project: my-project
   format: rst

   id-prefixes:
     CHR: 章程与意图
     Q: 开放问题

   layers:
     L0: intent
     L1: contract

完整配置（含自定义维度）::

   project: my-project
   format: rst

   id-prefixes:
     CHR: 章程与意图
     ARC: 架构与设计
     Q: 开放问题

   kinds:
     arch: 架构设计
     constraint: 约束条件
     option: 设计选项
     verif: 验收准则
     decision: 决策记录
     question: 开放问题

   edge-types:
     verifies: 验证关系——本条目验证目标条目
     blocks: 阻塞关系——本待决问题阻塞目标条目
     conflicts-with: 冲突关系——本条目与目标条目冲突
     couples-with: 耦合关系——本设计选项与目标选项耦合
     derived-from: 派生关系——本条目派生自目标条目
     affects: 影响关系——本决策影响目标条目

   marker-types: {}

   layers:
     L0: intent
     L1: contract
     L2: mechanism
     L3: executable

   rules: {}
