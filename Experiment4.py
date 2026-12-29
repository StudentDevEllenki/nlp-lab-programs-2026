def wsd(word, sentence):

    # Simple Word Sense Disambiguation without WordNet.

    sentence = sentence.lower()

    senses = {
        "bank": {
            "money": "a financial institution that accepts deposits and provides loans",
            "river": "the land alongside or sloping down to a river",
        },
        "bat": {
            "baseball": "a club used for hitting a ball in baseball",
            "animal": "a flying mammal with wings",
        },
        "crane": {
            "construction": "a machine used for lifting heavy objects",
            "bird": "a large bird with long legs and neck",
        },
        "light": {
            "lamp": "a source of illumination",
            "weight": "not heavy; having little weight",
        },
        "bass": {
            "fish": "a type of fish caught for food or sport",
            "sound": "a low musical tone or voice",
        },
    }

    if word == "bank":

        if "money" in sentence or "deposited" in sentence:

            return senses[word]["money"]

        return senses[word]["river"]

    elif word == "bat":

        if "baseball" in sentence or "player" in sentence:

            return senses[word]["baseball"]

        return senses[word]["animal"]

    elif word == "crane":

        if "construction" in sentence or "loads" in sentence:

            return senses[word]["construction"]

        return senses[word]["bird"]

    elif word == "light":

        if "turn on" in sentence or "lamp" in sentence:

            return senses[word]["lamp"]

        return senses[word]["weight"]

    elif word == "bass":

        if "fishing" in sentence or "caught" in sentence:

            return senses[word]["fish"]

        return senses[word]["sound"]

    return "No appropriate sense found"


def main():

    words = ["bank", "bat", "crane", "light", "bass"]

    sentences = [
        "I deposited money in the bank.",
        "The baseball player swung the bat.",
        "The crane lifted heavy loads at the construction site.",
        "Turn on the light, please.",
        "He caught a large bass while fishing.",
    ]

    for word, sentence in zip(words, sentences):

        print(f"Word: {word}")

        print(f"Sentence: {sentence}")

        print(f"Sense: {wsd(word, sentence)}\n")


if __name__ == "__main__":

    main()
