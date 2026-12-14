import pandas as pd

data = {
    "Name": ["Ravi", "Priya", "Arun", "Ravi", "Meena"],
    "Marks": [80, 90, None, 80, 70],
    "City": ["Chennai", "Kavali", "Nellore", "Chennai", "Kavali"]
}

df = pd.DataFrame(data)

print(df)
