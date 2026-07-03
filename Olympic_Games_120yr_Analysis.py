# Import Libraries
import io
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import logger_setup
import logging
import mplcursors

# Create buffer
buffer = io.StringIO()

# Load Data & Read And EDA
logging.info("Olympic Data Analysis has Started...")
df = pd.read_csv('./Raw Dataset/athlete_events.csv')
logging.info(f"Data Shape: {df.shape}")
logging.info(f"Data Top 5 Sample:\n {df.head()}")
logging.info(f"Data Bottom 5 Sample:\n {df.tail()}")

# df.info() - Store the info directly to logs rather than console through store the info into buffer
df.info(buf=buffer)

# Extract the info from the buffer and store it in string
info_string = buffer.getvalue()

# Show the result directly to the logs
logging.info(f"Olympic Data Information:\n {info_string}")

logging.info(f"Olympic Data Summary:\n {df.describe()}")

logging.info(f"Olymic Data contains null/NAN Values:\n {df.isnull().sum()}")

logging.info(f"Olymic Data contains how many dulplicates: {df.duplicated().sum()}")

logging.info(f"Number of Sports: {df['Sport'].nunique()}")

logging.info(f"Time Duration: {df['Year'].min()} to {df['Year'].max()}")

logging.info(f"Medal Counts:\n {df['Medal'].value_counts()}")

logging.info("Olympic Data Analysis Completed !")
logging.info("="*100)

# Data Cleaning.
logging.info("Olympic Data Cleaning has Started...")

df['Medal'] = df['Medal'].fillna('None')
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Height'] = df['Height'].fillna(df['Height'].median())
df['Weight'] = df['Weight'].fillna(df['Weight'].median())
df = df.drop_duplicates()
logging.info(f"Data Shape after deleting duplicates: {df.shape}")

logging.info("Olympic Data Cleaning Completed !")
logging.info("="*100)

# Analysis the Some relevant Questions regarding the olympic dataset
""""
Q.1 - How is the trend of Medals count of different countries (Like India)?
Q.2 - Gender Participation trend?
Q.3 - Which are the top 10 countries as per medal counts?
Q.4 - How is the height and weight changes according to the different Sports?
Q.5 - How is the trend of change in average age of medal winner? 
"""

# Analyzing the dataset and Understand the Changes in Olympic:
# Q.1 -  India's medal count trend over years:
medals = df[df['Medal'] != 'None']
country_medals = medals.groupby(['NOC', 'Year']).size().reset_index(name='Medal_Count')
india = country_medals[country_medals['NOC'] == 'IND']
logging.info(f"India Medal Tally:\n {india}")
# Create Graph
plt.figure(figsize=(10,5))
line = plt.plot(india['Year'], india['Medal_Count'], marker='o', color='darkgreen')

# Tooltip Activator
cursor = mplcursors.cursor(line,hover=True)
@cursor.connect("add")
def on_add(sel):
    current_index = int(sel.index)
    year = india['Year'].iloc[current_index]
    medals_count = india['Medal_Count'].iloc[current_index]
    sel.annotation.set_text(f"Year: {year} \n Medals: {medals_count}")

plt.title("India's Medal Count Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Medals")
plt.tight_layout()
plt.savefig("./Graph/India_medal_trend.png")
plt.show()


# Q.2 - Gender participation trend:
gender_trend = df.groupby(['Year', 'Sex'])['ID'].nunique().reset_index()

# Create Graph
plt.figure(figsize=(10,6))
lineplot = sns.lineplot(data=gender_trend, x='Year', y='ID', hue='Sex')

# Tooltip Activator
cursor = mplcursors.cursor(lineplot,hover=True)
@cursor.connect("add")
def on_add(sel):
   # X aur Y coordinates se direct real values nikalenge
    year_val = int(round(sel.target[0]))
    athletes_val = int(round(sel.target[1]))
    
    # Year filter karke exact gender match karenge data se
    possible_rows = gender_trend[(gender_trend['Year'] == year_val) & (gender_trend['ID'] == athletes_val)]
    
    if not possible_rows.empty:
        gender_val = possible_rows['Sex'].values[0]
    else:
        gender_val = "Unknown"
        
    sel.annotation.set_text(f"Year: {year_val}\nGender: {gender_val}\nAthletes: {athletes_val}")
    
plt.title("Gender participation trend over Olympic Year")
plt.ylabel("Number of Athletes")
plt.tight_layout()
plt.savefig("./Graph/gender_trend.png")
plt.show()

# Q.3 - Top 10 countries by total medals (all-time): 
top_countries = medals.groupby('NOC').size().sort_values(ascending=False).head(10)

# Crate Graph
plt.figure(figsize=(8,6))
top_countries.plot(kind='bar', color='gold')
plt.title("Top 10 Countries by Total Medals ")
plt.ylabel("Medal Count")
plt.tight_layout()
plt.savefig('./Graph/top_countries_medals.png')
plt.show()

# Q.4 -  Height distribution by sport: 
sports = ['Basketball','Gymnastics','Weightlifting','Swimming']
subset = df[df['Sport'].isin(sports)]

# Create Graph
plt.figure(figsize=(9,6))
sns.boxplot(data=subset, x='Sport', y='Height')
plt.title("Atheletes Height distribution by Sport")
plt.tight_layout()
plt.savefig('./Graph/height_by_sport.png')
plt.show()


# Q.5 -  Average age of medal winners over time: 
medal_age = medals.groupby('Year')['Age'].mean().reset_index()

# Create Graph
plt.figure(figsize=(10,5))
plt.plot(medal_age['Year'], medal_age['Age'], color='purple', marker='o')
plt.title("Average Age of Medal Winners Over Time in Olympic")
plt.tight_layout()
plt.savefig('./Graph/winner_medal_age_trend.png')
plt.show()

