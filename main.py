import random
st = input("Enter message: ")
words = st.split()

choice = input("Enter 1 for coding and 0 for decoding ")

new_words = []

def random_char(n):
    return "".join(chr(random.randint(ord("a"), ord("z"))) for _ in range(n))

if choice == "1":
    for word in words:
        if len(word) <= 2:
            n_word = word[::-1]
            new_words.append(n_word)

        else:
            ran1 = random_char(3)
            ran2 = random_char(3)

            n_word = ran1 + word[1:] + word[0] + ran2
            new_words.append(n_word)

    print(" ".join(new_words))

elif choice == "0":
    for word in words:
        if len(word) <= 2:
            n_word = word[::-1]
            new_words.append(n_word)

        else:
            n_word = word[3:-3]
            n_word = n_word[-1] + n_word[:-1]
            new_words.append(n_word)

    print(" ".join(new_words))


else:
    print("Invalid input")

