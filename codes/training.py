import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("d.csv")
print(df.describe().T.to_string())
# sns.heatmap(df.isnull(),cbar=False)
# plt.title("Null_values")
#plt.show()
sns.boxplot(data=df ,x="quantity",y="unit_price")
plt.title("extreme values")
plt.show()