import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df =pd.read_csv(r"C:\Users\Pc\OneDrive - University of Jeddah\Desktop\911.csv")

print(df.head())
print(df.info())

#the top 5 zipcodes for 911 calls
print(df['zip'].value_counts().head(5))

#the top 5 townships in time
print(df['timeStamp'].value_counts().head(5))

#the top 5 townships (twp)
print(df['twp'].value_counts().head(5))
#Unique Emergency Types
print(df['title'].nunique())

# create new column from the titles column they are Reasons/Departments contains EMS, Fire, and Traffic
df['Reason']=df['title'].apply(lambda title:title.split(':')[0])
print (df)

#the most common Reason for a 911 call based off of this new column:
print(df['Reason'].value_counts())

#Now we will use seaborn to create a countplot of 911 calls by Reason:
sns.countplot(x='Reason',data=df)
plt.show()

#What is the data type of the objects in the timeStamp column? .. it is string
print(type(df['timeStamp'].iloc[0]))

#convret the column from string to DateTime:
df['timeStamp'] = pd.to_datetime(df['timeStamp'])
#represent the first entry or row in the timeStamp column
time =df['timeStamp'].iloc[0]
time.hour
print(time)
print(time.year)
#create new 3 columns called Hour ,Month and Day of week
df['Hour']=df['timeStamp'].apply(lambda time:time.hour)
df['Month']=df['timeStamp'].apply(lambda time:time.month)
df['Day of week']=df['timeStamp'].apply(lambda time:time.dayofweek)

print(df['Hour'])
print(df['Month'])
print(df['Day of week'])

print(df.head())

#Day of weak is an integer 0-6 Use map()
dmap = {0:'Mon',1:'Tue',2:'Wed',3:'Thu',4:'Fri',5:'Sat',6:'Sun'}
df['Day of week']=df['Day of week'].map(dmap)
print(df['Day of week'])
#show the Reason in Day of week
sns.countplot(x='Day of week',data=df,hue='Reason')
plt.legend(bbox_to_anchor=(1.05,1),loc=2,borderaxespad=0.)
plt.show()

#show the Reason in Month
sns.countplot(x='Month',data=df,hue='Reason')
plt.legend(bbox_to_anchor=(1.05,1),loc=2,borderaxespad=0.)
plt.show()

#To calculate the number of non-missing records in each month.
byMonth = df.groupby('Month').count()
print(byMonth)

#create a liner fit on the number of calls per month.
sns.lmplot(x='Month',y='twp',data=byMonth.reset_index())
plt.show()

#Create a new column  called Date...counts of 911 calls each Date
t=df['timeStamp'].iloc[0]
df['Date']=df['timeStamp'].apply(lambda t:t.date())
print(df.head())

#Now groupby this Date column with count() aggregate and create plot of counts 911 calls.
df.groupby('Date').count()['lat'].plot()
#improve distrpuion plotc
plt.tight_layout()
plt.show()

#Now recreate this plot but create 3 separate plots with each plot representing a reason for the 911 call:
df[df['Reason']=='Traffic'].groupby('Date').count()['lat'].plot()
plt.title('Traffic')
plt.tight_layout()
plt.show()

df[df['Reason']=='Fire'].groupby('Date').count()['lat'].plot()
plt.title('Fire')
plt.tight_layout()
plt.show()

df[df['Reason']=='EMS'].groupby('Date').count()['lat'].plot()
plt.title('EMS')
plt.tight_layout()
plt.show()

#Create heatmaps with seaborn and data.
hour = df.groupby(['Day of week', 'Hour']).count()['Reason'].unstack()

print(df.columns)
plt.figure(figsize=(12,6))
sns.heatmap(hour, cmap='viridis')
plt.show()
sns.clustermap(hour, cmap='viridis')
plt.show()

#same plots and operations shows the Month as the column
dayMonth = df.groupby(['Day of week','Month']).count()['Reason'].unstack()
dayMonth.head()

sns.heatmap(dayMonth, cmap='viridis')
plt.show()

sns.clustermap(dayMonth,cmap='viridis')
plt.show( )


















