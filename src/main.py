import pandas as pd

# CSV load karna
df = pd.read_csv("data/Housing.csv")

# Data ka first 5 rows dekhna
print(df.head())
df.info()