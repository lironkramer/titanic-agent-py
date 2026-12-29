import pandas as pd

# Load the original table.
titanic = pd.read_csv("titanic.csv")

# Keep only passengers from the third class.
third_class = titanic.loc[titanic["Pclass"] == 3]

# Save the filtered table as a new file.
third_class.to_csv("third_class.csv", index=False)
