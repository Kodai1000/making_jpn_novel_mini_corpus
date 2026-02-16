import spacy
from novel_corpus.utils.base_dir import get_base_data_dir
import json
from tqdm import tqdm
import re


def dependency_morphological_analysis(input_file, output_file):
    #input_file -> テキスト集のjsonファイルのパス、output_file -> 解析結果を保存するjsonファイルのパス
    nlp = spacy.load("ja_ginza")

    with open(get_base_data_dir()/input_file, "r", encoding="utf-8") as f:
        texts = json.load(f)

    results_json = {}
    for text in tqdm(texts.items()):
        title = text[0]
        text_content = text[1]
        results_json[title] = {}
        sentences = re.split(r'[。！？\n]', text_content)
        for sentence_id, doc in enumerate(nlp.pipe(sentences)):
            results_json[title][sentence_id] = {}
            for token in doc:
                #インデックス、表層形、基本形、品詞、係り受けの種類、係り受け先のインデックス、係り受け先の表層形、基本形、品詞を取得
                results_json[title][sentence_id][token.i] = {
                    "text": token.text,
                    "lemma": token.lemma_,
                    "pos": token.pos_,
                    "dependency": token.dep_,
                    "head_index": token.head.i,
                }
    with open(get_base_data_dir()/output_file, "w", encoding="utf-8") as f:
        json.dump(results_json, f, indent=2, ensure_ascii=False)
        