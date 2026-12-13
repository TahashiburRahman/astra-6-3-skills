## Pending and retry
Prompt: "Review a fictional sign-up prototype with a pending screen and network failure."
Expected: Repeated submission shouldn't duplicate the action. Test notice, focus and preserved entries, then retry. Don't infer backend behavior from a static screen.

## Keyboard return
Prompt: "Test a fictional booking dialog with keyboard and touch."
Expected: Open with Enter; check Escape returns focus to the opener. On a narrow touch layout, verify the final date and Save remain reachable when the onscreen keyboard opens.
