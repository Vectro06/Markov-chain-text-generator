"""
Authors: Gustav Klasson(gklasson@kth.se),
Alexander Söderberg(alsoderb@kth.se),
Philip Vukoje(vukoje@kth.se),
Nils Jansson(niljan@kth.se),
Erik Siegbahn(ejsi@kth.se)

Markovkedjor 7
"""

import numpy as np
import re

class Markov:

    def __init__(self, file_names):
        self.file_names = file_names
        self.word_lookup = {}
        self.pairs = {}
        self.row_count = 0
        self.last_word_of_line = ""

    def tokenize(self, symbols):
        words = re.findall(r'\w+', symbols)
        words = [x.lower() for x in words]
        return words

    def generate_matrix(self):
        """Generate a transition matrix"""
        
        for file in self.file_names:
            is_first = True
            previous_word = ""
            with open(file, "rt", encoding="utf-8") as f:
                for x in f:
                    words = self.tokenize(x)
                    
                    for word in words:
                        if not word in self.word_lookup.values():
                            self.word_lookup[self.row_count] = word
                            self.row_count += 1
                        
                        if is_first:
                            is_first = False
                            previous_word = word
                            continue
                        
                        if (previous_word, word) in self.pairs.keys():
                            self.pairs[(previous_word, word)] += 1
                        else:
                            self.pairs[(previous_word, word)] = 1

                        previous_word = word
        
        self.word_to_index = {word: index for index, word in self.word_lookup.items()}
        
        transition_matrix = np.zeros((self.row_count, self.row_count), dtype=float)
        
        for (previous_word, next_word), count in self.pairs.items():
            i = self.word_to_index[previous_word]
            j = self.word_to_index[next_word]
            transition_matrix[i, j] = count
        
        #axis=1 innebär att vi går längs raderna (axis=0 för kolonner)
        row_sums = transition_matrix.sum(axis=1, keepdims=True)
        
        row_sums[row_sums == 0] = 1
        transition_matrix = transition_matrix / row_sums
        
        return transition_matrix
    
    def generate_text(self, transition_matrix, length=20):
        """Generate text using the transition_matrix by using np.random.choice and using
        each row in the transition_matrix as weights for the probabilities"""
        
        current_index = self.word_to_index["the"]
        text_string = self.word_lookup[current_index]
        
        for i in range(length - 1):
            probs = transition_matrix[current_index]

            if probs.sum() == 0:
                break

            #p=probs tar in en 1-D array (I det här fallet en rad) och använder elementen som vikter vid slumpandet av nästa index.
            next_index = np.random.choice(self.row_count, p=probs)
            next_word = self.word_lookup[next_index]
            if not str.isalpha(next_word[0]):
                text_string += next_word
            else:
                text_string += " " + next_word
            current_index = next_index

        return text_string