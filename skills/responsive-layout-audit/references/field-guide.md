# Responsive Layout Audit field guide

## Decision rules
- If the page fits but a nested region scrolls sideways, identify the actual overflowing element and whether the scroll is intentional. A table's horizontal scroller needn't imply the enclosing card may push the action offscreen.
- If visual order changes with CSS, compare tab order and reading sequence rather than judging only screenshots.
- If only translated text causes failure, replay the original locale as a guard case rather than shortening the translation to pass.

## Worked before/after
A fictional plan card fits its 900 px main slot but a long tier label pushes “Compare” out of the 282 px sidebar slot at a 1440 px viewport. Before: compare action not fully visible, sidebar gains horizontal overflow. Proposed after: allow the title to wrap, make the action row stack at narrow slot widths. Replay at 282 px and 900 px; verify full action label and consistent Tab order.

## Failure modes and anti-patterns
Don't hide overflow globally to mask a layout defect, infer zoom robustness from narrower screenshots, or prescribe a viewport media query for a component that fails solely because of its slot.
