import re


def tokenize_and_remove_stopwords(text):

    # Define stop words

    stop_words = {
        "this",
        "is",
        "a",
        "an",
        "the",
        "of",
        "and",
        "in",
        "on",
        "for",
        "to",
        "with",
        "are",
        "was",
        "were",
        "be",
        "been",
        "being",
        "it",
        "that",
        "as",
        "at",
        "by",
        "from",
        "or",
        "but",
    }


    # Tokenize text

    tokens = re.findall(r"\w+|[^\w\s]", text)

    # Remove stop words

    filtered_tokens = [word for word in tokens if word.lower() not in stop_words]

    return filtered_tokens


def main():

    text = (
        "This is a sample sentence, showing of the stop words removal and tokenization."
    )

    processed_text = tokenize_and_remove_stopwords(text)

    print("Original text:")

    print(text)

    print("\nTokenized text with stop words removed:")

    print(processed_text)


if __name__ == "__main__":

    main()
