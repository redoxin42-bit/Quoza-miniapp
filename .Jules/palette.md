## 2024-07-03 - Accessible Tabbed Navigation for Telegram Mini Apps
**Learning:** Telegram Mini Apps often use tab-based navigation. For these to be accessible, they must include ARIA roles (`tablist`, `tab`, `tabpanel`) and states (`aria-selected`). Management of these attributes must be handled in the JavaScript tab-switching logic.
**Action:** Always implement ARIA attributes and roles when building or improving tab-based navigation.

## 2024-07-03 - Keyboard Accessibility in Dark Liquid-Glass Designs
**Learning:** Highly stylized "glass" designs with dark backgrounds can sometimes hide default browser focus indicators, especially on custom buttons and navigation items.
**Action:** Explicitly add `:focus-visible` styles with a clear accent color to ensure keyboard navigation is visible and intuitive.

## 2024-07-03 - User Feedback for Async Operations in Bot-like Interfaces
**Learning:** In Mini Apps that simulate bot terminal logs (e.g., username searcher), users need immediate feedback when clicking a "search" or "action" button to know the request is being processed, even if the "logs" start appearing shortly after.
**Action:** Disable the action button and change its text to a loading state (e.g., 'Поиск...') immediately upon click, restoring it only when the entire operation finishes.
