import os
import sys
import argparse

import numpy as np
import pandas as pd
import pickle
import string

from collections import defaultdict

from preprocessing import preprocess, score_word, apply_shannon_df

DIR_PATH = '.\\assets'

def normalize(df: pd.DataFrame) -> None:
    for i in range(1, 6):
        df[f'pos{i}_norm'] = df[f'pos{i}'] / df[f'pos{i}'].sum()

def load_pickle() -> dict:
    path = os.path.join(DIR_PATH, 'wordle-data.plk')
    if not os.path.exists(path):
        print('.plk file not found, running preprocessing')
        preprocess(verbose=True)
    with open(os.path.join(DIR_PATH, 'wordle-data.plk'), 'rb') as file:
        print('loading .plk file')
        return pickle.load(file)

def score_df(word: pd.DataFrame, freq: pd.DataFrame) -> None:
    word['score'] = word['word'].apply(
        lambda row: sum(
            freq.loc[freq['letter'] == c, f'pos{i}_norm'].iloc[0]
            for i, c in enumerate(row, 1)
        )
    )

def choose_word(answer_df: pd.DataFrame, entropy_df: pd.DataFrame) -> None:

    pass

def query_word(word: str, entropy_df: pd.DataFrame) -> float:
    entry = entropy_df[entropy_df['word'] == word]
    if len(entry) == 0: return -1
    else: return entry['entropy'].iloc[0]

def check_guess():
    """
    Handles guess checking, returns a tuple of letters 
    """
    pass

def filter_words(guess: str, guess_pattern: str, word_df: pd.DataFrame) -> pd.DataFrame:
    """
    
    """
    mask = word_df['word'].apply(score_word, args=(guess, )) == guess_pattern
    return word_df[mask]

def display_word_df(word_df: pd.DataFrame, rows: int = 10) -> None:
    mask = word_df['is_answer'] == True
    combined = pd.concat([word_df[mask].reset_index(drop=True), word_df[~mask].reset_index(drop=True)], axis=1)
    print(combined.head(rows))


data = load_pickle()

answer_df = data['answer_df']
guess_df = data['guess_df']
freq_df = data['freq_df']
entropy_df = data['entropy_df']

#choose_word(answer_df, entropy_df)

stop = False

word_df = entropy_df.copy()

while True:
    display_word_df(word_df)
    print(f'Best predicted word is \"{word_df['word'].iloc[0]}\", {word_df['entropy'].iloc[0]}')

    while True:
        inputs = input(
'''\nInput one of the following:
\tguess [input guess e.g. 'slate'] [output pattern e.g. '--g-y']
\tquery [input guess]
\tstop\n\n'''
        ).split(' ')

        match inputs[0]:
            case 'guess':
                word, pattern = inputs[1], inputs[2]
                word_df = filter_words(word, pattern, word_df)
                apply_shannon_df(word_df, answer_df)
                break
            case 'query':
                query = inputs[1]
                bits = query_word(query, word_df)
                print(f'***QUERIED {query}, bits: {bits}')
                continue
            case 'stop':
                stop = True
                break
            case _:
                continue

    if stop: break
    elif len(word_df) >= 1: continue
    else:
        print('ERROR')
        break