import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

# Load the data
shots = pd.read_csv("shots.csv")
matches = pd.read_csv("matches.csv")

# Attack: goals and xG for each team
attack = shots.groupby("team")[["is_goal", "xg"]].sum()
attack.columns = ["goals", "xg"]
attack["goals_minus_xg"] = attack["goals"] - attack["xg"]

# Defense: goals conceded and xG allowed for each team
defense = shots.groupby("opponent")[["is_goal", "xg"]].sum()
defense.columns = ["goals_against", "xg_against"]
defense["goals_saved"] = defense["xg_against"] - defense["goals_against"]

# ---- Simulation setup
rng = np.random.default_rng(42)

home = matches[["match_id", "home_team", "away_team"]]
home.columns = ["match_id", "team", "opponent"]
away = matches[["match_id", "away_team", "home_team"]]
away.columns = ["match_id", "team", "opponent"]
team_games = pd.concat([home, away])

def simulate_season():
    sim = shots[["match_id", "team"]].copy()
    sim["sim_goal"] = rng.random(len(shots)) < shots["xg"]
    goals = sim.groupby(["match_id", "team"], as_index=False)["sim_goal"].sum()
    games = team_games.merge(goals, on=["match_id", "team"], how="left")
    opp = goals.rename(columns={"team": "opponent", "sim_goal": "opp_goal"})
    games = games.merge(opp, on=["match_id", "opponent"], how="left").fillna(0)
    games["points"] = 0
    games.loc[games["sim_goal"] > games["opp_goal"], "points"] = 3
    games.loc[games["sim_goal"] == games["opp_goal"], "points"] = 1
    return games.groupby("team")["points"].sum()

# The page
st.title("Leicester City 2015/16: Luck or Skill?")
st.write("**Did Leicester City deserve the 2015/16 title, or did they get lucky?**")
st.write("This dashboard compares each team's actual goals to expected goals (xG), a measure of shot quality, using StatsBomb open data.")
st.write("[Full analysis and code on GitHub](https://github.com/lptabor63/leicester-luck-or-skill)")

teams = sorted(attack.index)
team = st.selectbox("Pick a team", teams, index=teams.index("Leicester City"))

st.write(f"Goals scored: {int(attack.loc[team, 'goals'])}")
st.write(f"Expected goals (xG): {attack.loc[team, 'xg']:.1f}")
st.write(f"Goals conceded: {int(defense.loc[team, 'goals_against'])}")
st.write(f"xG allowed: {defense.loc[team, 'xg_against']:.1f}")

st.subheader("Attack: goals scored minus xG, all teams")
sorted_attack = attack.sort_values("goals_minus_xg", ascending=False)

colors = []
for t in sorted_attack.index:
    if t == team:
        colors.append("red")
    else:
        colors.append("gray")

fig = plt.figure(figsize=(10, 4))
plt.bar(sorted_attack.index, sorted_attack["goals_minus_xg"], color=colors)
plt.axhline(0, color="black")
plt.title("Goals minus xG")
plt.xticks(rotation=90)
st.pyplot(fig)

st.subheader("Defense: goals conceded below xG allowed, all teams")
sorted_defense = defense.sort_values("goals_saved", ascending=False)

colors = []
for t in sorted_defense.index:
    if t == team:
        colors.append("red")
    else:
        colors.append("gray")

fig = plt.figure(figsize=(10, 4))
plt.bar(sorted_defense.index, sorted_defense["goals_saved"], color=colors)
plt.axhline(0, color="black")
plt.title("xG allowed minus goals conceded")
plt.xticks(rotation=90)
st.pyplot(fig)

st.subheader("Season simulation")
st.write("Simulate the 2015/16 season 1,000 times, using each shot's xG as its chance of scoring.")

if st.button("Run simulation"):
    champions = []
    leicester_points = []
    for i in range(1000):
        table = simulate_season()
        champions.append(table.idxmax())
        leicester_points.append(table["Leicester City"])

    title_share = champions.count("Leicester City") / 1000
    st.write(f"Leicester won the title in {title_share:.1%} of simulated seasons.")
    st.write(f"Average simulated points: {np.mean(leicester_points):.1f} (actual: 81)")
    odds = pd.Series(champions).value_counts(normalize=True) * 100
    st.subheader("Chance of winning the title, all teams")
    st.bar_chart(odds, sort=False)