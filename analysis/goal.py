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
