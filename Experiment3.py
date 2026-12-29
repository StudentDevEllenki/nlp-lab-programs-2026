import nltk

import random

from nltk.tokenize import wordpunct_tokenize


def word_analysis(text):

    # Analyzes the given text to calculate the frequency of occurrence of each word.

    tokens = wordpunct_tokenize(text)

    word_freq = nltk.FreqDist(tokens)

    return word_freq


def word_generation(text, num_words=10):

    # Generates words using a simple Markov chain.
    tokens = wordpunct_tokenize(text)

    # Create word transition pairs

    markov_chain = {}

    for i in range(len(tokens) - 1):

        current_word = tokens[i]

        next_word = tokens[i + 1]

        if current_word not in markov_chain:

            markov_chain[current_word] = []

            markov_chain[current_word].append(next_word)

            # Generate words

            current_word = random.choice(tokens)

            generated_words = [current_word]

    for _ in range(num_words - 1):

        if current_word in markov_chain:

            current_word = random.choice(markov_chain[current_word])

            generated_words.append(current_word)

        else:

            break

    return generated_words


def main():

    # Main function to demonstrate word analysis and generation.

    text = "The quick brown fox jumps over the lazy dog. The dog barks loudly. The fox runs away quickly."

    # Word analysis

    word_freq = word_analysis(text)

    print("Word Analysis:")

    print(word_freq.most_common(5))

    # Word generation

    generated_words = word_generation(text)

    print("\nWord Generation:")

    print(generated_words)


if __name__ == "__main__":

    main()
