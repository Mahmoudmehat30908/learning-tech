import pandas as pd 
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns  
conn=sqlite3.connect("DataBase.db")
def read(data):
    d1f=pd.read_excel(data)
    d1f.to_sql("table1",conn,if_exists="replace",index=False)
    return d1f
def cleaning(df:pd.DataFrame):
    constant_col=[]
    id_col=[]
    for col in df.columns:
        if df[col].nunique()<=1:
            constant_col.append(col)
    df= df.drop(columns=constant_col)
    for i in df.columns:
        if df[i].nunique()==len(df) and df[i].dtypes!="float":
            id_col.append(i)
    df = df.drop(columns=id_col)
    df=df.drop_duplicates()
    num_col=df.select_dtypes(include="number").columns
    for i in num_col:
        df[i]=df[i].fillna(df[i].median())
    string_col=df.select_dtypes(include=["object","string"]).columns
    for n in string_col:
        df[n]=df[n].fillna(df[n].mode()[0])
    for j in df.columns:
        if df[j].nunique()==2:
         if df[j].dtypes=="object":
           values=df[j].values()
           df[j]= df[j].map({values[0]:1,values[1]:0})
    return df
def save(data:pd.DataFrame):
    data.to_sql("tb2",conn,if_exists="replace")

def main():
  df=read("mark.xlsx")
  df2=cleaning(df)
  save(df2)

main()