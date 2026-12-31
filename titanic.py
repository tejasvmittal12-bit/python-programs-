from pstats import Stats

import pandas as pd
import numpy as np      
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Titanic Dataset.csv')
data.head(5)

data.dtypes

data.isnull().sum

mean_age = np.mean(data['Age'])
print("Mean Age of Passengers is - ", mean_age)

mean_fare = np.mean(data['Fare'])
print("Mean Fare is - ", mean_fare)

median_age = np.median(data['Age'])
print("Median Value Of Age is - ", median_age)

median_fare = np.median(data['Fare'])
print("Median Value Of Fare is - ", median_fare)

mode_age = Stats.mode(data['Age'])
print("Mode Value Of Age is - ", mode_age)

mode_class = Stats.mode(data['Pclass'])
print("Mode Value Of Pclass is - ", mode_class)

mode_gender = data['Gender'].value_counts().index[0]
print("Mode Of Value Gender - ", mode_gender)