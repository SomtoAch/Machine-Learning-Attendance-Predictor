import pandas as pd
from os import listdir

matchup_csvs = listdir('C:/Users/somto/Documents/Machine Learning/work/matchups')

for matchup_csv in matchup_csvs:

    matchup_df = pd.read_csv('work/matchups/'+matchup_csv)

    matchup_df.drop('Unnamed: 0.1', axis = 1,inplace = True)
    matchup_df.drop(matchup_df.columns[0], axis = 1,inplace = True)

    matchup_df.to_csv('work/matchups/'+matchup_csv)