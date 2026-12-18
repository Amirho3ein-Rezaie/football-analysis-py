from analysis import goal, leagues, standings, teams, home_away, seasons
from analysis.tools import select_league, select_season, select_res_match

# varialbes
DEBUG = True
TEST_DATASET_NAME = "leagues.csv"

GO_BACK_OPTION = 0

ANALYSIS = [
    "League Overview",
    "League Standings",
    "Team Performance Analysis",
    "Home & Away Performance",
    "Goal Statistics",
    # "Team Form Analysis",
    "Season Comparison",
]
SUB_ANALYSIS = [
    # 1. League Overview
    [
        "Matches Played",  # Total number of matches played in the league.
        "Total Goals",  # Total number of goals scored in all matches.
        "Average Goals per Match",  # Average number of goals scored per match.
        "Number Result Matches (Number)",  # Number of matches won by home teams.
        "League Average Goals Comparison (all leagues)",  # Comparison of average goals per match across seasons.
        "League Average Goals Comparison (one league)",  # Comparison of average goals per match across season.
    ],
    # 2. League Standings
    [
        "Team Rankings",  # Ranking of teams based on their points.
    ],
    # 3. Team Performance Analysis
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
    # # 6. Team Form Analysis
    # [
    #     "Recent Match Results",  # Results of each team's most recent matches.
    #     "Wins, Draws and Losses Trend",  # Trend of wins, draws and losses in recent matches.
    #     "Points in Recent Matches",  # Points earned by each team in recent matches.
    #     "Recent Team Form Comparison",  # Comparison of teams based on their recent performance.
    # ],
    # 7. Season Comparison
    [
        "Team Performance Across Seasons",  # Comparison of team performance across different seasons.
        "Team Ranking Changes Across Seasons",  # Changes in team rankings across different seasons.
    ],
]
FUNC_LIST = [  # test list in dev will be full of functions
    # 1. League Overview
    [
        lambda: leagues.total_matches_played(select_league()),
        lambda: leagues.total_goals(select_league(), select_season()),
        lambda: leagues.avrg_total_per_league(select_league(), select_season()),
        lambda: leagues.match_res(select_league(), select_season(), select_res_match()),
        "League Average Goals Comparison (all leagues)",  # Comparison of average goals per match across seasons.
        "League Average Goals Comparison (one league)",  # Comparison of average goals per match across season.
    ],
    # 2. League Standings
    [
        lambda: standings.team_ranking(select_league(), select_season()),
    ],
    # 3. Team Performance Analysis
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
    # # 6. Team Form Analysis
    # [
    #     "Recent Match Results",
    #     "Wins, Draws and Losses Trend",
    #     "Points in Recent Matches",
    #     "Recent Team Form Comparison",
    # ],
    # 7. Season Comparison
    [
        lambda: seasons.team_performance_in_leagues(select_league()),
        "Team Ranking Changes Across Seasons",
    ],
]
