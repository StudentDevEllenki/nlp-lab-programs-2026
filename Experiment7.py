# Morphological Analysis, N-Grams and Laplace Smoothing

# No external libraries required

# Function 1: Morphological Analysis


def morphological_analysis(word):

    if word.endswith("ing"):

        word = word[:-3]

        if len(word) > 1:

            if word[-1] == word[-2]:

                word = word[:-1]

    return word


# Function 2: Generate N-Grams


def generate_ngrams(words, n):

    result = []

    for i in range(len(words) - n + 1):

        group = tuple(words[i : i + n])

        result.append(group)

    return result


# Function 3: Laplace Smoothing


def laplace_smoothing(words, n):

    ngrams = generate_ngrams(words, n)

    vocabulary_size = len(set(words))

    probabilities = []

    for gram in ngrams:

        context = gram[:-1]

        gram_count = ngrams.count(gram)

        context_count = 0

        for i in range(len(words) - n + 1):

            current_context = tuple(words[i : i + n - 1])

            if current_context == context:

                context_count += 1

        numerator = gram_count + 1

        denominator = context_count + vocabulary_size

        probability = numerator / denominator

        probabilities.append((gram, probability))

    return probabilities


# Main Function


def main():

    print("MORPHOLOGICAL ANALYSIS")

    word = "running"

    result = morphological_analysis(word)

    print("Original Word:", word)

    print("Root Word:", result)

    print()

    print("N-GRAM GENERATION")

    text = "The quick brown fox jumps over the lazy dog"

    print("Original Text:", text)

    words = text.split()

    n = 3

    trigrams = generate_ngrams(words, n)

    print()

    print("Generated Trigrams:")

    for gram in trigrams:

        print(gram)

    print()

    print("LAPLACE SMOOTHING")

    probabilities = laplace_smoothing(words, n)

    for gram, probability in probabilities:

        print(gram, ":", round(probability, 4))


# Execute Main Function

if __name__ == "__main__":

    main()
