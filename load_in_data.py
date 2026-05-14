from statsbombpy import sb
import pandas as pd
import numpy as np

# def get_data():

competitions = sb.competitions()
filtered = competitions[
    competitions["competition_name"].str.contains(
        "World Cup|Euro",
        case=False,
        na=False
    )
]

print(
    filtered[
        [
            "competition_id",
            "season_id",
            "competition_name",
            "season_name"
        ]
    ]
)
#(competition_id, season_id)
competitions_to_use = [
    (43, 3),     # World Cup 2018
    (43, 106),   # World Cup 2022
    (55, 43)     # Euro 2020
]



