"""
Authors: Gustav Klasson(gklasson@kth.se),
Alexander Söderberg(alsoderb@kth.se),
Philip Vukoje(vukoje@kth.se),
Nils Jansson(niljan@kth.se),
Erik Siegbahn(ejsi@kth.se)

Markokedjor 7
"""

import numpy as np
import re

class Markov:

    def __init__(self, file_names):
        self.file_names = file_names
        self.current_words = {}
        self.resulting_words = {}
        self.probablities = {}
        self.column_count = 0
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
            previous_combo = ()
            with open(file, "rt", encoding="utf-8") as f:
                for x in f:
                    words = self.tokenize(x)
                    
                    if is_first and len(words) > 1:
                        previous_combo = (words.pop(0), words.pop(0))
                        self.current_words[previous_combo] = self.row_count
                        is_first = False

                    for word in words:
                        if not previous_combo in self.current_words.keys():
                            self.current_words[previous_combo] = self.row_count
                            self.row_count += 1

                        if not word in self.resulting_words.values():
                            self.resulting_words[self.column_count] = word
                            self.column_count += 1
                        
                        if (previous_combo, word) in self.probablities.keys():
                            self.probablities[(previous_combo, word)] += 1
                        else:
                            self.probablities[(previous_combo, word)] = 1

                        previous_combo = (previous_combo[1], word)
        
        self.word_to_index = {word: value for value, word in self.resulting_words.items()}
        
        transition_matrix = np.zeros((self.row_count, self.column_count), dtype=float)
        
        for (previous_combo, next_word), count in self.probablities.items():
            i = self.current_words[previous_combo]
            j = self.word_to_index[next_word]
            transition_matrix[i, j] = count
        
        #axis=1 innebär att vi går längs raderna (axis=0 för kolonner)
        row_sums = transition_matrix.sum(axis=1, keepdims=True)
        print(type(row_sums))
        print(row_sums)
        
        row_sums[row_sums == 0] = 1
        transition_matrix = transition_matrix / row_sums
        
        return transition_matrix
    
    def generate_text(self, transition_matrix, length=20):
        """Generate text using the transition_matrix by using np.random.choice and using
        each row in the transition_matrix as weights for the probabilities"""
        
        data = self.tokenize(str(input("Välj början på meningen: ")))

        current_words = (data[-2], data[-1])
        try:
            current_index = self.current_words[current_words]
        except KeyError:
            current_words = ("i", "am")
            current_index = self.current_words[current_words]

        text_string = " ".join(data)
        
        for i in range(length - 2):
            probs = transition_matrix[current_index]
            print(probs)
            if probs.sum() == 0:
                break

            #p=probs tar in en 1-D array (I det här fallet en rad) och använder elementen som vikter vid slumpandet av nästa index.
            next_index = np.random.choice(self.column_count, p=probs)
            next_word = self.resulting_words[next_index]
            if not str.isalpha(next_word[0]):
                text_string += next_word
            else:
                text_string += " " + next_word
            
            current_words = (current_words[1], next_word)
            current_index = self.current_words[current_words]
            

        return text_string