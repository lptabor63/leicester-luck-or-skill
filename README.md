# Leicester City 2015/16: Luck or Skill?

**[Try the interactive app](https://leicester-luck-or-skill.streamlit.app/)**

After barely avoiding relegation the season prior, Leicester City entered 2015/16 as 5000-to-1 underdogs and won the Premier League, the longest preseason odds ever overcome to win a major professional sports championship. Ten years later, they are fighting for promotion in League One. Seeing them fall so quickly got me thinking: did Leicester actually deserve the title, or did they get lucky?

To answer that, I used expected goals (xG), which measures the quality of each scoring chance as a value between 0 and 1. Comparing actual goals to xG shows whether a team scored (or conceded) more or less than its chances predicted.

## Short answer
Leicester were a genuinely good team, but not the best in the league, and they benefited from an unusually strong defensive season to win the title.

## Key Findings
- **Attack:** Leicester scored 67 goals from 66.3 xG, about what their chances predicted, and their xG was the highest in the league.
- **Defense:** They conceded 36 goals from 46.1 xG against, about 10 fewer than expected and the biggest gap in the league.
- **Players:** Mahrez scored 17 from 12.2 xG (+4.8). Vardy scored 24 from 22.3 xG, close to expected.
- **Overall quality:** By xG difference, Leicester ranked 5th, behind Arsenal, Tottenham, Manchester City, and Liverpool.
- **Defense breakdown:** Leicester beat the league average in blocked shots (34.0%), opponents' shots on target (40.5%, lowest in the league), and save percentage (73.9%, 2nd).
- **Simulation:** Across 1,000 simulated seasons based on shot quality, Leicester won the title about 9% of the time and averaged 66 points, compared with the 81 they actually earned.

## Conclusion
Their attack earned its goals, while their defense conceded about 10 fewer than the chances it allowed, the biggest gap in the league, through blocks, opponents missing the target, and strong goalkeeping. By xG difference they were the 5th-best team. A simulation of 1,000 seasons based on shot quality gave them only about a 9% chance of the title, and their real 81 points far exceeded the simulated average of 66. Some of that gap was likely good fortune, but some may be skill that xG cannot measure, and one season of data cannot separate the two.

## Limitations
- The free data does not include post-shot xG, so save percentage does not account for how hard each shot was to save.
- One season is a small sample, so it's hard to fully separate skill from random variation.
- The simulation assumes every shot's xG is its true scoring probability for every team, so it treats any finishing or goalkeeping skill beyond xG as luck.

## Tools
Python (pandas, NumPy, matplotlib, Streamlit), Jupyter Notebook

## Data
StatsBomb Open Data: every match and shot from the 2015/16 Premier League, downloaded with the statsbombpy Python library.

## How to Run
1. Install pandas, NumPy, and matplotlib (all included with Anaconda).
2. Put `leicester_city.ipynb`, `matches.csv`, and `shots.csv` in the same folder.
3. Open the notebook in Jupyter and click **Run All**.
