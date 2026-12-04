from data.data import data
from pandas import DataFrame
from tools.func import dataframe_as_table


def home_away_result(season: int, team: str, show: bool = True) -> DataFrame:
    "Compares a team's performance in home and away matches."

    dataframe = data.get_data()

    mask = (dataframe["Season"] == season) & (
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
