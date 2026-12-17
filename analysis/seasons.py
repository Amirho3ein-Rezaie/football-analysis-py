from analysis.tools import select_team
from data.data import data
from pandas import DataFrame, Series
from tools.func import dataframe_as_table


def team_performance_in_leagues(league: str, show: bool = True) -> DataFrame:
    "Compares a team's performance across multiple seasons to identify changes and trends over time."

    # datas
    dataframe = data.get_data()
    team = select_team(league=league)

    # filter the datas
    condition = (
        (dataframe["Home-Team"] == team) | (dataframe["Away-Team"] == team)
    ) & (dataframe["League"] == league)

    matches = dataframe[condition]

    # perpare and the main datas from the raw dataset
    matches_groupby = matches.groupby("Season")

    result = matches_groupby.apply(
        lambda group: Series(  # Create a Series for each group as a record.
            {
                "Matches": len(group),
                "Wins": (
                    ((group["Home-Team"] == team) & (group["Winner"] == "H")).sum()
                    + ((group["Away-Team"] == team) & (group["Winner"] == "A")).sum()
                ),
                "Draws": (group["Winner"] == "D").sum(),
                "Losses": (
                    ((group["Home-Team"] == team) & (group["Winner"] == "A")).sum()
                    + ((group["Away-Team"] == team) & (group["Winner"] == "H")).sum()
                ),
            }
        )
    ).reset_index()

    result["Win-Rate"] = (result["Wins"] / result["Matches"] * 100).round(2)

    # show the result of analysi and return it
    if show:
        print("\n" + f"=== {team} performance across the seasons ===", end="")
        dataframe_as_table(dataframe=result)

    return result
