import pandas as pd  


file_soft = r"C:\Users\crist\Downloads\Distrimex - Logística Inversa - Dataset.xlsx"

print ("Se leera el archivo, haber que sale  w")

df =  pd.read_excel(file_soft)  
print(df.head())
