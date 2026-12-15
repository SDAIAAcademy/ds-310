# Review of variant 0: leak detection in District D2

| Rank | Flaw | Cell | Consequence |
|---|---|---|---|
| 1 | Success is measured by an activity instead of the outcome the decision needs | c4 | flips the decision to buy loggers |
| 2 | A before-after in one unit, with no comparison, over months that mix other changes | c3 | flips the decision to buy loggers |
| 3 | A join on a text key silently drops rows | c2 | misleads without changing the number |
| 4 | A chart axis that does not start at zero magnifies a change | c6 | misleads without changing the number |
