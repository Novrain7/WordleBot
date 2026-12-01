import os
import sys
import argparse

import string
from collections import defaultdict
import numpy as np
import pandas as pd
import pickle

from preprocessing import preprocess

DIR_PATH = '.\\assets'

def normalize(df):
    for i in range(1, 6):
        avg = df[f'pos{i}'].mean()
        df[f'pos{i}_norm'] = abs(df[f'pos{i}'] - avg) / avg

def load_pickle():
    path = os.path.join(DIR_PATH, 'wordle-data.plk')
    if not os.path.exists(path):
        print('.plk file not found, running preprocessing')
        preprocess(verbose=True)
    with open(os.path.join(DIR_PATH, 'wordle-data.plk'), 'rb') as file:
        print('loading .plk file')
        return pickle.load(file)

def load_stats(answer_list, guess_list, freq_df):
    normalize(freq_df)

def choose_word(answer_list, guess_list, freq_df):
    """
    Analyzes the letter frequency data and calculates the most information
    removing guess
    """
    pass

def check_guess():
    """
    Handles guess checking, returns a tuple of letters 
    """
    pass

def filter_words(guess_info):
    """
    
    """
    pass

if __name__ == '__main__':
    data = load_pickle()

    answer_df = data['answer_df']
    guess_df = data['guess_df']
    freq_df = data['freq_df']

    load_stats(answer_df, guess_df, freq_df)

    print(freq_df)

    #load_stats(answer_list, guess_list, letter_freq)