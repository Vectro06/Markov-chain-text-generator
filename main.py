"""
Authors: Gustav Klasson(gklasson@kth.se),
Alexander Söderberg(alsoderb@kth.se),
Philip Vukoje(vukoje@kth.se),
Nils Jansson(niljan@kth.se),
Erik Siegbahn(ejsi@kth.se)

Markovkedjor 7
"""

from modelv2 import *

file_names = ["frankenstein.utf8", "2554.txt"]

def main() -> None:
    
    
    text_generator = Markov(file_names)
    transition_matrix = text_generator.generate_matrix()
    print(text_generator.generate_text(transition_matrix, length=50))

if __name__ == "__main__":
    main()