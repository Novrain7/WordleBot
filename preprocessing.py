import os
import sys
import argparse

import string
import numpy as np
import pickle

DIR_PATH = './assets'

answer_list = list()
guess_list = list()
letter_freq = list({ c: 0 for c in string.ascii_lowercase } for _ in range(5))

def preprocess(debug=False):
    with open(os.path.join(DIR_PATH, 'wordle-allowed-guesses.txt'), 'r', encoding='utf-8') as file:
        for line in file:
            guess_list.append(line.strip())
    with open(os.path.join(DIR_PATH, 'wordle-answers-alphabetical.txt'), 'r', encoding='utf-8') as file:
        for line in file:
            word = line.strip()
            answer_list.append(line.strip())
            for i, char in enumerate(word):
                letter_freq[i][char] += 1
    with open(os.path.join(DIR_PATH, 'wordle-data.plk'), 'wb') as file:
        data = { 'answer_list' : answer_list,
                 'guess_list' : guess_list,
                 'letter_freq' : letter_freq }
        pickle.dump(data, file)
    if debug:
        for word in answer_list:
            print(word)
        for (c, i) in letter_freq[1].items():
            print(f'{c}: {i}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--debug', action='store_true')

    args = parser.parse_args()

    preprocess(args.debug)