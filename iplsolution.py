import pandas as pd
import numpy as np
#1
ings=pd.read_csv("data/roll_24241A66E4/ipl_innings.csv")
plrs=pd.read_csv("data/roll_24241A66E4/ipl_players.csv")
#2
plr_ings=ings.merge(plrs,on="player_id",how="left",validate="many_to_one",indicator=True)
#3
grouped=plr_ings.groupby(["team","player_id","player_name"],as_index=False).agg(total_runs=("runs","sum"))
#4
ordered=grouped.sort_values(["team","total_runs","player_id"],ascending=[True,False,True])
winners=ordered.drop_duplicates("team").reset_index(drop=True)
print(f"No:of Innings:{len(ings)}\nNo:of Players:{len(plrs)}\nWinners:{winners}\nTotal Runs:{grouped["total_runs"].sum()}")

