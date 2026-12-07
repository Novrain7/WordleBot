import os
import argparse

import string
import pandas as pd
import pickle

DIR_PATH = '.\\assets'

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

    pickle_path = os.path.join(DIR_PATH, 'wordle-data.plk')

    with open(pickle_path, 'wb') as file:
        if verbose: print(f'saving to {pickle_path}')
        data = { 'answer_df' : answer_df,
                 'guess_df' : guess_df,
                 'freq_df' : freq_df }
        pickle.dump(data, file)
        
    if debug:
        print(freq_df)
        print(len(answer_df))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--debug', action='store_true')
    parser.add_argument('-v', '--verbose', action='store_true')

    args = parser.parse_args()

    preprocess(debug=args.debug, verbose=args.verbose)