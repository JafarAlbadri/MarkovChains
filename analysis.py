from linalg_handling import mult, steady_state_vector, sum_results
from strategies import strategies

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import tkinter as tk
from tkinter import scrolledtext
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Analysis:

    def __init__(self):
        self.strategy_pairs = self.make_strategy_pairs()

    def FFA_data(self, iterations):
        """Free For All, this method makes all strategies play each other over a given amount of iteratiions and returns the data."""
        all_results = []
        for user1, user2 in self.strategy_pairs:

            strategy1 = strategies[user1]
            strategy2 = strategies[user2]

            transition_matrix = mult(strategy1, strategy2)
            final = np.array(steady_state_vector(transition_matrix, iterations)).transpose()
            user1_win_rate, user2_win_rate, draw = sum_results(final, 0)

            result = {
                "Strategy 1": user1,
                "Strategy 2": user2,
                "Strategy 1 win rate": user1_win_rate,
                "Strategy 2 win rate": user2_win_rate,
                "Draw": draw
            }
            all_results.append(result)
        result_dataframe = pd.DataFrame(all_results)

        return result_dataframe

    def make_strategy_pairs(self):
        """Makes list of ,pairs of strategy keys, with no duplicates."""
        strategies_copy = strategies.copy()
        strategies_copy_new = strategies_copy.copy()
        pairs = []
        for key, value in strategies_copy.items():
            user1 = key
            strategies_copy_new.pop(key)
            for key, value in strategies_copy_new.items():
                user2 = key
                pairs.append([user1, user2])
        return pairs
            
    def plot_average_win_rate(self, iterations):
        result_dataframe = self.FFA_data(iterations)

        df1 = result_dataframe[["Strategy 1", "Strategy 1 win rate"]].rename(
            columns={"Strategy 1": "Strategy", "Strategy 1 win rate": "Win Rate"}
        )
        df2 = result_dataframe[["Strategy 2", "Strategy 2 win rate"]].rename(
            columns={"Strategy 2": "Strategy", "Strategy 2 win rate": "Win Rate"}
        )
        final_df = pd.concat([df1, df2], ignore_index=True)

        dictionary_avg_win_rate = {}
        for key in strategies.keys():
            avg = final_df[ final_df["Strategy"] == key ]["Win Rate"].mean()
            dictionary_avg_win_rate[key] = avg
        avg_win_rate_df = pd.DataFrame(list(dictionary_avg_win_rate.items()), columns=["Strategy", "Average Win Rate"])

        plt.bar(avg_win_rate_df["Strategy"], avg_win_rate_df["Average Win Rate"])
        plt.ylabel("Win rate (%)")
        plt.xticks(rotation=45, ha="right")
        plt.title("Average win rate per strategy")
        plt.tight_layout()
        plt.show()

    def plot_total_points(self, iterations):

        result_dataframe = self.FFA_data(iterations)

        points = {key: 0 for key in strategies.keys()}
        matches_played = {key: 0 for key in strategies.keys()}
        wins = {key: 0 for key in strategies.keys()}
        draws = {key: 0 for key in strategies.keys()}
        losses = {key: 0 for key in strategies.keys()}

        for _, row in result_dataframe.iterrows():
            s1 = row["Strategy 1"]
            s2 = row["Strategy 2"]
            w1 = row["Strategy 1 win rate"]
            w2 = row["Strategy 2 win rate"]

            matches_played[s1] += 1
            matches_played[s2] += 1

            if w1 > w2:
                points[s1] += 3
                wins[s1] += 1
                losses[s2] += 1
            elif w2 > w1:
                points[s2] += 3
                wins[s2] += 1
                losses[s1] += 1
            else:
                points[s1] += 1
                points[s2] += 1
                draws[s1] += 1
                draws[s2] += 1

        window = tk.Tk()
        window.title("Results")
        window.geometry("1400x900")


        wins_df = pd.DataFrame(list(points.items()), columns=["Strategy", "Total Points"])

        fig, ax = plt.subplots(figsize=(8, 6))
        ax.bar(wins_df["Strategy"], wins_df["Total Points"])
        ax.set_ylabel("Total Points")
        ax.set_xticks(range(len(wins_df["Strategy"])))
        ax.set_xticklabels(wins_df["Strategy"], rotation=45, ha="right")
        ax.set_title("Total Points per Strategy")

        canvas = FigureCanvasTkAgg(fig, master=window)
        canvas.draw()
        canvas.get_tk_widget().pack(side="left", fill="both", expand=True)

        info_text = "Match Summary (Win=3, Draw=1, Loss=0)\n\n"

        for strat in strategies.keys():
            info_text += (
                f"{strat}:\n"
                f"  Matches: {matches_played[strat]}\n"
                f"  Wins: {wins[strat]}\n"
                f"  Draws: {draws[strat]}\n"
                f"  Losses: {losses[strat]}\n"
                f"  Total Points: {points[strat]}\n\n"
            )

        text_area = scrolledtext.ScrolledText(
            window,
            width=50,
            font=("Consolas", 12),
            wrap="word"
        )
        text_area.pack(side="right", fill="y")
        text_area.insert(tk.END, info_text)
        text_area.configure(state="disabled")
