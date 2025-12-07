import numpy as np
import pandas as pd

from strategies import strategies

DEBUG = True

def mult(m1: np.array, m2: np.array) -> np.array:
    """Multiplies two 3x9 matrices into a 9x9 matrix."""
    out = np.zeros((9, 9))
    for k in range(9):
        for i in range(3):
            for j in range(3):
                l = 3 * j + i
                out[l, k] = m1[j, k] * m2[i, k]
    return out

def steady_state_vector (chain: np.array, iter: int) -> list:
    """Takes a 9x9 transition matrix and the number of iterations and returns a list of all possible end vectors."""
    possible_start_vectors = np.identity(9)
    all_steady_state_vectors = []
    for column in possible_start_vectors:
        all_steady_state_vectors.append((np.linalg.matrix_power(chain, iter)@column))
    return all_steady_state_vectors

def validate(text: str, lower: int, upper: int) -> int:
    """Takes a text to be displayed, upper and lower bounds and returns the validated user input."""
    user_input = input(text).strip()
    try:
        user_input = int(user_input)
        if lower <= user_input <= upper:
            return user_input
        else:
            print(f"Choose a number between {lower} and {upper}")
            return validate(text, lower, upper)
    except ValueError:
        print("That is not a number")
        return validate(text, lower, upper)

    
def sum_results(steady_state_matrix, col):
    player_one_win = steady_state_matrix[[2, 3, 7], col]
    player_two_win = steady_state_matrix[[1, 5, 6], col]
    player_one_win_rate = player_one_win.sum()
    player_two_win_rate = player_two_win.sum()
    draw = 1 - player_one_win_rate - player_two_win_rate
    
    return _percentage(player_one_win_rate), _percentage(player_two_win_rate), _percentage(draw)

def _percentage(proportion):
    "tar en proportion och gör till percentage rundat till 2 decimaler"
    percentage = round(proportion*100, 2)
    return percentage


