## 2025-05-14 - Improve Tab Navigation Accessibility
**Learning:** In tabbed interfaces, simply toggling visibility classes isn't enough for screen readers. Using ARIA roles like tablist, tab, and tabpanel along with dynamically updated aria-selected attributes ensures that assistive technologies can correctly interpret and navigate the interface.
**Action:** Always implement ARIA tab patterns when building tabbed navigation, ensuring aria-selected is updated synchronously with the active state.
