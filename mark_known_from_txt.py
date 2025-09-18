import pandas as pd


def mark_known_from_txt(mark_file,
                        vocab_csv="/Users/josieli/Desktop/scowl-2020.12.07/vocab_size/vocab_with_variants.csv"):
    """
    从一个 txt 文件里读取单词，把它们标记为 known=1
    """
    vocab_df = pd.read_csv(vocab_csv)

    # txt 中的单词转小写
    with open(mark_file, "r", encoding="utf-8") as f:
        known_words = set(line.strip().lower() for line in f if line.strip())

    # 在 vocab 里匹配并标记
    vocab_df.loc[vocab_df['word'].str.lower().isin(known_words), 'known'] = 1

    # 保存
    vocab_df.to_csv(vocab_csv, index=False, encoding="utf-8")
    print(f"Marked {len(known_words)} words as known in {vocab_csv}")


if __name__ == "__main__":
    mark_known_from_txt('/vocab_size/known_words.txt')
