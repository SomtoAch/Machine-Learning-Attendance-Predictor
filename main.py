import matplotlib.pyplot
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import matplotlib

df_2009 = pd.read_csv('2009_season.csv')
df_2010 = pd.read_csv('2010_season.csv')
df_2011 = pd.read_csv('2011_season.csv')
df_2012 = pd.read_csv('2012_season.csv')
df_2013 = pd.read_csv('2013_season.csv')
df_2014 = pd.read_csv('2014_season.csv')
df_2015 = pd.read_csv('2015_season.csv')
df_2016 = pd.read_csv('2016_season.csv')
df_2017 = pd.read_csv('2017_season.csv')
df_2018 = pd.read_csv('2018_season.csv')
df_2019 = pd.read_csv('2019_season.csv')
df_2020 = pd.read_csv('2020_season.csv')
df_2021 = pd.read_csv('2021_season.csv')
df_2022 = pd.read_csv('2022_season.csv')
df_2023 = pd.read_csv('2023_season.csv')

big_df = pd.concat([df_2009, df_2010, df_2011, df_2012, df_2013, df_2014, df_2015, df_2016, df_2017, df_2018, df_2019, df_2020, df_2021, df_2022, df_2023], ignore_index=True)

big_df.drop('Unnamed: 0', axis=1, inplace=True)

big_df['Attendance'] = big_df['Attendance'].fillna(0)

X = big_df[['Capacity', 'Travel duration between stadiums']]

y = big_df['Attendance']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

lr = LinearRegression()
lr.fit(X_train, y_train)

y_pred = lr.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
intercept=lr.intercept_

print(r2, mae, mse, intercept)                   