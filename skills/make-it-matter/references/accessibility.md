# Accessibility review

Start at the task entry, not a component in isolation. Use the platform's native element for each job. Prefer a link for navigation and a button for actions. Keep a persistent visible label; expose meaningful names, role, value and state. Decorative artwork should not repeat the adjacent text.

- **Keyboard:** move forward and backward using Tab, activate controls, dismiss overlays and return to the invoking control. Check focus remains visible under sticky bars. Contain focus in a modal, never on the underlying page. If its opener disappears, move to a sensible neighbor.
- **Status:** describe failures and recovery in text. Associate errors with their fields and announce asynchronous updates once. Avoid stealing focus on each keystroke. Verify names and reading order in the accessibility tree; distinguish inspection from a screen-reader test.
- **Vision and touch:** check text and focus contrast against the actual background, non-color state cues, enlarged text, target separation, and reflow at narrow widths. Check reduced motion and alternate controls for gestures. On games, provide a visual or tactile alternative to critical sound cues.
- **Report:** name the task and input method, exact barrier, affected user, correction and retest. Never infer compliance from passing one tool or inspecting code alone.
