import pandas as pd

# ---------- 1. 读取你的 SCOWL 清洗 CSV ----------
vocab_df = pd.read_csv("vocab_clean.csv")


# ---------- 2. 定义清理函数 ----------
def clean_word(word):
    """
    去掉括号及其中内容，并去掉首尾空格
    """
    return word.split("(", 1)[0].strip()


# ---------- 3. 读取 CEFR 词汇表 ----------
levels = ["a1", "a2", "b1", "b2", "c1"]
level_words = {}

if __name__ == '__main__':
    for level in levels:
        with open(f"cefr/{level}.txt", "r", encoding="utf-8") as f:
            words = set(clean_word(line.strip()) for line in f if line.strip())
            level_words[level.upper()] = words  # 大写：A1、A2...

    # ---------- 4. 标记 level ----------
    for lvl, words in level_words.items():
        vocab_df.loc[vocab_df['word'].isin(words), 'level'] = lvl

    # ---------- 5. 剩余单词标记为 C2（可选） ----------
    vocab_df['level'].fillna('C2', inplace=True)

    # ---------- 6. 保存最终 CSV ----------
    vocab_df.to_csv("vocab_with_levels.csv", index=False, encoding="utf-8")
