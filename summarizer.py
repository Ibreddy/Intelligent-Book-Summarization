
import re
from rouge_score import rouge_scorer

def summarize(text, n=5):
    sentences = re.split(r'(?<=[.!?]) +', text)
    return " ".join(sentences[:n])

def rouge(ref, pred):
    scorer = rouge_scorer.RougeScorer(['rouge1','rougeL'], use_stemmer=True)
    return scorer.score(ref, pred)
