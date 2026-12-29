import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the survival summary data.
survival = pd.read_csv("survival.csv")

# Create a bar plot with sex on the x-axis.
fig, ax = plt.subplots()
sns.barplot(data=survival, x="Sex", y="Survived", ax=ax)

# Add a title and labels to both axes.
ax.set_title("Average Survival by Sex (Third-Class Passengers)")
ax.set_xlabel("Sex")
ax.set_ylabel("Average survival rate")

# Adjust the layout so the labels are not cut off.
fig.tight_layout()

# Save the plot as a PNG file.
fig.savefig("survival.png")