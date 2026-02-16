from datasets import load_dataset
from novel_corpus.utils.base_dir import get_base_data_dir
from tqdm import tqdm
import json

def get_dataset(file_name, work_ids=[], authors=[]):
    ds = load_dataset('globis-university/aozorabunko-clean')
    ds = ds.filter(lambda row: row['meta']['文字遣い種別'] == '新字新仮名')
    if len(work_ids) >= 1:
        ds = ds.filter(lambda row: int(row['meta']['作品ID']) in work_ids)
    if len(authors) >= 1:
        ds = ds.filter(lambda row: row['meta']['姓'] + row['meta']['名'] in authors)
    documents = {}
    for book in tqdm(ds['train']):
        documents[book['meta']['作品名']+"_"+book['meta']['姓']+"_"+book['meta']['名']+"_"+book['meta']['作品ID']] = book['text']
    
    with open(get_base_data_dir() / file_name, "w", encoding="utf-8") as f:
        json_data = json.dumps(documents, ensure_ascii=False, indent=2)
        f.write(json_data)