from novel_corpus.utils.dependency_morphological_analysis import dependency_morphological_analysis
from novel_corpus.utils.dependency_co_occurrence import dependency_co_occurrence
from novel_corpus.utils.save_dep_matrices import save_dep_matrices
from novel_corpus.utils.get_dataset import get_dataset

author = input("著者名を入力してください。")
get_dataset(f"data/texts/{author}.json", authors=[author])
dependency_morphological_analysis(f"data/texts/{author}.json", f"data/parsed/{author}_ginza.json")
dependency_co_occurrence(f"data/parsed/{author}_ginza.json", f"data/co_occurrence_dict/{author}.json")
save_dep_matrices(f"data/co_occurrence_dict/{author}.json", f"data/co_matrix/{author}")