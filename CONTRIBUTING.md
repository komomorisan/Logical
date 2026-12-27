# Contributing

Thank you for helping keep **Logical** sharp, accurate, and noise-free.

## Rules for Changes

1. **Keep skills under `skills/`.** Never place a `SKILL.md` at the repository root.
2. **Keep `SKILL.md` compact** (target `< 150` lines, hard ceiling `< 200` lines). Put detailed tables and specs in `references/`.
3. **Follow the evidence bar.** Every new rule or threshold in `skills/logical` or `skills/logical-lite` should cite a primary spec, study, or concrete failure mode — not personal taste.
4. **Use `Not for X: use Y` framing** when adding component or behavior bans so agents know what to choose instead.
5. **Keep scripts dependency-free** (Python 3 standard library only) and idempotent.
6. **Avoid filler.** Edit concisely; delete redundant guidance instead of appending duplicates.

## Before Opening a Pull Request

1. Verify every relative link inside both `SKILL.md` files resolves to a real file.
2. Run both helper scripts against any modified markup or memory fixtures:
   ```bash
   python3 skills/logical/scripts/ui_audit.py --strict <fixtures>
   python3 skills/logical/scripts/memory_tool.py check skills/logical/resources/MEMORY.template.md
   ```
3. Describe the concrete gap solved and evidence/testing performed (label anything untested explicitly as unverified).
