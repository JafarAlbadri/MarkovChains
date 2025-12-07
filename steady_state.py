import numpy as np

def steady_state_vector (chain):
    possible_start_vectors = np.identity(9)
    all_steady_state_vectors = []
    for column in possible_start_vectors:
        all_steady_state_vectors.append((np.linalg.matrix_power(chain, 10000)@column))
    return all_steady_state_vectors
