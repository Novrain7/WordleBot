import os
import argparse
import pandas as pd
import numpy as np
import pickle

from tqdm import tqdm

import string

from collections import defaultdict

DIR_PATH = '.\\assets'

tqdm.pandas(desc='processing rows')

def score_word(a, b):
    '''
    Encodes the wordle result given guess word a against answer word b.
    As per wordle convention, exact matches are assigned green, remaining duplicates 
    and non exact matches are given yellow, extra duplicates and nonmatches are 
    given grey.
    '''
    pattern = ['-'] * len(a)
    count = defaultdict(int)
    for c in b: count[c] += 1
    for i in range(len(a)):
        if a[i] == b[i]:
            count[b[i]] -= 1
            pattern[i] = 'g'
    for i in range(len(a)):
        if pattern[i] == '-' and count[a[i]] > 0:
            count[a[i]] -= 1
            pattern[i] = 'y'
    return ''.join(pattern)

def shannon_entropy(word, answers):
    '''
    Calculates the Shannon entropy of a guessed word againt a list of word answers,
    making use of wordle scoring for encoding
    '''
    encoding = [ score_word(word, answer) for answer in answers ]
    count = defaultdict(int)
    for pattern in encoding: count[pattern] += 1

    n = float(len(answers))
    bits = 0.0

    for k, e in count.items():
        #print(k, e, e/n)
        bits -= (e / n) * np.log2(e / n)

    return bits

def preprocess(debug=False, verbose=False):
    answer_df = None
    guess_df = None

    freq_df = pd.DataFrame((c for c in string.ascii_lowercase), columns=['letter'])
    freq_df[['pos1', 'pos2', 'pos3', 'pos4', 'pos5']] = 0

    guess_path = os.path.join(DIR_PATH, 'wordle-allowed-guesses.txt')
    answer_path = os.path.join(DIR_PATH, 'wordle-answers-alphabetical.txt')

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

    entropy_df = pd.concat([answer_df, guess_df], ignore_index=True)
    entropy_df['is_answer'] = entropy_df['word'].isin(answer_df['word'])

    entropy_df['entropy'] = entropy_df['word'].progress_apply(shannon_entropy, args=(answer_df['word'].tolist(), ))
    entropy_df.sort_values(by='entropy', ascending=False, inplace=True, ignore_index=True)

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