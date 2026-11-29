import os
import sys
import argparse

from collections import defaultdict
import numpy as np
import pickle

from preprocessing import preprocess

DIR_PATH = './assets/'

answer_list = None
guess_list = None
letter_freq = None

def load_pickle():
    path = os.path.join(DIR_PATH, 'wordle-data.plk')
    if not os.path.exists(path):
        print('.plk file not found, running preprocessing')
        preprocess()
    with open(os.path.join(DIR_PATH, 'wordle-data.plk'), 'rb') as file:
        print('loading .plk file')
        data = pickle.load(file)
        answer_list = data['answer_list']
        guess_list = data['guess_list']
        letter_freq = data['letter_freq']

    #for word in answer_list: print(word)

if __name__ == '__main__':
    load_pickle()