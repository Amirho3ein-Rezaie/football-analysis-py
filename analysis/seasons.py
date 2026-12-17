from analysis.tools import select_team
from data.data import data
from pandas import DataFrame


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
    temp_result = []
    matches_groupby = matches.groupby("Season")
    temp_result.append(
        {
            "matches": matches_groupby.apply(
                lambda group: (
                    (group["Home-Team"] == team) | (group["Away-Team"] == team)
                ).sum()
            ),
            "wins": matches_groupby.apply(
                lambda group: (
                    ((group["Home-Team"] == team) & (group["Winner"] == "H")).sum()
                    + ((group["Away-Team"] == team) & (group["Winner"] == "A")).sum()
                )
            ),
            "draws": matches_groupby.apply(
                lambda group: ((group["Winner"] == "D").sum())
            ),
            "losses": matches_groupby.apply(
                lambda group: (
                    ((group["Home-Team"] == team) & (group["Winner"] == "A")).sum()
                    + ((group["Away-Team"] == team) & (group["Winner"] == "H")).sum()
                )
            ),
        }
    )

    print(temp_result)
