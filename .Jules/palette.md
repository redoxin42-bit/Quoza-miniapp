## 2026-06-20 - Navigation Accessibility & Stat Sync
**Learning:** In tabbed interfaces, simply switching visibility of content isn't enough for screen readers. Using `role="tablist"`, `role="tab"`, and `role="tabpanel"` along with `aria-selected` and `aria-controls` provides the necessary context. Also, synchronizing these attributes in JavaScript is crucial for maintaining a truthful accessibility tree.
**Action:** Always pair visual state changes (like adding an `.active` class) with corresponding ARIA attribute updates (like `aria-selected`).
