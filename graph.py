import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Name": ["Aya", "Sara", "Ali", "Youssef"],
    "Score": [95, 88, 91, 76]
}
df = pd.DataFrame(data)
print(df)
plt.bar(range(len(df)), df["Score"])
plt.xticks(range(len(df)), df["Name"])
plt.title("Students Scores")
plt.ylabel("Scores")
plt.show()
