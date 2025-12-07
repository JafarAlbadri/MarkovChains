import numpy as np
import pandas as pd

from strategies import strategies
from linalg_handling import validate, mult, sum_results,steady_state_vector
from analysis import Analysis

class Main:
    def __init__(self):
        self.DEBUG = True
        self.analysis = Analysis()

    def choose_function(self):
        print("Vad vill du göra?")
        options = {"1." : "Spela 2 strategier mot varandra",
                "2." : "FFA, spela alla strategier mot varandra"} 
        for option, value in options.items():
            print(option + value)
        choice = input("Ditt val (1 eller 2): ")
        return choice
        
    def spela_två_strategier(self):
        for i, key in enumerate(strategies):
            print(f"{i+1}. {key}")
        usernum1 = validate(f"Välj strategi 1: ", 1, len(strategies)) - 1
        usernum2 = validate(f"Välj strategi 2: ", 1, len(strategies)) - 1
        user1 = strategies[list(strategies.keys())[usernum1]]
        user2 = strategies[list(strategies.keys())[usernum2]]
        """column_order = [0, 3, 6, 1, 4, 7, 2, 5, 8] # swap RP with PR, RS with SR, PS with SP
        user2 = user2[:, column_order]"""

        transition = mult(user1, user2)
        if self.DEBUG:
            print("Transition matrix:")
            print(pd.DataFrame(transition))
        
        iterations = self._get_iterations()
        final = np.array(steady_state_vector(transition, iterations)).transpose()
        
        player_one_win_rate, player_two_win_rate, draw=sum_results(final, 0)
        print (f"""
            Player 1's ({ list(strategies.keys())[usernum1]}) win rate is: {player_one_win_rate}%
            Player 2's ({list(strategies.keys())[usernum2]}) win rate is: {player_two_win_rate}%
            The probability of a draw is: {draw}%
            """)
        
    def FFA(self):
        print("Vill du sedan plotta: ")
        print("1.Average win rate")
        print("2.Total points")
        choice_2 = input("Ditt val (1 eller 2): ")
        not_chosen = True
        while not_chosen:
            if choice_2 == "1":
                iterations = self._get_iterations()
                self.analysis.plot_average_win_rate(iterations)
                not_chosen = False
            elif choice_2 == "2":
                iterations = self._get_iterations()
                self.analysis.plot_total_points(iterations)
                not_chosen = False
            else:
                print ("Vänligen välj mellan 1 och 2!")

    def _get_iterations(self):
        iterations = validate("How many iterations? ", 1, 10000)
        return iterations


    def main(self):
        not_chosen = True
        while not_chosen:
            choice = self.choose_function()
            if choice == "1":
                self.spela_två_strategier()
                not_chosen = False
            elif choice == "2":
                self.FFA()
                not_chosen = False
            else:
                print ("Vänligen välj mellan 1 och 2!")
        

if __name__ == "__main__":
    stop = False
    while not stop:
        Main().main()
        user_input = input("Print vill du använda programmet igen (Ja eller Nej): ")
        if user_input.lower() == "ja":
            continue
        elif user_input.lower() == "nej":
            stop = True
        else:
            print("If they don't want a cup of tea don't give them a cup of tea, if they don't know if they want a cup of tea don't give them a cup of tea. Du sa inte ja så då är det ett nej. ")
            stop = True
