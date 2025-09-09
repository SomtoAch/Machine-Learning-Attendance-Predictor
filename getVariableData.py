import pandas
import requests
from datetime import date
# listdir creates a list containing all filenames within the specified directory (absolute path needed)
# remove deletes the specified file (absolute path)
from os import listdir, remove
import get_pl_data

with open('googlekey.txt', 'r') as file:
    googlekey = file.read()

def insert_distance_and_duration():

    '''Iterates through every csv in the 'work' directory adds 2 columns for the distance and travel duration between the home and away stadiums for each fixture, and moves them out of the work directory when done editing them. For each fixture in the csv the function takes the the home and away clubs' names and uses them to locate the corresponding stadium and city in the 'teams.csv' file. The home and away stadiums are then used as parameters for a HTTP request to Google's Google Maps Distance Matrix API. The home stadium is used as the destination and the away stadium the origin. From the data returned in the HTTP response returned by the API, the function puuls the driving/ road distance between the stadiums, and the estimated travel duration to drive from origin to destination. The distances and durations for the fixtures in each sheet are then used to create 2 new columns for the sheet where they are stored. 

    '''


    # load sheet containing information on clubs' home grounds
    teams_csv = pandas.read_csv('teams.csv', encoding='utf-8-sig')

    path = 'C:/Users/somto/Documents/Machine Learning'
    workpath = 'C:/Users/somto/Documents/Machine Learning/work'

    # list of season fixture data files
    queue = listdir(workpath)

    # for each filename in the list of filenames
    for sheet in queue:
        # turns the file into a dataset
        csv = pandas.read_csv('work/'+sheet)

        # these lists will store data for one season at a time. on the other side of the for loop the data will be used to create 2 new rows in the season's csv file
        distances_between_stadiums = []
        travel_durations_between_stadiums = []

        # goes through fixture sheet top to bottom
        for i in range(len(csv)):

            # pull data from sheet based on the current i value and the column names
            #2024-09-20
            home_team = csv.loc[i]['Home Team']
            away_team = csv.loc[i]['Away Team']
            fixture_year = int(csv.loc[i]['Match Date'][0:4])
            fixture_month = int(csv.loc[i]['Match Date'][5:7])
            fixture_season = fixture_year if fixture_month > 6 else fixture_year - 1

            print(home_team, away_team, fixture_year)

            # filters the teams csv to ony show stadiums that were closed after the season of the fixture currently in focus, or that were never closed
            filtered_teams_csv = teams_csv[(teams_csv['Closed'] > fixture_season) | (teams_csv['Closed'].isnull())]

            # filters the filtered csv that shows all stadiums that were open on the date of the fixture, to show only the stadium of the home team
            # we reset the index because the rows that remain after filtering keep their previous indices, which makes it hard to locate the first(only) row
            home_team_row = filtered_teams_csv[(filtered_teams_csv['Club'] == home_team)]
            home_team_row.reset_index(inplace=True)

            # filters the filtered csv that shows all stadiums that were open on the date of the fixture, to show only the stadium of the away team
            away_team_row = filtered_teams_csv[(filtered_teams_csv['Club'] == away_team)]
            away_team_row.reset_index(inplace=True)

            # home_team_row.loc[0]['Stadium'] gets the name of the stadium of the club we have isolated, and home_team_row.loc[0]['Location'] gets the stadiums city
            home_team_stadium_location = (home_team_row.loc[0]['Stadium']+', '+home_team_row.loc[0]['Location'])
            away_team_stadium_location = (away_team_row.loc[0]['Stadium']+', '+away_team_row.loc[0]['Location'])

            # make a http request to the Google Maps Distance Matrix API with the away team stadium as the origin and the home stadium as the destination and saves the reponse as a variable
            r = requests.get(f'https://maps.googleapis.com/maps/api/distancematrix/json?units=metric&origins={away_team_stadium_location}&destinations={home_team_stadium_location}&key={googlekey}')
            print(r.json())

            # pull the distance and duration from the Distance Matrix API request's response
            distance = r.json()['rows'][0]['elements'][0]['distance']['value']
            duration = r.json()['rows'][0]['elements'][0]['duration']['value']

            print(distance, duration)

            # append the distance and duration to their respective sheet level lists. They are connected to their respective fixture by index
            distances_between_stadiums.append(distance)
            travel_durations_between_stadiums.append(duration)

        # Turn the sheet's duration and distance lists into 2 new columns 
        csv['Distance between stadiums'] = distances_between_stadiums
        csv['Travel duration between stadiums'] = travel_durations_between_stadiums

        # stop duplicate idices
        csv.reset_index(inplace=True)

        csv.drop('Unnamed: 0', inplace=True, axis = 1)
        csv.drop(csv.columns[0], inplace=True, axis = 1)

        # save df as a csv in the root directory
        csv.to_csv(sheet)

        # delete the original sheet in the work directory
        remove('work/'+sheet)

def insert_weekend():
    
    # load sheet containing information on clubs' home grounds
    teams_csv = pandas.read_csv('teams.csv', encoding='utf-8-sig')

    path = 'C:/Users/somto/Documents/Machine Learning'
    workpath = 'C:/Users/somto/Documents/Machine Learning/work'

    # list of season fixture data files
    queue = listdir(workpath)

    # for each filename in the list of filenames
    for sheet in queue:
        # turns the file into a dataset
        df = pandas.read_csv('work/'+sheet)

        weekend = []

        print('Working on '+sheet)

        for i in range(len(df)):

            match_date_array = df.loc[i]['Match Date'].split('-')
            year = int(match_date_array[0])
            month = int(match_date_array[1])
            day = int(match_date_array[2])

            match_date = date(year, month, day)

            is_weekend = True if match_date.weekday() == 5 or match_date.weekday() == 6 else False

            weekend.append(is_weekend)

        df['Weekend'] = weekend

        df.to_csv(sheet)

        print('Finished working on '+ sheet)

        remove('work/'+sheet)

def insert_stadium_capacity():
    # load sheet containing information on clubs' home grounds
    teams_df = pandas.read_csv('teams.csv', encoding='utf-8-sig')

    path = 'C:/Users/somto/Documents/Machine Learning'
    workpath = 'C:/Users/somto/Documents/Machine Learning/work'

    # list of season fixture data files
    queue = listdir(workpath)

    # for each filename in the list of filenames
    for sheet in queue:
        # turns the file into a dataset
        df = pandas.read_csv('work/'+sheet)

        capacities = []

        for i in range(len(df)):

            stadium = df.loc[i]['Stadium'].split(', ')[0]

            print(stadium)

            filtered_teams = teams_df[(teams_df['Stadium'] == stadium)]
            filtered_teams.reset_index(inplace=True)
            # filtering a dataframe still returns a dataframe. this df should have just one entry, as no two rows in teams.csv should share the same stadium, we select the first and only row and get its capacity
            stadium_capacity = filtered_teams.loc[0]['Capacity']

            print(stadium_capacity)
            capacities.append(stadium_capacity)

        df['Capacity'] = capacities

        df.drop('Unnamed: 0', axis=1, inplace=True)

        df.to_csv(sheet)

        remove('work/'+sheet)

def insert_ap_diff_into_matchups():

    # get all the matchup csv files from the work/matchups folder and put their filenames all into a list
    worklist = listdir('C:/Users/somto/Documents/Machine Learning/work/matchups')

    # iterate through the files
    for matchup_file in worklist:


        ap_diff_list = []

        print(matchup_file)

        # turn the matchup file currently in focus into a dataframe
        # the matchup files contain a row for each pairing of teams that season, and the outcomes of the teams' 2 games against each other that season
        df = pandas.read_csv('work/matchups/'+matchup_file)

        # iterate through each row of the dataframe and calculate the ap diff for the 2 teams on that row
        # store the calculated ap diffs in a list called ap_diff_list
        # it is linked with the dataframe by it s index
        for i in range(len(df)):
            team_1_points = (int(df.loc[i]['Home Wins'])*3 + int(df.loc[i]['Draws']))/ int(df.loc[i]['Games Played'])
            team_2_points = (int(df.loc[i]['Away Wins'])*3 + int(df.loc[i]['Draws']))/ int(df.loc[i]['Games Played'])

            ap_diff = abs(team_1_points - team_2_points)
            ap_diff_list.append(ap_diff)

        # create a column called AP Diff in the matchups df and assign it ap_diff_list
        df['AP Diff'] = ap_diff_list

        # finally remove the 'Unnamed: 0' column, turn the modified df back into a csv, save it in the root folder and remove the version in the work folder
        df.drop('Unnamed: 0', axis=1, inplace=True)
        df.to_csv(matchup_file)

        remove('work/matchups/'+matchup_file)

        df = None

def insert_competitiveness():
    
    # the names of the directories containing the matchup sheets and the season sheets
    # create lists of the filenames in each directory
    matchups_0 = listdir('C:/Users/somto/Documents/Machine Learning/work/matchups')
    seasons_0 = listdir('C:/Users/somto/Documents/Machine Learning/work/seasons')

    # create lists of fliepaths to each file in the matchups and seasons folders
    matchups = [f'work/matchups/{matchup}' for matchup in matchups_0]
    seasons = [f'work/seasons/{season}' for season in seasons_0]

    record_dic = {}

    for season_filepath in seasons:

        if record_dic:
            pass

        # this dictionary will hold team names as keys and a list with the home and away wins as values
        record_dic = {}

        season_index = seasons.index(season_filepath)

        # we need hth data from the 5 years previous to the season in focus. For every position in the matchups and seasons lists, the matchup at that position is from the season 5 years prior. We take that matchup file and the 4 after it
        relevant_matchups = [matchups[season_index + 4], matchups[season_index + 3], matchups[season_index + 2], matchups[season_index + 1], matchups[season_index]]

        # create dataframes for the season and the relevant matchups
        season_df = pandas.read_csv(season_filepath)
        matchup_0_df = pandas.read_csv(relevant_matchups[0])
        matchup_1_df = pandas.read_csv(relevant_matchups[1])
        matchup_2_df = pandas.read_csv(relevant_matchups[2])
        matchup_3_df = pandas.read_csv(relevant_matchups[3])
        matchup_4_df = pandas.read_csv(relevant_matchups[4])

        season_df['AP Diff'] = [0]*len(season_df)

        # concatenate the 5 relevant matchups into 1 big matchup
        big_matchups = pandas.concat([matchup_0_df, matchup_1_df, matchup_2_df, matchup_3_df, matchup_4_df], ignore_index=True)
        big_matchups.drop('Unnamed: 0', axis=1, inplace=True)
        print(big_matchups)

        for r in range(len(big_matchups)):

            # select the rth row and isolate the names of the home and away teams
            row = big_matchups.loc[r]

            row_home_team = row['Teams'][1:-1].split(', ')[0][1:-1]
            row_away_team = row['Teams'][1:-1].split(', ')[1][1:-1]

            row_home_record = int(row['Home Wins'])
            row_away_record = int(row['Away Wins'])

            draws = int(row['Draws'])

            games_played = int(row['Games Played'])

            # if this combination of teams is already in record_dic, add the new ap diff from the row in focus to the current ap diff and find the average
            if (f'{row_home_team}, {row_away_team}') in record_dic.keys():
                record_dic[f'{row_home_team}, {row_away_team}'][0] += row_home_record
                record_dic[f'{row_home_team}, {row_away_team}'][1] += row_away_record
                record_dic[f'{row_home_team}, {row_away_team}'][2] += draws
                record_dic[f'{row_home_team}, {row_away_team}'][3] += games_played

            # else make the record of the row in focus the new record for a new key value pair
            else:
                record_dic[f'{row_home_team}, {row_away_team}'] = [row_home_record, row_away_record, draws, games_played]

        for i in range(len(season_df)):
            
            temp_home_team = season_df.loc[i]['Home Team']
            temp_away_team = season_df.loc[i]['Away Team']

            home_team = temp_home_team if temp_home_team < temp_away_team else temp_away_team
            away_team = temp_away_team if temp_away_team > temp_home_team else temp_home_team

            try:
                record = record_dic[f'{home_team}, {away_team}']
            except:
                record = [0,0,0,0]

            # calculate AP Diff

            ahp = (record[0]*3 + record[2]) / record[3] if record[3] != 0 else 0
            aap = (record[1]*3 + record[2]) / record[3] if record[3] != 0 else 0

            season_df['AP Diff'][i] = abs(ahp-aap)

        try:
            season_df.drop('Unnamed: 0', axis=1, inplace=True)
        except:
            pass

        # seasons_0 contains just filenames
        season_df.to_csv(seasons_0[season_index])


# function to insert the average of both team's goals for over the past 5 years into each row in each season file
def insert_sum_goals():

    seasons_filenames = listdir('C:/Users/somto/Documents/Machine Learning/work/seasons')

    for filename in seasons_filenames:

        stem_season_df = pandas.read_csv('work/seasons/'+filename)
        teams_dic = {}
        for i in range(len(stem_season_df)):
            row = stem_season_df.loc[i]
            if row['Home Team'] not in teams_dic.keys():
                teams_dic[row['Home Team']] = 0
            
            if row['Away Team'] not in teams_dic.keys():
                teams_dic[row['Away Team']] = 0

            if i>25:
                break

        teams_dic = get_pl_data.get_goal_diff(int(filename[0:4]), teams_dic)
        print(teams_dic)

        GD_list = []

        for r in range(len(stem_season_df)):
            row = stem_season_df.loc[r]

            GD_list.append(teams_dic[row['Home Team']] + teams_dic[row['Away Team']])

        stem_season_df['5Y GD'] = GD_list

        stem_season_df.drop('Unnamed: 0', axis=1, inplace=True)
        stem_season_df.to_csv(filename)

def main():
    insert_sum_goals()

while __name__ == '__main__':
    main()