import os
import argparse
import pandas as pd
import numpy as np
import pickle

from tqdm import tqdm

import string

from collections import defaultdict
from collections.abc import Iterable

DIR_PATH = '.\\assets'

tqdm.pandas(desc='processing rows')

def score_word(a: str, b: str) -> str:
    '''
    Encodes the wordle result given guess word b against answer word a.
    As per wordle convention, exact matches are assigned green, remaining duplicates 
    and non exact matches are given yellow, extra duplicates and nonmatches are 
    given grey.
    '''
    pattern = ['-'] * len(b)
    count = defaultdict(int)
    for c in a: count[c] += 1
    for i in range(len(b)):
        if b[i] == a[i]:
            count[b[i]] -= 1
            pattern[i] = 'g'
    for i in range(len(b)):
        if pattern[i] == '-' and count[b[i]] > 0:
            count[b[i]] -= 1
            pattern[i] = 'y'
    return ''.join(pattern)


def shannon_entropy(word: str, answers: Iterable[str]) -> float:
    '''
    Calculates the Shannon entropy of a guessed word againt a list of word answers,
    making use of wordle scoring for encoding
    '''
    encoding = [ score_word(answer, word) for answer in answers ]
    count = defaultdict(int)
    for pattern in encoding: count[pattern] += 1

    n = float(len(answers))
    bits = 0.0

    for k, e in count.items():
        #print(k, e, e/n)
        bits -= (e / n) * np.log2(e / n)

    return bits

def apply_shannon_df(word_df: pd.DataFrame, answer_df: pd.DataFrame) -> pd.DataFrame:
    word_df['entropy'] = word_df['word'].progress_apply(shannon_entropy, args=(answer_df['word'].tolist(), ))
    return word_df.sort_values(by='entropy', ascending=False, ignore_index=True)


def preprocess(debug: bool = False, verbose: bool = False) -> None:
    '''
    preprocesses wordle word data into four dataframes and stores them in a local .plk file
    answer_df stores a list of all possible wordle answers
    guess_df stores a list of all possible wordle guesses excluding answers
    freq_df stores a letter position frequency analysis
    entropy_df stores the calculated Shannon entropy information gain of every word in both 
        guess and answer datasets using their wordle scoring for encoding
    '''
    answer_df = None
    guess_df = None

    freq_df = pd.DataFrame((c for c in string.ascii_lowercase), columns=['letter'])
    freq_df[['pos1', 'pos2', 'pos3', 'pos4', 'pos5']] = 0

    guess_path = os.path.join(DIR_PATH, 'wordle-allowed-guesses.txt')
    answer_path = os.path.join(DIR_PATH, 'wordle-answers-alphabetical.txt')

    # reading in dataset .txt files
    with open(guess_path, 'r', encoding='utf-8') as file:
        if verbose: print(f'reading guess list at {guess_path}')
        guess_df = pd.DataFrame([line.strip() for line in file], columns=['word'])
            
    with open(answer_path, 'r', encoding='utf-8') as file:
        if verbose: print(f'reading answer list at {answer_path}')
        answers = list()
        for line in file:
            word = line.strip()
            answers.append(word)
            for i, char in enumerate(word, 1):
                freq_df.loc[freq_df['letter'] == char, f'pos{i}'] += 1
        answer_df = pd.DataFrame(answers, columns=['word'])

    # generates Shannon entropy bits
    entropy_df = pd.concat([answer_df, guess_df], ignore_index=True)
    entropy_df['is_answer'] = entropy_df['word'].isin(answer_df['word'])

    entropy_df = apply_shannon_df(entropy_df, answer_df)

    # saving data to pickle
    pickle_path = os.path.join(DIR_PATH, 'wordle-data.plk')

    with open(pickle_path, 'wb') as file:
        if verbose: print(f'saving to {pickle_path}')
        data = { 'answer_df' : answer_df,
                 'guess_df' : guess_df,
                 'freq_df' : freq_df,
                 'entropy_df' : entropy_df
                }
        pickle.dump(data, file)
        
    if debug:
        print(freq_df)
        print(len(answer_df))
        print(entropy_df.head())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--debug', action='store_true')
    parser.add_argument('-v', '--verbose', action='store_true')

    args = parser.parse_args()

    preprocess(debug=args.debug, verbose=args.verbose)