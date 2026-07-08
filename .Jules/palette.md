## 2026-06-20 - Search Button Loading State
**Learning:** For async operations in a terminal-like interface, users need immediate visual feedback on the action button itself, not just in the logs.
**Action:** Always disable the trigger button and show a loading label (e.g., "Поиск...") during async processing.

## 2026-06-20 - Terminal Accessibility
**Learning:** Terminal-style logs that update dynamically are not naturally accessible to screen readers.
**Action:** Use aria-live="polite" and role="log" on the container receiving dynamic log updates.
