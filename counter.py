from collections import Counter


import re

def tokenize(text: str) -> list[str]:
    return re.findall(r"\b\w+\b", text.lower())

print(tokenize("Linux manages memory!"))

def bag_of_words(text: str) -> dict[str, int]:
    return Counter(tokenize(text))

print(bag_of_words("linux is a kernel kernel"))