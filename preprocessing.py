import os
import argparse

import string
import pandas as pd
import pickle

DIR_PATH = './assets'

def preprocess(debug=False, verbose=False):
    answer_list = list()
    guess_list = list()
    letter_freq = list({ c: 0 for c in string.ascii_lowercase } for _ in range(5))

    df = pd.DataFrame((c for c in string.ascii_lowercase), columns=['letter'])
    df[['pos1', 'pos2', 'pos3', 'pos4', 'pos5']] = 0

    guess_path = os.path.join(DIR_PATH, 'wordle-allowed-guesses.txt')
    answer_path = os.path.join(DIR_PATH, 'wordle-answers-alphabetical.txt')

    with open(guess_path, 'r', encoding='utf-8') as file:
        if verbose: print(f'reading guess list at {guess_path}')
        for line in file:
            guess_list.append(line.strip())
    with open(answer_path, 'r', encoding='utf-8') as file:
        if verbose: print(f'reading answer list at {answer_path}')
        for line in file:
            word = line.strip()
            answer_list.append(line.strip())
            for i, char in enumerate(word, 1):
                df.loc[df['letter'] == char, f'pos{i}'] += 1

    pickle_path = os.path.join(DIR_PATH, 'wordle-data.plk')

    with open(pickle_path, 'wb') as file:
        if verbose: print(f'saving to {pickle_path}')
        data = { 'answer_list' : answer_list,
                 'guess_list' : guess_list,
                 'freq_data' : df }
        pickle.dump(data, file)
        
    if debug:
        for word in answer_list:
            print(word)
        for (c, i) in letter_freq[1].items():
            print(f'{c}: {i}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--debug', action='store_true')
    parser.add_argument('-v', '--verbose', action='store_true')

    args = parser.parse_args()

    preprocess(debug=args.debug, verbose=args.verbose)