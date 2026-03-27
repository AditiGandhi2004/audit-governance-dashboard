import pandas as pd
import numpy as np

np.random.seed(42)

audit_data = pd.DataFrame({
    "audit_id": [f"A{i:03}" for i in range(1, 51)],
    "audit_name": np.random.choice(["Finance", "IT", "HR", "Security"], 50),
    "auditor": np.random.choice(["Alice", "Bob", "Charlie", "David"], 50),
    "status": np.random.choice(["Completed", "In Progress", "Pending"], 50),
    "department": np.random.choice(["Finance", "IT", "HR"], 50)
})

audit_data.to_csv("../data/audit_logs.csv", index=False)
print("Data generated")
