import re

# 读取字幕文件
with open("subtitles/The Lion King 1994-en.srt", "r", encoding="utf-8") as f:
    srt_text = f.read()

# 删除字幕编号和时间戳行
srt_text = re.sub(r'^\d+\s*$', '', srt_text, flags=re.MULTILINE)  # 删除编号
srt_text = re.sub(r'^\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}\s*$', '', srt_text, flags=re.MULTILINE)  # 删除时间戳

# 删除非英文字符（保留字母、空格和基本标点 . ! ? , ' -）
srt_text = re.sub(r'[^A-Za-z\s.,!?\'-]', '', srt_text)

# 将非句尾换行符替换为空格
# 如果换行符前不是 . ! ? 就替换为一个空格
srt_text = re.sub(r'(?<![.!?])\n', ' ', srt_text)

# 将多余空格合并为一个空格
srt_text = re.sub(r'\s+', ' ', srt_text)

srt_text = re.sub(r'([.!?])\s*', r'\1\n', srt_text)

# 2. 去掉多余空行
lines = [line.strip() for line in srt_text.split('\n') if line.strip()]

# 输出到新文件
with open("output/The Lion King 1994.txt", "w", encoding="utf-8") as f:
    f.write(srt_text)
