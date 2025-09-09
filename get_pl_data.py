
###############
# program that contains the function getPLData()
# this function takes as input the year that the season you would like data for started in
# it returns a list that contains for all 380 fixtures the home and away teams, the KO time, match date, stadium, and attendance



from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import numpy

# the url for the pages that contain the fixtures for particular seasons are identical, except for a little code within the url called the se. This dictionary contains the se codes for the fixture pages for each season
fixture_page_codes = {'2024': '719','2023':'578', '2022': '489', '2021':'418', '2020': '363', '2019': '274', '2018': '210', '2017': '79', '2016': '54', '2015':'42', '2014': '27', '2013': '22', '2012': '21', '2011': '20', '2010': '19', '2009': '18', '2008': '17', '2007': '16', '2006': '15', '2005': '14', '2004': '13', '2003': '12', '2002': '11', '2001': '10', '2000': '9', '1999': '8', '1998': '7', '1997': '6', '1996': '5', '1995': '4', '1994': '3', '1993': '2', '1992': '1'}

fm_season_codes = {'2023': 93321, '2022': 74911, '2021': 66342, '2020': 58896, '2019': 46605, '2018': 38308, '2017': 22342, '2016': 14040, '2015': 12115, '2014': 9611, '2013': 9231, '2012': 7864, '2011': 7467,'2010': 7087, '2009': 6707, '2008': 6327, '2007': 5947, '2006': 5567, '2005': 5187, '2004': 4807}

full_names_dic = {'Arsenal': 'Arsenal', 'Everton': 'Everton', 'Brentford': 'Brentford', 'Newcastle': 'Newcastle United', 'Brighton': 'Brighton & Hove Albion', 'Man Utd': 'Manchester United', 'Burnley': 'Burnley', "Nott'm Forest": 'Nottingham Forest', 'Chelsea': 'Chelsea', 'Bournemouth': 'Bournemouth', 'Crystal Palace': 'Crystal Palace', 'Aston Villa': 'Aston Villa', 'Liverpool': 'Liverpool', 'Wolves': 'Wolverhampton Wanderers', 'Luton': 'Luton', 'Fulham': 'Fulham', 'Man City': 'Manchester City', 'West Ham': 'West Ham United', 'Sheffield Utd': 'Sheffield United', 'Spurs': 'Tottenham Hotspur', 'Leeds': 'Leeds United', 'Southampton': 'Southampton', 'Leicester': 'Leicester United', 'Norwich': 'Norwich City', 'Watford': 'Watford', 'West Brom': 'West Bromwich Albion', 'Bournemouth': 'Bournemouth', 'Cardiff': 'Cardiff City', 'Huddersfield': 'Huddersfield Town', 'Swansea': 'Swansea City', 'Stoke': 'Stoke City', 'Hull': 'Hull City', 'Middlesbrough': 'Middlesborough', 'Sunderland': 'Sunderland', 'QPR': 'Queens Park Rangers', 'Wigan': 'Wigan Athletic', 'Reading': 'Reading', 'Bolton': 'Bolton Wanderers', 'Blackburn': 'Blackburn Rovers', 'Blackpool': 'Blackpool', 'Birmingham': 'Birmingham City', 'Portsmouth': 'Portsmouth', 'Derby': 'Derby County', 'Charlton': 'Charlton Athletic', }

# function that takes dates in the 'Sun 19 May 2024' format and changes them to the '2024-05-19' format
def toDate(date_in: str) -> str:

    '''Converts dates from 'Day dd Mon YYYY' format into 'YYYY-MM-DD' format

    Args:
        date_in (str): The date you would like converted. Should be a string and in the form "Sun 19 May 2024"

    Returns:
        str: the formatted date

    '''

    # splits the date string int[Day, dd]
    split_date_in = date_in.split()
    
    yyyy = split_date_in[3]
    mm = '01' if split_date_in[2] == 'Jan' else '02' if split_date_in[2] == 'Feb' else '03' if split_date_in[2] == 'Mar' else '04' if split_date_in[2] == 'Apr' else '05' if split_date_in[2] == 'May' else '06' if split_date_in[2] == 'Jun' else '07' if split_date_in[2] == 'Jul' else '08' if split_date_in[2] == 'Aug' else '09' if split_date_in[2] == 'Sep' else '10' if split_date_in[2] == 'Oct' else '11' if split_date_in[2] == 'Nov' else '12' if split_date_in[2] == 'Dec' else 'error'
    dd = split_date_in[1] if len(split_date_in[1]) == 2 else '0' + split_date_in[1]
    formatted_date = (f'{yyyy}-{mm}-{dd}')

    return formatted_date

def getPLData(season_start: str) -> dict:

    '''Takes a year that a premier league season started in as input, and returns a dictionary containing data on every fixture in that season

        Args:
            season_start(str): The year that the season you would like data on started in

        Returns:
            fixture_details(dict): dictionary containing the home team, away team, ko time, stadium, date, and attendance for each fixture

    '''

    # match the year taken as a parameter with the relevant se code
    se = fixture_page_codes[season_start]

    # setup selenium webdriver, find page for prem fixtures, set implicit wait functionality and duration
    driver = webdriver.Chrome()
    driver.get(f'https://www.premierleague.com/results?co=1&se={se}&cl=-1')
    driver.implicitly_wait(10)

    # find accept cookie button on cookie popup that appears as soon as the page loads, and click it
    # we must put this code in a try block so if the popup doesnt show within 30s the program doesnt crash
    try:
        cookies_BTN = driver.find_element(By.ID, 'onetrust-accept-btn-handler')
        cookies_BTN.click()
    except:
        pass

    # an advert is displayed over the main data, find the close button and click it
    # we must put this code in a try block so if the advert doesnt show within 30s the program doesnt crash
    try:
        advertClose_BTN = driver.find_element(By.ID, 'advertClose')
        advertClose_BTN.click()
    except:
        pass

    # scroll to the bottom of the page to continuously trigger loading of the next fixtures. wait 20 seconds to give time for all the fixtures to load
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(20)

    # the clickable fixtures are organised into divs, all with a class of 'match-fixture'
    # we make a list of all the fixture elements, locating them with their common class name
    fixture_containers_list = driver.find_elements(By.CLASS_NAME, 'match-fixture')

    #lists to store the scraped data in. Related data will have the same index
    home_teams = []
    away_teams = []
    ko_times = []
    match_dates = []
    stadiums = []
    attendances = []

    # iterate through every element in the list
    for fixture_container in fixture_containers_list:
        valid = False
        driver.implicitly_wait(10)

        match_id = str(fixture_container.get_attribute("data-comp-match-item"))
        driver.get("https://www.premierleague.com/match/"+match_id)

        # give time to allow the renderKOContainer and the KO time to load
        time.sleep(1)

        validity_attempts = 0

        while valid == False:

            try:
                validity_attempts = validity_attempts + 1

                # The full names of both teams are stored in spans with both of these classes
                # To only get the elements in both classes, we can make 2 lists from both classes and only take elements in class 1 if they are in class 2
                u_hide_phablet = driver.find_elements(By.CLASS_NAME, 'u-hide-phablet')
                mc_summary__team_name = driver.find_elements(By.CLASS_NAME, 'mc-summary__team-name')
                team_names = [element for element in u_hide_phablet if element in mc_summary__team_name]

                home_team = team_names[0].text
                away_team = team_names[1].text

                #mc-summary__team-name u-hide-phablet

                print(home_team, away_team)

                # the kickoff time is stored in a span with a class of 'renderKOContainer'
                ko_time = driver.find_element(By.CLASS_NAME, 'renderKOContainer').text

                # the fixture date, stadium, attendance, and referee are all stored in seperate divs with a common class of 'mc-summary__info'
                # we create a list of these div elements, selecting them with their common class name
                summary_info_list = driver.find_elements(By.CLASS_NAME, 'mc-summary__info')

                # the date is the first element in the list
                # run it through our toDate() func to turn it into the yyyy-mm-dd format
                match_date = toDate(summary_info_list[0].text)

                # the stadium is the second element in the list
                stadium = summary_info_list[1].text

                # the full text is 'Att: xxxxx', we only want the numbers, which start at index 5 and continue to the end
                attendance = float(str(summary_info_list[2].text[5:]).replace(',', '')) if str(summary_info_list[2].text[5:])[-4] == ',' else numpy.nan

                print(ko_time, match_date, stadium, attendance)

                valid = True if (len(ko_time) == 5 and ko_time[2] == ':' and len(match_date) == 10 and type(attendance) == float) or validity_attempts > 5 else False
            except:
                driver.get("https://www.premierleague.com/match/"+match_id)

        home_teams.append(home_team)
        away_teams.append(away_team)
        ko_times.append(ko_time)
        match_dates.append(match_date)
        stadiums.append(stadium)
        attendances.append(attendance)

        driver.back()

        # we need a time delay before going back to the fixtures page and locating and working on the next fixture, to allow the fixtures to load again
        time.sleep(3)

        

    return {'Home Team': home_teams, 'Away Team': away_teams, 'KO Time': ko_times, 'Match Date': match_dates, 'Stadium': stadiums, 'Attendance': attendances}

def getPLData2(season_start: str) -> dict:

    '''Takes a year that a premier league season started in as input, and returns a dictionary containing data on every fixture in that season

        Args:
            season_start(str): The year that the season you would like data on started in

        Returns:
            fixture_details(dict): dictionary containing the home team, away team, ko time, stadium, date, and attendance for each fixture

    '''

    # match the year taken as a parameter with the relevant se code
    match_id = int(fm_season_codes[season_start])

    # setup selenium webdriver, find page for prem fixtures, set implicit wait functionality and duration
    driver = webdriver.Chrome()
    driver.get(f'https://www.premierleague.com/match/{str(match_id)}')
    driver.implicitly_wait(10)

    # find accept cookie button on cookie popup that appears as soon as the page loads, and click it
    # we must put this code in a try block so if the popup doesnt show within 30s the program doesnt crash
    try:
        cookies_BTN = driver.find_element(By.ID, 'onetrust-accept-btn-handler')
        cookies_BTN.click()
    except:
        pass

    # an advert is displayed over the main data, find the close button and click it
    # we must put this code in a try block so if the advert doesnt show within 30s the program doesnt crash
    try:
        advertClose_BTN = driver.find_element(By.ID, 'advertClose')
        advertClose_BTN.click()
    except:
        pass


    #lists to store the scraped data in. Related data will have the same index
    home_teams = []
    away_teams = []
    ko_times = []
    match_dates = []
    stadiums = []
    attendances = []

    # iterate from 0 to 379
    for num in range(380):
        valid = False
        driver.implicitly_wait(10)

        driver.get(f'https://www.premierleague.com/match/{str(match_id + num)}')

        # give time to allow the renderKOContainer and the KO time to load
        time.sleep(1)

        validity_attempts = 0

        while valid == False:

            try:
                validity_attempts = validity_attempts + 1

                # The full names of both teams are stored in spans with both of these classes
                # To only get the elements in both classes, we can make 2 lists from both classes and only take elements in class 1 if they are in class 2
                u_hide_phablet = driver.find_elements(By.CLASS_NAME, 'u-hide-phablet')
                mc_summary__team_name = driver.find_elements(By.CLASS_NAME, 'mc-summary__team-name')
                team_names = [element for element in u_hide_phablet if element in mc_summary__team_name]

                home_team = team_names[0].text if len(team_names) > 1 else numpy.nan
                away_team = team_names[1].text if len(team_names) > 1 else numpy.nan

                #mc-summary__team-name u-hide-phablet

                print(home_team, away_team)

                # the kickoff time is stored in a span with a class of 'renderKOContainer'
                try:
                    ko_time = driver.find_element(By.CLASS_NAME, 'renderKOContainer').text
                except:
                    ko_time = numpy.nan

                # the fixture date, stadium, attendance, and referee are all stored in seperate divs with a common class of 'mc-summary__info'
                # we create a list of these div elements, selecting them with their common class name
                summary_info_list = driver.find_elements(By.CLASS_NAME, 'mc-summary__info')

                # the date is the first element in the list
                # run it through our toDate() func to turn it into the yyyy-mm-dd format
                match_date = toDate(summary_info_list[0].text) if len(summary_info_list) > 3 else numpy.nan

                # the stadium is the second element in the list
                stadium = summary_info_list[1].text if len(summary_info_list) > 3 else numpy.nan

                # the full text is 'Att: xxxxx', we only want the numbers, which start at index 5 and continue to the end
                attendance = float(str(summary_info_list[2].text[5:]).replace(',', '')) if str(summary_info_list[2].text[5:])[-4] == ',' and len(summary_info_list) > 3 else numpy.nan

                print(ko_time, match_date, stadium, attendance)

                valid = True if (len(ko_time) == 5 and ko_time[2] == ':' and len(match_date) == 10 and type(attendance) == float) or validity_attempts > 5 else False
            except:
                driver.get("https://www.premierleague.com/match/"+str(match_id))

        home_teams.append(home_team)
        away_teams.append(away_team)
        ko_times.append(ko_time)
        match_dates.append(match_date)
        stadiums.append(stadium)
        attendances.append(attendance)

        

    return {'Home Team': home_teams, 'Away Team': away_teams, 'KO Time': ko_times, 'Match Date': match_dates, 'Stadium': stadiums, 'Attendance': attendances}

# i am going to  make another central csv, like teams.csv. It will contain head-to-head scores for all matchups in the past 5 years
def gen_matchup_sheet(season):


    matchups = []

    # what the matchups csv will be called
    filename = f'{season}_matchups.csv'

    # the id of the first game of the season
    match_id = int(fm_season_codes[season])

    # get the page of the first game of the season
    driver = webdriver.Chrome()
    driver.get(f'https://www.premierleague.com/match/{str(match_id)}')
    driver.implicitly_wait(10)

    # find accept cookie button on cookie popup that appears as soon as the page loads, and click it
    # we must put this code in a try block so if the popup doesnt show within 30s the program doesnt crash
    try:
        cookies_BTN = driver.find_element(By.ID, 'onetrust-accept-btn-handler')
        cookies_BTN.click()
    except:
        pass

    # iterate from 0 to 379
    for num in range(380):
        valid = False
        driver.implicitly_wait(10)

        time.sleep(2)

        # each loop the id of the page we get increases by 1
        driver.get(f'https://www.premierleague.com/match/{str(match_id + num)}')

        # classes the elements that contain the team names have in common
        team_name_class_1 = driver.find_elements(By.CLASS_NAME, 'mc-summary__team-name')
        team_name_class_2 = driver.find_elements(By.CLASS_NAME, 'u-hide-phablet')

        teams = [element.text for element in team_name_class_1 if element in team_name_class_2]

        # i want the teams to be in alphabetical order, the home team should be alphanumerically lesser than the away team.
        if teams[0] < teams[1]:
            home_team = teams[0]
            away_team = teams[1]
            order = 1
        else:
            home_team = teams[1]
            away_team = teams[0]
            order = -1

        # i want the scores to be in the same order as the teams.
        score_list = driver.find_element(By.CLASS_NAME, 'mc-summary__score').text.split(' ')
        score_list = score_list[::order]
        home_score = score_list[0]
        away_score = score_list[2]

        result = 'home' if home_score>away_score else 'away' if away_score>home_score else 'draw'

        matchup_exists = False

        for matchup in matchups:
            if matchup['teams'] == (home_team, away_team):
                matchup_exists = True
                matchup['games_played']+=1
                matchup['scores'].append((home_score, away_score))
                if result == 'home':
                    matchup['home_wins'] += 1
                elif result == 'away':
                    matchup['away_wins'] += 1
                elif result == 'draw':
                    matchup['draws'] += 1
                else:
                    print('error')

                break

            # if matchup['teams'] == (away_team, home_team):
            #     matchup_exists = True
            #     matchup['games_played'] += 1
            #     matchup['scores'].append((away_score, home_score))

            #     # we need to reverse the home and away scores and wins because the order of the teams is being reversed
            #     if (result == 'away'):
            #         result = 'home' 
            #     elif (result == 'home'):
            #         result = 'away' 
            #     else:
            #         result = result

            #     if result == 'home':
            #         matchup['home_wins'] += 1
            #     elif result == 'away':
            #         matchup['away_wins'] += 1
            #     elif result == 'draw':
            #         matchup['draws'] += 1
            #     else:
            #         print('error')

            #     break

        if not matchup_exists:
    
            match_report = {'teams': (home_team, away_team), 'home_wins': 1 if result == 'home' else 0, 'away_wins': 1 if result == 'away' else 0, 'draws': 1 if result == 'draw' else 0, 'games_played' : 1, 'scores': [(home_score, away_score)]}

            matchups.append(match_report)

        if num>179:
            pass

        print(str(round((num+1)/380*100))+"% done", end="\r")
        
    print(season + ' done')
    return (matchups, filename)

def get_goal_diff(season_start: int, team_dic: dict):

    season_1 = season_start - 5
    season_2 = season_start - 4
    season_3 = season_start - 3
    season_4 = season_start - 2
    season_5 = season_start - 1

    # the id of the first game of the season
    season_2_id = int(fixture_page_codes[str(season_2)])
    season_3_id = int(fixture_page_codes[str(season_3)])
    season_1_id = int(fixture_page_codes[str(season_1)])
    season_4_id = int(fixture_page_codes[str(season_4)])
    season_5_id = int(fixture_page_codes[str(season_5)])

    season_id_list = [season_1_id, season_2_id, season_3_id, season_4_id, season_5_id]

    # get the page of the first game of the season
    driver = webdriver.Chrome()

    # iterate through the 5 seasons of interest, get data for all teams before moving to the next season
    for season_id in season_id_list:
        driver.get(f'https://www.premierleague.com/tables?co=1&se={str(season_id)}&ha=-1')
        driver.implicitly_wait(10)
        print(season_id)

        # find accept cookie button on cookie popup that appears as soon as the page loads, and click it
        # we must put this code in a try block so if the popup doesnt show within 30s the program doesnt crash
        try:
            cookies_BTN = driver.find_element(By.ID, 'onetrust-accept-btn-handler')
            cookies_BTN.click()
        except:
            pass

        # an advert is displayed over the main data, find the close button and click it
        # we must put this code in a try block so if the advert doesnt show within 30s the program doesnt crash
        try:
            advertClose_BTN = driver.find_element(By.ID, 'advertClose')
            advertClose_BTN.click()
        except:
            pass

        # scroll to the bottom of the page to continuously trigger loading of the next fixtures. wait 20 seconds to give time for all the fixtures to load
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(20)

        # iterate through all teams
        for key in team_dic.keys():
            table = driver.find_element(By.CLASS_NAME, 'league-table__tbody')
            # iterate through rows in table
            for i in range(20):
                row = table.find_element(By.CSS_SELECTOR, f'tr[data-position="{i+1}"]')
                team = row.get_attribute('data-filtered-table-row-name')
                if team == full_names_dic[key]:
                    gd = int(row.find_elements(By.CSS_SELECTOR, 'td')[8].text)
                    team_dic[key] += gd
                    
    return(team_dic)

get_goal_diff(2024, {'Arsenal': 0, 'Brighton': 0, 'Liverpool': 0, "Nott'm Forest": 0, 'Man Utd': 0, 'West Ham': 0})