#this will be a metrica function to load up both home and away teams
import pandas as pd
import numpy as np

def load_metrica_tracking(path, team):
    '''this function tracks players and ball from both teams at a frame from metrica '''

    df = pd.read_csv(path, skiprows=2)
    #rename columns for convenience
    cols = list(df.columns)
    rename_pos = {}
    for i in range(len(cols)):
        if cols[i].startswith("Player"):
            num = cols[i].removeprefix("Player")
            rename_pos.update({cols[i]: f"{team}_{num}_x",cols[i+1]: f"{team}_{num}_y"})
        elif cols[i].startswith("Ball"):
            rename_pos.update({cols[i]: "ball_x", cols[i+1]: "ball_y"})
    
    df = df.rename(columns=rename_pos)
    return df

def team_positions(row, team):
    team_x_cols = [c for c in row.index if c.startswith(team) and c.endswith("_x")]
    team_y_cols = [c for c in row.index if c.startswith(team) and c.endswith("_y")]
    #pulling positions of these players at the defined instant
    x_pos = row[team_x_cols].values
    y_pos = row[team_y_cols].values
    ball_x = row['ball_x']
    ball_y = row['ball_y']
    #define where there are nan values (subs that are not in) and remove from both lists
    mask = ~np.isnan(x_pos)
    x_pos = x_pos[mask]
    y_pos = y_pos[mask]

    return x_pos, y_pos, ball_x, ball_y


def to_meters(x_pos, y_pos, ball_x, ball_y, length = 105, width = 68):
    #multiply by length to get meters
    x_m = x_pos * length
    #metrica defines y as down from the top, so should be 1 - y_pos
    y_m = (1-y_pos) * width 

    #convert ball pos
    ball_ym = (1-ball_y) * width
    ball_xm = ball_x * length

    return x_m, y_m, ball_xm, ball_ym




