import re
import pandas as pd


def normalize_word(word, c1c2_words):
    lw = word.lower()

    # 1. 末尾是 `'`
    if lw.endswith("'"):
        lw = lw[:-1]

    # 2. 末尾是 `'s`
    elif lw.endswith("'s"):
        lw = lw[:-2]

    # 3. 如果不在词库里，且末尾是 d 且长度 > 3
    if lw not in c1c2_words and len(lw) > 3 and lw.endswith("d"):
        if lw[:-1] in c1c2_words:
            lw = lw[:-1]

    # 4. 如果不在词库里，且末尾是 s 且长度 > 3
    if lw not in c1c2_words and len(lw) > 3 and lw.endswith("s"):
        if lw[:-1] in c1c2_words:
            lw = lw[:-1]

    return lw


def extract_c1c2_words(file_path, vocab_csv="vocab_with_variants.csv", output_file="output.txt"):
    vocab_df = pd.read_csv(vocab_csv)
    c1c2_unknown = set(
        vocab_df[(vocab_df['level'].isin(['C1', 'C2'])) & (vocab_df['known'] == 0)]['word'].str.lower()
    )

    # 2. 读取文件内容
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    # 3. 提取所有单词（只保留字母和撇号）
    words = re.findall(r"[A-Za-z']+", text)

    # 4. 按规则处理 & 匹配 C1/C2
    output_words = []
    for w in words:
        lw = normalize_word(w, c1c2_unknown)
        if lw in c1c2_unknown:
            output_words.append(lw)

    # 5. 去重并保持顺序
    seen, ordered_words = set(), []
    for w in output_words:
        if w not in seen:
            seen.add(w)
            ordered_words.append(w)

    # 6. 写入结果
    with open(output_file, "w", encoding="utf-8") as f:
        for word in ordered_words:
            f.write(word + "\n")

    print(f"{len(ordered_words)} C1/C2 words written to {output_file}")


# 用法示例：
# extract_c1c2_words("subtitle.srt")
# extract_c1c2_words("script.txt")
if __name__ == "__main__":
    # extract_c1c2_words("subtitles/TheLionKing2019Film.srt", output_file="output/lion_king_output.txt")
    extract_c1c2_words("subtitles/lion_king_theater.txt", output_file="output/lion_king_output2.txt")
    # extract_c1c2_words("subtitles/lion_king_3.txt", output_file="output/lion_king_output3.txt")
    # extract_c1c2_words("subtitles/lion_king_theater_2.txt", output_file="output/lion_king_output4.txt")
