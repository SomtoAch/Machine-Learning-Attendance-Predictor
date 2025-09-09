import getVariableData, get_pl_data
import pandas

# returns matchups = [{'teams': (home, away), 'home score': int, 'away score': int, 'draws': int, 'games played':int, 'scores': [(home, away), (), ...]}, {}...]

matchups = []

matchups_2005 = get_pl_data.gen_matchup_sheet('2005')
matchups_2004 = get_pl_data.gen_matchup_sheet('2004')


matchups_lists = [matchups_2005, matchups_2004]

for matchups_list in matchups_lists:

    teams=[]
    home_wins=[]
    away_wins=[]
    draws = []
    games_played=[]
    sum_scores_list=[]
    df = None

    filename = matchups_list[1]
    matchups_list = matchups_list[0]

    teams = [dic['teams'] for dic in matchups_list]
    home_wins = [dic['home_wins'] for dic in matchups_list]
    away_wins = [dic['away_wins'] for dic in matchups_list]
    draws = [dic['draws'] for dic in matchups_list]
    games_played = [dic['games_played'] for dic in matchups_list]
    sum_scores_list = []
    for dic in matchups_list:
        sum_scores = [0,0]

        for item in dic['scores']:

            sum_scores[0] += int(item[0])
            sum_scores[1] += int(item[1])

        sum_scores_list.append(tuple(sum_scores))

    df = pandas.DataFrame({'Teams': teams, 'Home Wins': home_wins, 'Away Wins': away_wins, 'Draws': draws, 'Games Played': games_played, 'Sum. scores': sum_scores_list})

    df.to_csv(filename)

    print(f'{filename} matchups done')