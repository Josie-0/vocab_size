import pandas as pd
import re

# 1. 读取你的 CSV
vocab_df = pd.read_csv("vocab_with_levels.csv")  # columns: word, level, known

# 2. 读取 US/UK mapping 文件
# 假设 mapping.txt 一行一个词组，形如 haemolyse/hemolyze
us_uk_list = []

if __name__ == '__main__':
    with open("uk_us_raw.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            # 匹配斜杠词组
            match = re.match(r'(\w+)/(\w+)', line)
            if match:
                uk, us = match.groups()
                us_uk_list.append((uk, us))

    # 3. 遍历 mapping，添加 US 词到 CSV
    for uk, us in us_uk_list:
        if uk in vocab_df['word'].values and us not in vocab_df['word'].values:
            # 获取 UK 词的 level
            level = vocab_df.loc[vocab_df['word'] == uk, 'level'].values[0]
            # 添加 US 词
            vocab_df = pd.concat([vocab_df, pd.DataFrame({'word':[us], 'level':[level], 'known':[0]})],
                                 ignore_index=True)

    # 4. 保存新 CSV
    vocab_df.to_csv("vocab_with_variants.csv", index=False, encoding="utf-8")
    print("US variants added and leveled according to UK spelling.")