import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    #step 1. create an empty result output to store result
    result_array= np.empty ((seq_len,d_model))

    #loop over seq length each patch
    for current_patch in range(seq_len):
        #loop over each position index of the embedding for the current patch
        for position_index in range(d_model):
            # even position, use sin formula
            if (position_index%2==0):
                bracket_formula=current_patch/np.power(base, position_index/d_model)
                result_array[current_patch,position_index]=np.sin(bracket_formula)
            #odd use cos formula
            else:
                bracket_formula=current_patch/np.power(base, (position_index-1)/d_model)
                result_array[current_patch,position_index]=np.cos(bracket_formula)
    return result_array