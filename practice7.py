# Write a program using function to remove a word from a list of words and strip it at the same time


def rem(l, word):
    n = []
    for item in l:
        item = item.strip()  # aage-peeche space hata do
        if item != word:     # agar yeh word hai jisko hataana hai toh skip karo
            n.append(item)   # nahi toh list mein daal do
    return n
