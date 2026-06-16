
import pandas as pd
import numpy as np

# Setup connection with database
# And display all tables inside the database
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)

tables = pd.read_sql("""SELECT *
                     FROM sqlite_master
                     WHERE type='table';""", conn)
print(tables)

# Check the Team_Id of CSK
team = pd.read_sql("""SELECT * FROM Team""", conn)

print(team)

# Check Season_Id for the tournament in year 2015
season = pd.read_sql("""SELECT * FROM Season""", conn)

print(season)

# Fetch details of all matches played by CSK in year 2015
csk_matches_2015 = pd.read_sql("""SELECT Match_Id, Team_2 as Away_Team, Toss_Winner, Match_Winner
                               FROM Match
                               WHERE Team_1 =
                               (SELECT Team_1
                               FROM Match
                               WHERE Team_1 == 3 and Season_Id == 8)""", conn)

print("Matches won by CSK as a Home Team in Year 2015")
print(csk_matches_2015)

# Fetch details of all matches won by CSK in year 2015
csk_wins = pd.read_sql("""SELECT *
                       FROM Match
                       WHERE Match_Winner == 3 AND Season_Id == 8""", conn)
print("Matches won by CSK as a Home Team in Year 2015")
print(csk_wins)

# Fetch details of all the matches
# where batsman score more 5 in year 2015
match_runs = pd.read_sql("""SELECT Match_Id, Runs_Scored as Total_Runs, Innings_No
                         FROM Batsman_Scored
                         WHERE Total_Runs > 5 AND Match_Id IN
                         (SELECT Match_iD
                         FROM Match
                         WHERE Season_Id == 8)""", conn)

print("Matches with more than 5 runs scored in the Year 2015")
print(match_runs)

# Fetch details of matches played in year 2015
# Where Total Runs Scored were higher than average scored runs
avg_runs = pd.read_sql("""SELECT Match_Id, Runs_Scored as Total_Runs, Innings_No
                        FROM Batsman_Scored
                        WHERE Innings_No == 1 AND Runs_Scored >
                        (SELECT AVG(Runs_Scored)
                        FROM, Batsman_Scored)""", conn)

print("Matches with more runs scored total than average scored runs")
print(avg_runs)

