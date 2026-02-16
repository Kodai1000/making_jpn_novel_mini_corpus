import json
from novel_corpus.utils.base_dir import get_base_data_dir
from collections import defaultdict
import json
from tqdm import tqdm

def dependency_co_occurrence(input_file, output_file):
    with open(get_base_data_dir()/input_file, "r", encoding="utf-8") as f:
        dependency_json = json.load(f)

    # dep → word1 → word2 → count
    co_occurrence_dict = defaultdict(
        lambda: defaultdict(lambda: defaultdict(int))
    )

    for title, sentences in tqdm(dependency_json.items()):
        for sentence_id, tokens in sentences.items():
            for token_id, token_info in tokens.items():
                head_index = token_info["head_index"]

                if str(head_index) != token_id:  # 自分自身を除外
                    word1 = f"{token_info['lemma']}_{token_info['pos']}"
                    head_token_info = tokens[str(head_index)]
                    word2 = f"{head_token_info['lemma']}_{head_token_info['pos']}"
                    dep = token_info["dependency"]

                    co_occurrence_dict[dep][word1][word2] += 1

    # JSON保存用に通常dictへ変換
    result = {
        dep: {
            word1: dict(word2_dict)
            for word1, word2_dict in word_dict.items()
        }
        for dep, word_dict in co_occurrence_dict.items()
    }

    with open(get_base_data_dir()/output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
