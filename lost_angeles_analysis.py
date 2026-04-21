# -*- coding: utf-8 -*-
"""
Created on Sun Apr 19 15:02:38 2026

@author: brhur
"""

'''
Los Angeles, California 😎. The City of Angels. Tinseltown. The Entertainment Capital of the World!

Known for its warm weather, palm trees, sprawling coastline, and Hollywood, along with producing some of the most iconic films and songs. However, as with any highly populated city, it isn't always glamorous and there can be a large volume of crime. That's where you can help!

You have been asked to support the Los Angeles Police Department (LAPD) by analyzing crime data to identify patterns in criminal behavior. They plan to use your insights to allocate resources effectively to tackle various crimes in different areas.

The Data
They have provided you with a single dataset to use. A summary and preview are provided below.

It is a modified version of the original data, which is publicly available from Los Angeles Open Data.
'''

'''
'DR_NO'	Division of Records Number: Official file number made up of a 2-digit year, area ID, and 5 digits.
'Date Rptd'	Date reported - MM/DD/YYYY.
'DATE OCC'	Date of occurrence - MM/DD/YYYY.
'TIME OCC'	In 24-hour military time.
'AREA NAME'	The 21 Geographic Areas or Patrol Divisions are also given a name designation that references a landmark or the surrounding community that it is responsible for. For example, the 77th Street Division is located at the intersection of South Broadway and 77th Street, serving neighborhoods in South Los Angeles.
'Crm Cd Desc'	Indicates the crime committed.
'Vict Age'	Victim's age in years.
'Vict Sex'	Victim's sex: F: Female, M: Male, X: Unknown.
'Vict Descent'	Victim's descent:
A - Other Asian
B - Black
C - Chinese
D - Cambodian
F - Filipino
G - Guamanian
H - Hispanic/Latin/Mexican
I - American Indian/Alaskan Native
J - Japanese
K - Korean
L - Laotian
O - Other
P - Pacific Islander
S - Samoan
U - Hawaiian
V - Vietnamese
W - White
X - Unknown
Z - Asian Indian
'Weapon Desc'	Description of the weapon used (if applicable).
'Status Desc'	Crime status.
'LOCATION'	Street address of the crime.

Question 1: Which hour has the highest frequency of crimes? Store as an integer variable called peak_crime_hour.

Question 2: Which area has the largest frequency of night crimes (crimes committed between 10pm and 3:59am)? Save as a string variable called peak_night_crime_location.

Question 3: Identify the number of crimes committed against victims of different age groups. Save as a pandas Series called victim_ages, with age group labels "0-17", "18-25", "26-34", "35-44", "45-54", "55-64", and "65+" as the index and the frequency of crimes as the values.
'''

# Import modules
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read in data
crime_data = pd.read_csv("./crimes.csv", parse_dates= ['Date Rptd', 'DATE OCC'], dtype={"TIME OCC":str})
crime_data.describe(include = "all")

crime_data.info()

# Clean columns
crime_data.rename(columns={"Date Rptd": "date_reported", "DATE OCC": "date_occured", "TIME OCC": "time_occured", "Crm Cd Desc": "crime_description"}, inplace = True)

col_names = [col.lower() for col in crime_data.columns]

crime_data.columns = col_names

crime_data.columns = crime_data.columns.str.replace(' ', '_')

crime_data = crime_data.assign(dr_no = crime_data["dr_no"].astype('str')) 
crime_data = crime_data.assign(area_name = crime_data.area_name.astype('category'))
crime_data = crime_data.assign(vict_sex = crime_data.vict_sex.astype('category'))
crime_data = crime_data.assign(vict_descent = crime_data.vict_descent.astype('category'))

crime_data.info()

# Replace "H" with "X" in victim sex column
crime_data.vict_sex = crime_data.vict_sex.str.replace("H", "X")

# Visualization EDA
vict_sex_count = crime_data.vict_sex.value_counts()
vict_sex_count

fig, ax = plt.subplots()
ax.bar(x = vict_sex_count.index, height = vict_sex_count.values)

crime_data.crime_description.info()

# Plot crime by month EDA
crime_by_month = crime_data.set_index('date_occured').resample('ME').size()
crime_by_month.plot()

# Grouped by crime type for each month
specific_crime_by_month = (
    crime_data.set_index('date_occured')
    .groupby('crime_description')
    .resample('ME')
    .size())

# Count of crimes by type
specific_crimes_overall = (
    crime_data.groupby('crime_description')
    .size())

# Number of total crimes by area
crimes_by_area = (crime_data.groupby('area_name').size()).sort_values(ascending = False)

# Plot of crimes by area
fig, ax = plt.subplots(figsize = (25,18))
ax.bar_label(ax.bar(x = crimes_by_area.index, height = crimes_by_area.values))

# Replace '-' with Unknown (X) for ethnicity
crime_data.vict_descent.replace('-', 'X', inplace = True)

# Replace with ethnic identifier long-form.
crime_data.vict_descent.replace({"A":"Other Asian", 
                                 "B": "Black", 
                                 "C": "Chinese",
                                 "D": "Cambodian",
                                 "F": "Filipino",
                                 "G": "Guamanian",
                                 "H": "Hispanic/Latin/Mexican",
                                 "I": "American Indian/Alaskan Native",
                                 "J": "Japanese",
                                 "K": "Korean",
                                 "L": "Laotian",
                                 "O": "Other",
                                 "P": "Pacific Islander",
                                 "S": "Samoan",
                                 "U": "Hawaiian",
                                 "V": "Vietnamese",
                                 "W": "White",
                                 "X": "Unknown",
                                 "Z": "Asian Indian"}, inplace= True)

# Count of crimes by ethnicity
crimes_by_ethnicity = (
    crime_data.groupby('vict_descent')
    .size()
    .sort_values(ascending = False))

fig, ax = plt.subplots(figsize = (25,18))
ax.bar_label(ax.bar(x= crimes_by_ethnicity.index, height = crimes_by_ethnicity.values))

# Crimes by hour
crime_data['hour_occured'] = crime_data.time_occured.str[:2].astype(int)
peak_crime_hour = crime_data.hour_occured.value_counts().sort_values(ascending = False)
sns.countplot(x = "hour_occured", data = crime_data)

# Check for duplicates
crime_data.duplicated().any()

'''
Question 1: Which hour has the highest frequency of crimes? Store as an integer 
variable called peak_crime_hour.
'''

# Answer to question 1
peak_crime_hour = peak_crime_hour.index.astype('int')[0]

# Answer to question 2
'''
Question 2: Which area has the largest frequency of night crimes (crimes 
committed between 10pm and 3:59am)? Save as a string variable called 
peak_night_crime_location.
'''

filtered_hours = crime_data[(crime_data['hour_occured']>= 22) | (crime_data['hour_occured'] < 4)]

peak_night_crime_location = (
    filtered_hours.groupby('area_name')
    .size()
    .sort_values(ascending = False)
    .index
    .astype('str')[0])

'''
Question 3: Identify the number of crimes committed against victims of different 
age groups. Save as a pandas Series called victim_ages, with age group labels 
"0-17", "18-25", "26-34", "35-44", "45-54", "55-64", and "65+" as the index and
the frequency of crimes as the values.
'''

def age_category(i):
    if i < 18:
        return '0-17'
    elif  18 <= i < 26:
        return "18-25"
    elif 26 <= i < 35:
        return "26-34"
    elif 35 <= i < 45:
        return "35-44"
    elif  45 <= i < 55:
        return "45-54"
    elif 55 <= i < 65:
        return "55-64"
    else:
        return "65+"

crime_data['age_group'] = crime_data['vict_age'].astype('int').apply(age_category)

victim_ages = crime_data.age_group.value_counts()
        
