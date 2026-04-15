## 2024-04-15 - Time Remaining Progress Feedback
**Learning:** Terminal CLI users often lack visibility into how long file transfers will take, especially for large uploads/downloads over varying network speeds. `rich` provides an easy `TimeRemainingColumn` which adds ETA with no performance penalty.
**Action:** When adding progress bars using `rich`, always consider including `TimeRemainingColumn` along with size/speed columns, as it provides the most useful actionable context for the user regarding "when will this finish".
