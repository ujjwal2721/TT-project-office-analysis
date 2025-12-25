import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

n=80
df=pd.DataFrame({
    "ID":range(1,n+1),
    "Login":np.random.randint(8,11,n),
    "Logout":np.random.randint(16,20,n)
})

df["Hours"]=df.Logout-df.Login
df["Prod"]=pd.cut(df.Hours,[0,6,8,12],labels=["Low","Med","High"])

print(df.Hours.describe())

plt.plot(df.ID,df.Hours); plt.show()
sns.countplot(x="Prod",data=df); plt.show()
