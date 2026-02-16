import pandas as pd
from novel_corpus.utils.base_dir import get_base_data_dir
from novel_corpus.utils.base_dir import make_dir
import json
from tqdm import tqdm

def save_dep_matrices(input_file, output_dir):
    make_dir(output_dir)
    with open(get_base_data_dir()/input_file, "r", encoding="utf-8") as f:
        co_occurrence_dict = json.load(f)
    for dep, word_dict in tqdm(co_occurrence_dict.items()):

        # 行と列に使う語を全部集める
        words = set()

        for word1, word2_dict in word_dict.items():
            words.add(word1)
            for word2 in word2_dict.keys():
                words.add(word2)

        words = sorted(list(words))

        # 0で初期化
        df = pd.DataFrame(0, index=words, columns=words)

        # 値を代入
        for word1, word2_dict in word_dict.items():
            for word2, count in word2_dict.items():
                df.loc[word1, word2] = count

        # 保存
        df.to_csv(get_base_data_dir()/f"{output_dir}/{dep}_matrix.csv", encoding="utf-8")
