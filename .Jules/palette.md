## 2026-06-20 - [Accessible Tabbed Navigation]
**Learning:** Telegram Mini Apps often use tab-based navigation which can be inaccessible to screen readers if implemented only with CSS classes. Using ARIA roles (tablist, tab) and attributes (aria-selected, aria-controls) ensures the UI is understandable for all users.
**Action:** Always implement full ARIA tab patterns for navigation panels and keep state synchronized in JavaScript.

## 2026-06-20 - [Interactive Feedback and Loading States]
**Learning:** Providing immediate visual and functional feedback during long-running async operations (like username searching) prevents user frustration and accidental double-submissions.
**Action:** Disable buttons and update their text/provide a spinner during async requests, using `finally` blocks to ensure restoration.

## 2026-06-20 - [Keyboard Visibility with :focus-visible]
**Learning:** Default focus rings are often removed or inconsistent in custom-styled Mini Apps, which breaks keyboard accessibility.
**Action:** Explicitly define `:focus-visible` styles for all interactive elements (buttons, nav items) to provide clear visual cues for keyboard navigation.
