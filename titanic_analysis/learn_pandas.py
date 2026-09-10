import pandas as pd

tit_df = pd.read_excel("titanic3.xls")

#print(tit_df.shape) # shape gives dimensions of dataset (table)

#print(tit_df.head(7)) # head defaults to 5 rows, but can specify as parameter

tit_df = tit_df.rename(columns = {'home.dest': 'home_dest'}) # can rename columns
# print(tit_df.loc[tit_df.home_dest.str.contains('Chicago', na = False) & (tit_df.sex == 'male')]) # data is typically messy

# print(tit_df.groupby('survived')['age'].mean()) # group by survived, calculate mean of age
