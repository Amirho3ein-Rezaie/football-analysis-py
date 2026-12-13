from analysis.tools import select_team
from data.data import data
from pandas import DataFrame
from tools.func import dataframe_as_table


def top_scoring_matches(
    season: int, league: str, head: int, show: bool = True
) -> DataFrame:
    "Finds and ranks matches with the highest total number of goals scored."

    dataframe = data.get_data()

    matches = dataframe.loc[
        (dataframe["Season"] == season) & (dataframe["League"] == league)
    ]

    matches = matches[
        [
            "Home-Team",
            "Away-Team",
            "Home-Goals",
            "Away-Goals",
            "Total-Goals",
            "Winner",
        ]
    ]

    if show:
        dataframe_as_table(
            matches.sort_values("Total-Goals", ascending=False).head(n=head)
        )

    return matches


def goal_distribution(season: int, league: str, team: str = "") -> DataFrame:

    dataframe = data.get_data()

    # filter the data for getting the matches played in the league or played by a team
    condition = (dataframe["Season"] == season) & (dataframe["League"] == league)
    if team:
        condition &= (dataframe["Home-Team"] == team) | (dataframe["Away-Team"] == team)

    dataframe = dataframe.loc[condition]
    dataframe = dataframe[["League", "Season", "Home-Team", "Away-Team", "Total-Goals"]]

    # make the frequency table of total goals
    dataframe = dataframe.groupby("Total-Goals").size().reset_index(name="Frequency")

    # # add some columns
    dataframe["Relative-Frequency"] = (
        dataframe["Frequency"] / dataframe["Frequency"].sum() * 100
    ).round(2)

    dataframe["Cumulative-Frequency"] = dataframe["Frequency"].cumsum()
    dataframe["Cumulative-Relative-Frequency"] = (
        dataframe["Cumulative-Frequency"] / dataframe["Frequency"].sum() * 100
    ).round(2)

    return dataframe


def league_goal_distribution(season: int, league: str, show: bool = True) -> DataFrame:
    "Creates a frequency distribution table of goals scored per match in a league."

    result = goal_distribution(season=season, league=league)

    if show:
        print("\n" + "=== The frequency table of league matches ===", end="")
        dataframe_as_table(dataframe=result)

    return result


def team_goal_distribution(season: int, league: str, show: bool = True) -> DataFrame:
    "Creates a frequency distribution table of goals scored per match in a league."

    team = select_team(league=league)

    result = goal_distribution(season=season, league=league, team=team)

    if show:
        print("\n" + f"=== The frequency table of {team} matches ===", end="")
        dataframe_as_table(dataframe=result)

    return result
