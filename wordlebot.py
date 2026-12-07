import os
import sys
import argparse

import numpy as np
import pandas as pd
import pickle
import string

from collections import defaultdict

from preprocessing import preprocess, score_word, shannon_entropy

DIR_PATH = '.\\assets'

def normalize(df):
    for i in range(1, 6):
        df[f'pos{i}_norm'] = df[f'pos{i}'] / df[f'pos{i}'].sum()

def load_pickle():
    path = os.path.join(DIR_PATH, 'wordle-data.plk')
    if not os.path.exists(path):
        print('.plk file not found, running preprocessing')
        preprocess(verbose=True)
    with open(os.path.join(DIR_PATH, 'wordle-data.plk'), 'rb') as file:
        print('loading .plk file')
        return pickle.load(file)

def score_df(word, freq):
    word['score'] = word['word'].apply(
        lambda row: sum(
            freq.loc[freq['letter'] == c, f'pos{i}_norm'].iloc[0]
            for i, c in enumerate(row, 1)
        )
    )

def choose_word(answer_df : pd.DataFrame, guess_df, freq_df):
    """
    Analyzes the letter frequency data and calculates the most information
    removing guess
    """

    '''normalize(freq_df)
    score_df(answer_df, freq_df)
    score_df(guess_df, freq_df)

    answer_df.sort_values(by='score', ascending=False, inplace=True, ignore_index=True)
    guess_df.sort_values(by='score', ascending=False, inplace=True, ignore_index=True)

    print(answer_df.head())
    print(guess_df.head())
    print(guess_df[guess_df['word'] == 'oater'])'''

    word = 'slate'

    #answer_df['pattern'] = answer_df['word'].apply(score_word, args=(word,))
    print(shannon_entropy(word, answer_df['word']))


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

    choose_word(answer_df, guess_df, freq_df)
