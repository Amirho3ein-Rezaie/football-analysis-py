from enum import Enum
from msvcrt import getwch
from multiprocessing import Value
from subprocess import run
from pandas import DataFrame
from numpy import ndarray


class SelectionType(Enum):
    "One Enum class that can select data type"

    STR = "str"
    INT = "int"


def run_command(command: str) -> int:
    "run one command in terminal"
    try:
        run(command, shell=True)
        return 0
    except:
        return 1


def select_option(options: Enum, msg: str):
    "Select one of the options in one enum"

    print(msg)  # show msg before showing options

    # show the enum options
    for index, option in enumerate(options, start=1):
        print(f"({index}) {option.name}")

    list_options = list(options)

    # select one of them
    selected_option = ""
    print("Enter number of one option : ", flush=True, end="")

    while True:
        try:
            option = int(getwch())
        except ValueError:
            pass

        if option in list(range(1, len(options) + 1)):
            print(option)
            selected_option = list_options[option - 1]
            break

    return selected_option


def press_enter_to_continue() -> None:
    "the func that check enter pressed"

    print("Press enter to continue ... ", end="", flush=True)

    while True:
        char = getwch()

        if repr(char) == repr("\r"):
            break


def ask_yes_no(message: str) -> bool:
    "Ask a yes/no question"

    print(f"{message} (y/n): ", end="", flush=True)

    while True:
        key = getwch().lower()

        if key in ["y", "n"]:
            print(key)
            return True if key == "y" else False


def select_number_between(start: int, end: int, msg: str) -> int:
    "returns the number that selected between start and end"

    # show message
    print(f"{msg} [{start},{end}] : ", flush=True, end="")

    while True:
        # select
        try:
            number = int(getwch())

            if number in [n for n in range(start, end + 1)]:
                print(number)
                return number

        except ValueError:
            pass


def select_item(items: list, start: int = 0, msg: str = "options") -> int:
    "returns the index of item that selected"

    # show message
    print(msg)

    # show the list of options
    for number, item in enumerate(items, start=start):
        print(f"({number}) {item}")

    # select the option
    return select_number_between(start, start + len(items) - 1, "select option")


def splitter(line: bool = True, length_line: int = 100) -> None:
    "split selecion by a new line or by a line"

    if line == False:
        print()
    else:
        print("-" * length_line)


def display_result(
    field: str, stats: str, rst: float, rst_msg: str = "", frt_number: int = 1
) -> None:
    """Display a formatted statistical analysis result."""

    if rst_msg:  # show description for result if it's needed
        rst_msg = "( " + rst_msg + " )"

    print("=== Analysis result ===")
    print(f"Field: {field}")
    print(f"Statistic: {stats}")
    print(f"Result: {rst * frt_number:,} {rst_msg}")


def dataframe_as_table(dataframe: DataFrame, number_columns: list = []) -> None:
    "get a dataframe and show it in table"

    # get the max of length for columns
    columns = dataframe.columns

    length = []
    for column in columns:

        len_column = [len(str(column))]
        for index in range(len(dataframe[column])):
            len_column.append(len(str(dataframe[column].iloc[index])))

        length.append(max(len_column))

    # split head
    print()
    splitter(length_line=(sum(length) + len(columns) * 3))

    # show columns
    for len_c, column in zip(length, columns):
        print(f" {column:<{len_c}} " + "|", end="")

    # split columns and the data in the table
    print()
    splitter(length_line=(sum(length) + len(columns) * 3))

    # show the data in the table
    for record in dataframe.values:

        for column, len_d, data in zip(dataframe.columns, length, record):

            # make specific fields that are numberic split
            try:
                if column in number_columns:
                    data = int(data)
                    print(f" {data:<{len_d},} " + "|", end="")
                else:
                    print(f" {data:<{len_d}} " + "|", end="")
            except:
                print(f" {data:<{len_d}} " + "|", end="")

        print()

    # split footer
    splitter(length_line=(sum(length) + len(columns) * 3))
    print()


def select_type_option(
    options: list | ndarray, type: SelectionType, msg: str
) -> str | int:
    "gets the list of options and user can select one item in list by writing."

    # show the options list
    print(options)

    # select one item by writing
    item = ""

    while True:
        if type == SelectionType.INT:
            try:
                item = int(input(msg).strip())

                if item in options:
                    return item
            except ValueError as e:
                print("Enter number ... ")

        if type == SelectionType.STR:
            item = input(msg).strip()

            if item in options:
                return item

        print("\033[F\033[K", end="")  # delete wrong item
