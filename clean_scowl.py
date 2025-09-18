import pandas as pd

with open("scowl_british_base.txt", "r", encoding="latin-1") as f:
    words = [line.strip() for line in f if line.strip()]

cleaned_set = set()


def normalize(word):
    if len(word) < 3:
        pass
    elif word.endswith("s"):
        word_without_s = word[:-1]
        if word_without_s not in cleaned_set:
            cleaned_set.add(word)
    elif word.endswith("d"):
        word_without_d = word[:-1]
        if word_without_d not in cleaned_set:
            cleaned_set.add(word)
    else:
        cleaned_set.add(word)
    return cleaned_set


if __name__ == "__main__":
    for word in words:
        base = normalize(word)

    df = pd.DataFrame({
        "word": list(cleaned_set),
        "level": [""]*len(cleaned_set),
        "known": [0]*len(cleaned_set)
    })

    df.to_csv("vocab_clean.csv", index=False)
