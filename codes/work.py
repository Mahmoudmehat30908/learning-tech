import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
def read_data(data):
    df=pd.read_csv(data)
    return df

def describe(data_frame:pd.DataFrame , x_c:str , y_c:str):
   print(data_frame.describe().T.to_string()) 
   (data_frame.info())
   sns.heatmap(data_frame.isnull(), cbar=False)
   plt.title("Empty values")
   plt.show()
   sns.boxplot(data=data_frame,x=x_c,y=y_c)
   plt.title("Qutliers vlues")
   plt.show()
   
def clean(df:pd.DataFrame ,col1):
 df[col1]= pd.to_numeric(df[col1],errors="coerce")
 df=df.drop_duplicates()
 n=df.select_dtypes(include="number").columns
 for i in n :
   df[i]=df[i].fillna(df[i].median())
 l=df.select_dtypes(include=["string","object"]).columns
 for k in l :
   df[k]=df[k].fillna(df[k].mode()[0])
 for col in l:
   if df[col].nunique()==2:
     if "yes" in df[col].values:
       df[col]=df[col].map({"Yes":0 , "No":1})
 return df

def save(data:pd.DataFrame):
  data.to_csv("new_file.csv",index=False)


def main():
 df=read_data("data1.csv")
 describe(df,"MonthlyCharges","PhoneService")
 df1=clean(df,"TotalCharges")
 save(df1)

main()