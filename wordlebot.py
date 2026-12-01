import os
import sys
import argparse

import string
from collections import defaultdict
import numpy as np
import pandas as pd
import pickle

from preprocessing import preprocess

DIR_PATH = './assets/'

answer_list = None
guess_list = None
letter_freq = None
past_guesses = None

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

def load_stats(answer_list, guess_list, letter_freq):
    n = len(answer_list)
    letters = string.ascii_lowercase
    for i, pos in enumerate(letter_freq, 1):
        print(f'letter freq for position {i} out of {n} answers:')
        print(', '.join(f'{k}: {v}' for k, v in pos.items()))

def choose_word():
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

    answer_list = data['answer_list']
    guess_list = data['guess_list']
    letter_freq = data['letter_freq']

    load_stats(answer_list, guess_list, letter_freq)