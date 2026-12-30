from lab import risk_table
for row in risk_table([(1, True), (2, False), (3, True)]):
    print(row.time, row.at_risk, row.survival)
