import pandas as pd 
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns 
# صنع الداتا البيز
conn=sqlite3.connect("DataBase.db")
#############################
def read_and_save_unclean_data(dirty_dataset):
    df=pd.read_excel(dirty_dataset)
    df.to_sql("unclean",conn,index=False,if_exists="replace")
    return df 
#############################
def describe(data_set:pd.DataFrame):
    print(data_set.describe().T.to_string())
    data_set.info()
    # sns.histplot(data=data_set,x=col1,kde=True)
    # plt.show()
    # sns.boxplot(data=data_set,x=col2,y=col3)
    # plt.show()
    # sns.heatmap(data_set.isnull(),cbar=False)
    # plt.show()
############################################  
def clean(data:pd.DataFrame,id:list,income,birth,dt):
    data=data.drop_duplicates()
    data=data.drop(columns=id)
    data=data[data[income]<200000]
    data[income]=data[income].fillna(data[income].median())
    data=data[data[birth]>1950]
    data[birth]=data[birth].fillna(data[birth].median())
    data[dt]=pd.to_datetime(data[dt],format="mixed",dayfirst=True)
    return data

def save_clean(data:pd.DataFrame):
    data.to_sql("clean",conn,if_exists="replace")

    

def main():
   data_before= read_and_save_unclean_data("mark.xlsx")
   describe(data_before)
   data_after=clean(data_before,["Z_CostContact","ID","Z_Revenue"],"Income","Year_Birth","Dt_Customer")
   save_clean(data_after)

main()