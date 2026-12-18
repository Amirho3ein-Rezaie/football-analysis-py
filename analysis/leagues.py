from pandas import DataFrame
from data.data import data
from tools.func import display_result, dataframe_as_table


def total_matches_played(league: str, show: bool = True) -> int:
    "Gets one league and returns the number of matches played."

    dataframe = data.get_data()

    result = dataframe[dataframe["League"] == league]["League"].count()

    if show:  # show the result if it's needed
        print()
        display_result(
            field=league, stats="Total Number of Matches", rst=result, frt_number=1
        )

    return result


def total_goals(league: str, season: int, show: bool = True) -> dict:
    "Gets the all goals in the all matches in every league."

    dataframe = data.get_data()

    # calculate the stats
    mask = (dataframe["League"] == league) & (dataframe["Season"] == season)
    list_goals = dataframe.loc[mask, "Total-Goals"].tolist()

    total_goal = sum(list_goals)
    matches = len(list_goals)

    # show result if it's needed
    if show == True:
        display_result(
            field="Total-Goals",
            stats=f"All matches : {matches:,.0f}",
            rst=total_goal,
        )

    return {"number_matches": matches, "sum_goals": total_goal}


def avrg_total_per_league(league: str, season: int, show: bool = True) -> float:
    "Calculate the average goals per leagues."

    # get datas
    data = total_goals(league, season, False)

    avrg = data["sum_goals"] / data["number_matches"]

    if show:
        print()
        display_result(  # make correc the display result
            f"Total Goals: {data["sum_goals"]}",
            f"Total goals in {data["number_matches"]} matches",
            avrg,
            f"Average goals per matches in ({league},{season})",
        )

    return avrg


def match_res(league: str, season: int, rst: str, show: bool = True) -> int:
    "Calcalate the number of result matches in a league and season."

    dataframe = data.get_data()

    # make filter
    condition = (
        (dataframe["League"] == league)
        & (dataframe["Season"] == season)
        & (dataframe["Winner"] == rst)
    )

    # filter the data
    total = dataframe.loc[condition].__len__()

    # show the result
    if show:

        # make dynacin message
        if rst == "H":
            stats_msg = "Number of home win"
        elif rst == "A":
            stats_msg = "Number of away win"
        else:
            stats_msg = "Number of draw"

        print()
        display_result(
            field="Winner",
            stats=stats_msg,
            rst=total,
            rst_msg="The number of result matches",
        )

    return total


def league_goal_comparison(season: int = 0) -> DataFrame:
    "Compares average goals per match across different leagues."

    dataframe = data.get_data()

    # filter data if need
    if season != 0:
        dataframe = dataframe[dataframe["Season"] == season]

    # get the main data
    result = (
        dataframe.groupby("League")
        .aggregate(
            matches=("Total-Goals", "count"),
            total_goals=("Total-Goals", "sum"),
            average_goals=("Total-Goals", "mean"),
            median_goals=("Total-Goals", "median"),
            home_goals_total=("Home-Goals", "sum"),
            away_goals_total=("Away-Goals", "sum"),
            average_home_goals=("Home-Goals", "mean"),
            average_away_goals=("Away-Goals", "mean"),
            highest_goals=("Total-Goals", "max"),
        )
        .round(2)
        .reset_index()
    )

    return result


def league_goal_comparison_seasons(show: bool = True) -> DataFrame:
    "Compares average goals per match across different leagues of all seasons."

    result = league_goal_comparison()

    if show:
        print("\n" + "=== Leagues goal informations in the all of seasons ===", end="")
        dataframe_as_table(dataframe=DataFrame(result))

    return result


def league_goal_comparison_season(season: int, show: bool = True) -> DataFrame:
    "Compares average goals per match across different leagues of one seasons."

    result = league_goal_comparison(season=season)

    if show:
        print(
            "\n" + f"=== Leagues goal informations in the all of {season} ===", end=""
        )
        dataframe_as_table(dataframe=DataFrame(result))

    return result
