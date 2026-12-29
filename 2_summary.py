import pandas as pd

# Load the third-class passenger data.
third_class = pd.read_csv("third_class.csv")

# Calculate the average survival value separately for each sex.
survival = third_class.groupby("Sex").agg({"Survived": "mean"})

# Save the results to a new file.
survival.to_csv("survival.csv")
