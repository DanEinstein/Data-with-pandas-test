import pandas as pd
# create a Dataframe (table like structure)
data ={
    "Students":['Danson','Eugene','john','pius','jane','jeniffer'],
    "Age":[12,13,14,15,16,17],
    "Gender":['M','M','M','M','F','F'],
    "Marks":[50,60,70,80,90,100],
    "Grade":['B','B','A','A','A','A'],
    "status":['pass','pass','pass','pass','pass','pass'],
    "marital_status":['single','married','single','single','married','single']
    
}
df =pd.DataFrame(data)
print(df)
df = pd.read_csv('airlines_flights_data.csv')
print(df.head)

  