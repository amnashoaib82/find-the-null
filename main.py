import sqlite3
import pandas as pd

conn = sqlite3.connect('mavericks.db')
cursor = conn.cursor()

null_values_df = pd.read_sql_query("SELECT * FROM Team WHERE team_name IS NULL OR points_scored IS NULL;", conn)
print(null_values_df)

distinct_conferences_df = pd.read_sql_query("SELECT DISTINCT conference FROM Team;", conn)
print(distinct_conferences_df)

ordered_points_df = pd.read_sql_query("SELECT * FROM Team ORDER BY points_scored DESC;", conn)
print(ordered_points_df)

group_by_conference_df = pd.read_sql_query("""
SELECT conference, COUNT(*) AS total_teams, AVG(points_scored) AS avg_points, SUM(wins) AS total_wins
FROM Team
WHERE points_scored IS NOT NULL
GROUP BY conference
ORDER BY total_wins DESC;
""", conn)
print(group_by_conference_df)

aggregate_df = pd.read_sql_query("SELECT COUNT(*) AS total_teams, SUM(wins) AS TotalWins, MIN(points_scored) AS MinPoints, MAX(points_scored) AS MaxPoints, AVG(points_scored) AS AvgPoints FROM Team WHERE points_scored IS NOT NULL;", conn)
print(aggregate_df)

conn.close()
