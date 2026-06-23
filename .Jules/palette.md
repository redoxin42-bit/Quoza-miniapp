## 2025-06-23 - Accessible Tab Navigation in Telegram Mini Apps
**Learning:** Telegram Mini Apps often use custom tab bars that lack native accessibility features. Implementing ARIA roles (tablist, tab, tabpanel) and managing aria-selected states synchronously ensures that screen readers can correctly identify the active tab and its associated content.
**Action:** Always include ARIA tab roles and manage their states in the frontend script when implementing tabbed interfaces.
