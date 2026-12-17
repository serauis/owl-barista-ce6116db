# Strategy

Judge criteria in order: exact subject, character charm, comedic payoff
(crooked heart), visual clarity, cozy storybook craft.

- G1 ladder of 18 concepts scored by LOW (floor score if the twist
  underdelivers); rendered the top 4 and inspected each.
- The differentiator in pairwise judging is criterion 3: most renders
  produce a *pretty* heart. Picked the one render whose heart is
  unambiguously crooked (huge lobe + tiny knob, leaning) while keeping
  every subject element: tiny owl, apron, one eye half-shut, ruffled
  feathers, careful pour from pitcher, ceramic mug, latte surface
  visible from a tilted overhead angle.
- No text in the image: zero spelling risk, nothing to distract from
  the face → stream → heart reading path.
- Deliverable hygiene: exactly 1024x1024 PNG, palette-quantized to
  752,095 bytes (<= 1 MiB) with no visible banding; `main.py` is
  stdlib-only, validates signature/IHDR CRC/dimensions/size, then
  copies to `/output/entry.png`.
