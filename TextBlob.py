from textblob import TextBlob, Word

sentence = "The striped bats are hanging on their feet and ate better foods."

blob = TextBlob(sentence)

print("Original Sentence:")

print(sentence)

print("\n----------------------------")

print("Lemmatization with POS tagging:")

for word, tag in blob.tags:

    if tag.startswith('J'):

        pos = 'a'

    elif tag.startswith('V'):

        pos = 'v'

    elif tag.startswith('N'):

        pos = 'n'

    elif tag.startswith('R'):

        pos = 'r'

    else:

        pos = 'n'

    lemma = Word(word).lemmatize(pos)

    print(f"{word} ({tag}) -> {lemma}")
