import json
from typing import Dict, List
from module.list_files import get_all_files
from th_ftse_keyword_analysis.keywordanalysis import (
    AnalysisResult,
    ftse_analysis,
    convert_to_csv,
    convert_to_json,
)
from th_ftse_keyword_analysis.tfidf import calculate_tfidf, tfidf_to_csv, tfidf_to_json

results:List[AnalysisResult] = []
results_distinct = []

files = get_all_files(".")
for file in files:
    print("file:", file)
    with open(file, "r", encoding="utf-8") as f:
        text = f.read()
        results.append(ftse_analysis(text, file))
        results_distinct.append(ftse_analysis(text, file, distinct=True))

with open("results.csv", "w", encoding="utf-8") as f:
    f.write(convert_to_csv(results))

with open("results_distinct.csv", "w", encoding="utf-8") as f:
    f.write(convert_to_csv(results_distinct))

with open("results.json", "w", encoding="utf-8") as f:
    json.dump(convert_to_json(results), f, ensure_ascii=False)

with open("results_distinct.json", "w", encoding="utf-8") as f:
    json.dump(convert_to_json(results_distinct), f, ensure_ascii=False)


word_networking = {}
max_network = 0

for document in results:
    length = len(document.keywords)
    for prime in range(len(document.keywords)):
        for run in range(prime+1,len(document.keywords)):
            if document.keywords[prime].keyword.mainword == document.keywords[run].keyword.mainword:
                continue 
            elif document.keywords[prime].keyword.mainword < document.keywords[run].keyword.mainword:
                key = f'"{document.keywords[prime].keyword.mainword}","{document.keywords[run].keyword.mainword}",'
            else:
                key = f'"{document.keywords[run].keyword.mainword}","{document.keywords[prime].keyword.mainword}",'
            word_networking[key] = word_networking.get(key,0) + 1
            if word_networking[key]>max_network:
                max_network = word_networking[key]
                
networking_buffer = '\ufeff"Word1","Word2","Weight"\n'
for relation in word_networking:
    networking_buffer += relation+f'"{(word_networking[relation]/max_network*9)+1}"\n'
    
with open("networking.csv", "w", encoding="utf-8") as f:
    f.write(networking_buffer)
    


tfidf = calculate_tfidf(results)

with open("tfidf.csv", "w", encoding="utf-8") as f:
    f.write(tfidf_to_csv(tfidf))

with open("tfidf.json", "w", encoding="utf-8") as f:
    json.dump(tfidf_to_json(tfidf), f, ensure_ascii=False)



overtime:Dict[str,List[AnalysisResult]] = {}
for result in results:
    timestamp = result.name[:result.name.rfind("\\")]
    if timestamp in overtime:
        overtime[timestamp].append(result)
    else:
        overtime[timestamp] = [result]
        
    
list_overtime:List[AnalysisResult] = [ overtime[timestamp] for timestamp in overtime]
    
tfidf = []
for timestamp in overtime:
    tfidf.extend( calculate_tfidf(overtime[timestamp]))

with open("overtime.csv", "w", encoding="utf-8") as f:
    f.write(tfidf_to_csv(tfidf))

with open("overtime.json", "w", encoding="utf-8") as f:
    json.dump(tfidf_to_json(tfidf), f, ensure_ascii=False)

