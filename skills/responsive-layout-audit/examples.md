## Looks fine full-width, fails in a slot
Prompt: "Audit a fictional pricing card reused in a sidebar on a wide dashboard."
Expected: Test the sidebar container, not just the viewport. Cite the container width where the button clips and capture the fix at that same width.

## Between breakpoints
Prompt: "Here are fictional product names, including one long translated title. Audit the checkout summary layout."
Expected: Test widths on both sides of the layout switch with the long title, verify reading order and access to the next action, and distinguish layout emulation from native testing.
