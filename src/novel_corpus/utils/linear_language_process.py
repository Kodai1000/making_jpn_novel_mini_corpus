from fugashi import Tagger
from collections import defaultdict
import pandas as pd

class linear_language_process:
    def __init__(self):
        self.tagger = Tagger()

    def morphological_analysis(self, texts):
        collection = []

        for text in texts:
            tokens = []

            for word in self.tagger(text):
                lemma = word.feature.lemma
                pos = word.feature.pos1  # 大分類
                tokens.append(f"{lemma}_{pos}")

            collection.append(tokens)

        return collection

    def co_occurrence_pairs(self, morphological_texts, window_size):
        pairs = []

        for tokens in morphological_texts:
            for i, token in enumerate(tokens):
                for j in range(1, window_size + 1):
                    if i + j < len(tokens):
                        pairs.append((token, tokens[i + j]))

        return pairs

    def build_dataframe_matrix(self, pairs):
        df = pd.DataFrame(pairs, columns=["word1", "word2"])
        matrix = pd.crosstab(df["word1"], df["word2"])
        return matrix
