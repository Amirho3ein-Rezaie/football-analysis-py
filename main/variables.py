from analysis import goal, leagues, standings, teams, home_away, seasons
from analysis.tools import select_league, select_season, select_res_match

# varialbes
DEBUG = True
TEST_DATASET_NAME = "leagues.csv"

GO_BACK_OPTION = 0

ANALYSIS = [
    "League Overview",
    "League Standings",
    "Team Performance",
    "Home & Away Performance",
    "Goal Statistics",
    "Season Comparison",
    "Predictions",
    "First Half",
]
SUB_ANALYSIS = [
    # 1. League Overview
    [
        "Number Result Matches (Number)",  # Number of matches won by home teams.
        "League Goals Comparison (all leagues)",  # Comparison of average goals per match across seasons.
        "League Goals Comparison (one league)",  # Comparison of average goals per match across season.
    ],
    # 2. League Standings
    [
        "Team Rankings",  # Ranking of teams based on their points.
    ],
    # 3. Team Performance
    [
        "Wins, Draws and Losses",  # Comparison of wins, draws and losses for each team.
        "Teams Performance Overview",  # Average points, Average goals, Average goals earned per match by each team.
        "Teams Performance Comparison",  # Comparison of overall performance between teams.
    ],
    # 4. Home & Away Performance
    [
        "Home vs Away Results",  # Comparison of teams' results at home and away.
        "Home Performance Rankings",  # Ranking of teams based on their home performance.
        "Away Performance Rankings",  # Ranking of teams based on their away performance.
    ],
    # 5. Goal Statistics
    [
        "Highest Scoring Matches",  # Matches with the highest total number of goals.
        "League Goal Distribution",  # Distribution of goals scored across one league matches.
        "Team Goal Distribution",  # Distribution of goals scored across one team matches.
    ],
    # 6. Season Comparison
    [
        "Team Performance Across Seasons",  # Comparison of team performance across different seasons.
        "Team Ranking Changes Across Seasons",  # Changes in team rankings across different seasons.
    ],
    # 7. Predictions
    [
        "Favorite Prediction Accuracy",  # Measures how often the team with the lowest pre-match odds wins.
        "Draw Prediction Accuracy",  # Measures how often matches predicted as draws actually end in a draw.
        "Match Outcome Prediction Accuracy",  # Measures the overall accuracy of predicting home wins, draws, and away wins.
    ],
    # 8. First half
    [
        "First Half Results",  # Analyzes the number of home wins, draws, and away wins in the first half.
        "First Half Goal Distribution",  # Analyzes the frequency distribution of goals scored in the first half.
        "First Half Team Performance",  # Evaluates teams' performance based on their first-half results.
        "First Half vs Full Time Results",  # Compares match results at half-time with final match results.
        "First Half Goal Comparison",  # Compares the average number of first-half goals across leagues.
    ],
]
FUNC_LIST = [  # test list in dev will be full of functions
    # 1. League Overview
    [
        lambda: leagues.match_res(select_league(), select_season(), select_res_match()),
        lambda: leagues.league_goal_comparison_seasons(),
        lambda: leagues.league_goal_comparison_season(select_season()),
    ],
    # 2. League Standings
    [
        lambda: standings.team_ranking(select_league(), select_season()),
    ],
    # 3. Team Performance
    [
        lambda: teams.team_win_draw_lose_compare(select_season()),
        lambda: teams.average_stats(select_season()),
        lambda: teams.performance_compare(select_season()),
    ],
    # 4. Home & Away Performance
    [
        lambda: home_away.home_away_result(select_season(), select_league()),
        lambda: home_away.home_performance_ranking(select_season(), select_league()),
        lambda: home_away.away_performance_ranking(select_season(), select_league()),
    ],
    # 5. Goal Statistics
    [
        lambda: goal.top_scoring_matches(select_season(), select_league(), head=10),
        lambda: goal.league_goal_distribution(select_season(), select_league()),
        lambda: goal.team_goal_distribution(select_season(), select_league()),
    ],
    # 6. Season Comparison
    [
        lambda: seasons.team_performance_in_leagues(select_league()),
        lambda: seasons.team_across_seasons(select_league()),
    ],
    # 7. Predictions
    [
        "Favorite Prediction Accuracy",
        "Draw Prediction Accuracy",
        "Match Outcome Prediction Accuracy",
    ],
    # 8. First half
    [
        "First Half Results",
        "First Half Goal Distribution",
        "First Half Team Performance",
        "First Half vs Full Time Results",
        "First Half Goal Comparison",
    ],
]
