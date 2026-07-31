---
name: ndf
description: Work with NDF (Normative Description Format) RST-based spec trees — create clauses, check specs, trace refinements, and manage coverage
license: MIT
compatibility: opencode
metadata:
  audience: engineers
  workflow: spec-first
  format: rst
---

## What I do

- Guide the creation and editing of NDF clauses in RST format
- Run `ndf check` to validate spec tree consistency
- Run `ndf new-id` to issue collision-free clause IDs
- Run `ndf trace` and `ndf coverage` to inspect spec structure
- Compile design decisions and feedback into spec commits
- Maintain cross-references and typed edges between clauses

## When to use me

Use this skill when working with any NDF spec tree — authoring
normative descriptions, checking consistency, tracing refinement
layers, or reporting coverage.

## NDF-RST Format Quick Reference

### Clause anatomy

```rst
.. _CLAUSE-ID:

Clause heading
===============

.. ndf-meta::
   :kind: req
   :level: must
   :layer: L1
   :status: stable
   :since: 0.1

Body text with :ndf-ref:`OTHER-ID` references.
```

### Metadata fields

- **kind**: `req`, `def`, `arch`, `constraint`, `option`, `verif`, `info`, `decision`, `question`
- **level**: `must`, `should`, `may`, `tbd`
- **layer**: `L0` (intent), `L1` (contract), `L2` (mechanism), `L3` (executable)
- **status**: `draft`, `stable`, `deprecated`, `superseded-by=ID`
- **since**: spec version string

### Edge fields

- `refines`, `depends-on`, `conflicts-with`, `verifies`, `derived-from`, `couples-with`, `blocks`, `affects`

### Cross-references

```rst
:ndf-ref:`ID`
:ndf-ref:`display text <ID>`
```

### Normative code

```rst
.. code-block:: python
   :class: ndf-normative

   def my_function():
       ...
```

### Tracked markers

```rst
:tbd:`description of what is undecided`
:dse:`parameter name default=X range=..→TARGET-ID`
```

### Rationale

```rst
.. rationale::

   Explanation of why this decision was made.
```

### Design options

```rst
.. ndf-option::
   :default: 64
   :explore: 32,48,64,96,128
   :unit: entries
```

## Workflow rules

1. **Always use `ndf new-id PREFIX`** to generate clause IDs — never invent IDs manually.
2. **Every clause MUST have an `.. ndf-meta::` directive** with at least `kind`, `level`, `layer`, `status`, `since`.
3. **Cross-reference with `:ndf-ref:`** — never use plain text references to other clauses.
4. **Run `ndf check` after edits** — catch dangling refs, duplicate IDs, and keyword violations.
5. **Compile feedback into spec commits** — any design change MUST produce a clause edit or a decision record (`D-XXXX`), not just a chat log.
6. **Respect the refinement layers** — L0 is never deleted when L2 exists; L2 changes that contradict L1 are flagged for reconciliation.
7. **Mark uncertainty honestly** — use `:tbd:` for holes, `.. ndf-option::` for design-space parameters, `Q-XXX` items for open questions.
8. **Decision records** — any human instruction that changes design intent MUST produce a decision record in `decisions/`.

## Spec tree structure

```
spec/
  ndf.yaml           # manifest (ID prefixes, layer names, RST config)
  00-charter/        # scope, goals, non-goals, glossary
  10-architecture/   # system decomposition, data models
  20-behavior/       # normative behavior clauses
  30-interfaces/     # external & internal interface contracts
  40-constraints/    # performance, resource, compatibility constraints
  50-verification/   # acceptance criteria, conformance checklist
  models/            # executable reference models
  refs/              # ingested external reference material
  decisions/         # decision records (ADR-style)
  open/              # open questions & known conflicts
```
