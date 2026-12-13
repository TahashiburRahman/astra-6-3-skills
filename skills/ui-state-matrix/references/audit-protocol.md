# Read-only state audit and matched captures

Use one rubric on every tested transition: visible response, status clarity, focus position and return, actionable recovery, and input support. Record observed pass/issue, untested, or not applicable, with reason. Tag the build, viewport, input modality, relevant preferences and starting state; a screenshot is not proof of focus movement or an announcement unless evidence covers that behavior.

- Observe existing states without changing the application, settings or real records. Use a supplied local/demo fixture for write-producing transitions and induced failures; if there is none, stop before submission and list the missing states.
- Capture the observed blocking state with enough visible context to locate it. Add a brief interaction trace for keyboard or touch and identify any evidence for live announcements separately. Avoid recording private data.
- Deliver the matrix and the smallest proposed correction for an audit. Only when asked to implement a change, keep the baseline and capture the same transition afterward using matched fixture, settings, input sequence and viewport. If a behavior cannot be matched, report why. A mockup is never after evidence of the running app.

Fictional example: Juniper Desk opens a panel but Tab skips its first field. Keep the baseline field/focus capture and key sequence. If a fix is requested, repeat the same opening and Tab sequence after the change; do not submit a real request to verify focus.
