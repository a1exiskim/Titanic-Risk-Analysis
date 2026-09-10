import pandas as pd
import matplotlib.pyplot as plt

def load_data():
    tit_df = pd.read_excel("titanic3.xls")
    tit_df['death'] = 1 - tit_df.survived # mortality variable, creating 'death' column

    return tit_df

def death_by_age(tit_df): 

# print(tit_df.age.max()) #identify max age for grouping 

# DEATH COUNT BY AGE
    bins = [0, 10, 20, 30, 40, 50, 60, 70, 80]
    labels = ['0-10','10-20','20-30','30-40','40-50','50-60','60-70','70-80']
    tit_df['age_group'] = pd.cut(
        tit_df.age, 
        bins=bins,
        labels=labels) 
    # creating age group column 
    # .cut -> first parameter is what is being 'binned', second parameter is criteria to bin by

    died = tit_df[tit_df.death == 1] # creates new df of only people who have died, keeps all columns and removes rows
    age_group_counts = died.age_group.value_counts()  # counts number of values for each age groups
    age_group_sorted = age_group_counts.sort_index() # then sorts in ascedning (default) order

# create graph of age group vs mortality  
    # age_group_sorted.plot(kind='bar', color='orange')
    # plt.title('Mortality of Age Groups', fontsize=15, fontweight = 'bold') 
    # plt.xlabel('Age Groups', fontname ='Times New Roman', fontsize=15, fontweight ='bold')
    # plt.ylabel('Number of Deaths', fontname ='Times New Roman', fontsize=15, fontweight ='bold')
    # plt.show()

    return age_group_sorted

def death_of_females(tit_df):
    females = tit_df[(tit_df.death == 1) & (tit_df.sex == 'female')]
    female_count = females.shape[0] # .shape returns (num rows, num cols), so by indexing the 0th element, you just obtain rows
    
    return female_count


def death_of_males(tit_df):
    males = tit_df[(tit_df.death == 1) & (tit_df.sex == 'male')]
    male_count = males.shape[0]

    return male_count

def pie_female_male(male_count, female_count):
    # create chart of male vs female deaths 
    labels = 'Male', 'Females'
    sizes = [male_count, female_count]

    fig, ax = plt.subplots()
    ax.pie(sizes, labels = labels, autopct= '%1.1f%%', colors=['cornflowerblue', 'plum'])
    ax.set_aspect('equal') # 'equal' make circles circular

    return fig 

# other matplotlib version
    # plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=['lightpink', 'lightblue'])
    # plt.title('Proportion of Deaths by Gender', font= 'Times New Roman', fontsize= 16, fontweight= 'bold')
    # plt.show()

def death_by_sex_class(tit_df):
    died = tit_df[tit_df.death == 1]
    stacked_bars = died.groupby(['pclass', 'sex']).size().unstack(fill_value=0)
        #  .unstack takes last level by default (sex) and unstacks it, turning the stacked values into columns
   # graph of count 
    # stacked_bars.plot(kind='bar', stacked=True, color= ('mediumturquoise', 'Slategrey'))
    # plt.title('Deaths per Class', font= 'Times New Roman', fontsize= 16, fontweight= 'bold')
    # plt.xlabel('Class', font= 'Times New Roman', fontsize= 15, fontweight= 'bold')
    # plt.ylabel('Number of Deaths', font= 'Times New Roman', fontsize= 15, fontweight= 'bold')
    # plt.show()

    return stacked_bars

def mortality_by_sex_age(tit_df):
    df = tit_df.copy()
    
    if "age_group" not in df.columns:
        bins = [0, 10, 20, 30, 40, 50, 60, 70, 80]
        labels = ['0-10','10-20','20-30','30-40','40-50','50-60','60-70','70-80']
        df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels) 
    
    mort_by_sex_age = df.groupby(['age_group', 'sex'])['death'].mean().unstack(fill_value=0)

    return mort_by_sex_age
    
def mortality_by_class_sex(tit_df):     
    mort_by_class_sex = tit_df.groupby(['pclass', 'sex'])['death'].mean().unstack(fill_value=0)
    return mort_by_class_sex

def mortality_by_class_age(tit_df):   
    df = tit_df.copy()

    if "age_group" not in df.columns:
        bins = [0, 10, 20, 30, 40, 50, 60, 70, 80]
        labels = ['0-10','10-20','20-30','30-40','40-50','50-60','60-70','70-80']
        df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels)
    
    mort_by_class_age = df.groupby(['age_group', 'pclass'])['death'].mean().unstack(fill_value=0)
    
    return mort_by_class_age

