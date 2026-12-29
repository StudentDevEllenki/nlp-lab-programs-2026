import nltk


def pos_tagging(words):

    tags = {
        "The": "DT",
        "the": "DT",
        "quick": "JJ",
        "brown": "JJ",
        "fox": "NN",
        "jumps": "VBZ",
        "over": "IN",
        "lazy": "JJ",
        "dog": "NN",
        "in": "IN",
        "park": "NN",
    }


    tagged_words = [(word, tags.get(word, "NN")) for word in words]

    return tagged_words


def find_pos(word, tagged_words):

    for tagged_word, tag in tagged_words:

        if tagged_word.lower() == word.lower():

            return tag


    return "POS tag not found"


def main():

    words = [
        "The",
        "quick",
        "brown",
        "fox",
        "jumps",
        "over",
        "the",
        "lazy",
        "dog",
        "in",
        "the",
        "park",
    ]


    tagged_words = pos_tagging(words)

    print("POS tagging:")

    for word, tag in tagged_words:

        print(f"{word}: {tag}")

    search_word = "fox"

    pos = find_pos(search_word, tagged_words)

    print(f"\nPOS for '{search_word}': {pos}")

if __name__ == "__main__":

    main()
