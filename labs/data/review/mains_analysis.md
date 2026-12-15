# Mains analysis by the network planning section (as handed over)

**Question.** Which material should the renewal budget for next year go to first?

```python
# cell m1
mains = pd.read_csv("mains_register.csv")          # the asset register: mains laid before 2022, in service today
# cell m2
mains["km_years"] = mains.length_km * 5            # five years, 2022 to 2026
rate = mains.groupby("material").bursts_2022_2026.sum() / mains.groupby("material").km_years.sum() * 100
print(rate.round(1))                               # bursts per 100 km a year
```

**Finding.** Cast-iron mains burst least: 6.7 bursts per 100 km a year, against 10.4 for PVC and 7.8 for ductile
iron. All three are well below the usual norm of 15. Old cast iron has proved itself.

**Recommendation.** Renew PVC mains first; leave cast iron for later years.
