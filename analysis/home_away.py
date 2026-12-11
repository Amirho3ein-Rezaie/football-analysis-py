from data.data import data
from pandas import DataFrame
from tools.func import dataframe_as_table
from .tools import teams_league, select_team


def home_away_result(season: int, league: str, team: str = "", show: bool = True) -> DataFrame:
    "Compares a team's performance in home and away matches."

    dataframe = data.get_data()
    if team == "":
        team = select_team(league=league)

    mask = ((dataframe["Season"] == season) & (dataframe["League"] == league)) & (
        (dataframe["Home-Team"] == team) | (dataframe["Away-Team"] == team)
    )

    matches = dataframe.loc[mask]

    # get the datas

    # Matches Played
    home_played_count = len(matches.loc[matches["Home-Team"] == team])
    away_played_count = len(matches.loc[matches["Away-Team"] == team])

    # Wins
    home_win_count = len(
        matches.loc[(matches["Home-Team"] == team) & (matches["Winner"] == "H")]
    )
    away_win_count = len(
        matches.loc[(matches["Away-Team"] == team) & (matches["Winner"] == "A")]
    )

    # Draws
    home_draws_count = len(
        matches.loc[(matches["Home-Team"] == team) & (matches["Winner"] == "D")]
    )
    away_draws_count = len(
        matches.loc[(matches["Away-Team"] == team) & (matches["Winner"] == "D")]
    )

    # Losses
    home_losses_count = len(
        matches.loc[(matches["Home-Team"] == team) & (matches["Winner"] == "A")]
    )
    away_losses_count = len(
        matches.loc[(matches["Away-Team"] == team) & (matches["Winner"] == "H")]
    )

    # Goals Scored
    home_goals_scored = matches.loc[matches["Home-Team"] == team, "Home-Goals"].sum()
    away_goals_scored = matches.loc[matches["Away-Team"] == team, "Away-Goals"].sum()

    # Goals Conceded
    home_goals_conceded = matches.loc[matches["Home-Team"] == team, "Away-Goals"].sum()
    away_goals_conceded = matches.loc[matches["Away-Team"] == team, "Home-Goals"].sum()

    # Win Rate
    home_rate = home_win_count / home_played_count * 100 if home_played_count else 0
    away_rate = away_win_count / away_played_count * 100 if away_played_count else 0

    # paste the data into the dataframe
    temp_result = {
        "Home": [
            home_played_count,
            home_win_count,
            home_draws_count,
            home_losses_count,
            home_goals_scored,
            home_goals_conceded,
            round(home_rate, 2),
        ],
        "Away": [
            away_played_count,
            away_win_count,
            away_draws_count,
            away_losses_count,
            away_goals_scored,
            away_goals_conceded,
            round(away_rate, 2),
        ],
    }

    index = [
        "Matches Played",
        "Wins",
        "Draws",
        "Losses",
        "Goals Scored",
        "Goals Conceded",
        "Win Rate (%)",
    ]

    result = DataFrame(
        {"Metric": index, "Home": temp_result["Home"], "Away": temp_result["Away"]}
    )

    if show:
        print()
        dataframe_as_table(result)

    return result


def home_away_performance_ranking(season: int, league: str, venue: str) -> DataFrame:
    "Ranking one league's teams by the data of the home or away matches that they have played."

    teams = teams_league(league=league, season=season)

    # get the data and prepare the datas
    temp_result = []
    for team in teams:
        data_team = home_away_result(season=season, league=league, team=team, show=False)

        matches_played = data_team.loc[
            data_team["Metric"] == "Matches Played", venue
        ].iloc[0]
        wins = data_team.loc[data_team["Metric"] == "Wins", venue].iloc[0]
        draws = data_team.loc[data_team["Metric"] == "Draws", venue].iloc[0]
        losses = data_team.loc[data_team["Metric"] == "Losses", venue].iloc[0]

        goals_scored = data_team.loc[data_team["Metric"] == "Goals Scored", venue].iloc[
            0
        ]
        goals_conceded = data_team.loc[
            data_team["Metric"] == "Goals Conceded", venue
        ].iloc[0]

        point = wins * 3 + draws * 1

        temp_result.append(
            {
                "Team": team,
                "League": league,
                "Season": season,
                "Matches": matches_played,
                "Wins": wins,
                "Draws": draws,
                "Losses": losses,
                "Goals Scored": goals_scored,
                "Goals Conceded": goals_conceded,
                f"{venue} Points": point,
            }
        )

    return DataFrame(temp_result)


def home_performance_ranking(season: int, league: str, show: bool = True) -> DataFrame:
    "Ranking the team's one league based on the home data."

    dataframe = home_away_performance_ranking(
        season=season, league=league, venue="Home"
    )

    if show:
        print("\n" + "=== Home Preformance ===", end="")
        dataframe_as_table(dataframe=dataframe)

    return dataframe


def away_performance_ranking(season: int, league: str, show: bool = True) -> DataFrame:
    "Ranking the team's one league based on the Away data."

    dataframe = home_away_performance_ranking(
        season=season, league=league, venue="Away"
    )

    if show:
        print("\n" + "=== Away Preformance ===", end="")
        dataframe_as_table(dataframe=dataframe)

    return dataframe
