import re
import jieba

def tokenize(text):
    """中文使用 jieba 分词，英文按单词切分。"""
    words = []
    for seg in jieba.cut(text):
        seg = seg.strip()
        if not seg:
            continue
        if re.match(r"[a-zA-Z]+$", seg):
            words.append(seg.lower())
        elif re.match(r"[\u4e00-\u9fff]+$", seg):
            words.append(seg)
    return words
