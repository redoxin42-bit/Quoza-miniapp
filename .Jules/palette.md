## 2025-05-14 - [Tabbed Navigation Accessibility]
**Learning:** Telegram Mini Apps often use custom tab bars that mimic native mobile feel, but these often lack standard ARIA attributes, making them inaccessible to screen readers.
**Action:** Always include role="tablist", role="tab", and aria-selected on custom navigation panels, and ensure states are managed synchronously in the selection logic.

## 2025-05-14 - [Loading States for Async Search]
**Learning:** In search-heavy Mini Apps, users might double-tap or be confused by lack of immediate feedback during slow async searches (0.5s - 1s).
**Action:** Use a "Поиск..." (Searching) button state with a disabled attribute to prevent multiple submissions and provide instant visual feedback.
