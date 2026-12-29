import re


def porter_stemming(text):

    # Applies simple stemming to the input text.
    # Tokenize the text

    tokens = re.findall(r"\w+|[^\w\s]", text)

    # Simple suffix removal

    stemmed_tokens = []

    for token in tokens:

        word = token.lower()

        if word.endswith("ing") and len(word) > 5:

            word = word[:-3]

        elif word.endswith("ed") and len(word) > 4:

            word = word[:-2]

        elif word.endswith("ly") and len(word) > 4:

            word = word[:-2]

        elif word.endswith("ers") and len(word) > 5:

            word = word[:-3]

        elif word.endswith("er") and len(word) > 4:

            word = word[:-2]

        elif word.endswith("s") and len(word) > 3:

            word = word[:-1]

        stemmed_tokens.append(word)

    return " ".join(stemmed_tokens)


def main():

    text = "It is important to be very pythonly while you are pythoning with python. All pythoners have pythoned poorly at least once."

    stemmed_text = porter_stemming(text)

    print("Original text:")

    print(text)

    print("\nStemmed text using stemming algorithm:")

    print(stemmed_text)


if __name__ == "__main__":

    main()
