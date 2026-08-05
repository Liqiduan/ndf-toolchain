NDF LSP 原型测试
=================

.. _tst-000:

测试规范意图
============

.. ndf-meta::
   :kind: arch
   :level: must
   :layer: L0
   :status: stable
   :since: 0.1

本规范用于验证 Esbonio + Sphinx LSP 跳转原型。

.. _tst-001:

帧准入规则
----------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: tst-000

转发管线 MUST 丢弃未通过 FCS 校验的帧，参见 :ndf-ref:`tst-002`。

对于通过校验的帧，准入控制器 MUST 应用以下决策逻辑：

.. code-block:: python
   :class: ndf-normative

   def admit_frame(frame, buffer_depth):
       if not frame.fcs_valid:
           return DropReason.FCS_INVALID
       if buffer_usage() >= buffer_depth:
           return DropReason.BUFFER_EXHAUSTED
       return Admit()

:tbd:`debounce interval for FCS-failure burst suppression, see td-001`

当缓冲区接近容量时，准入控制器 MUST 应用背压。
:dse:`backpressure_threshold default=0.75 range=0.5..0.9 → tst-003`

.. rationale::

   FCS 无效帧 MUST NOT 消耗管线信用；否则单条链路可能饿死所有
   出口端口的合法流量。

.. ndf-option::
   :default: 64
   :explore: 32,48,64,96,128
   :unit: entries

.. _tst-002:

FCS 校验
--------

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: tst-000
   :depends-on: tst-001

接收器 MUST 在帧进入共享缓冲池之前执行 FCS 校验。

.. _tst-003:

缓冲区参数
----------

.. ndf-meta::
   :kind: option
   :level: may
   :layer: L1
   :status: stable
   :since: 0.1
   :refines: tst-001

缓冲区深度和背压阈值的设计空间参数。

.. ndf-option::
   :default: 64
   :explore: 32,48,64,96,128
   :unit: entries
   :couples-with: tst-003

.. _td-001:

Debounce interval
=================

.. ndf-meta::
   :kind: question
   :status: open
   :blocks: tst-001
   :date: 2026-07-31

FCS 校验失败后的突发抑制 debounce interval 尚未确定。

此问题阻塞 :ndf-ref:`tst-001` 的完整实现。