"""Deterministic comparison of supplied filing excerpts. No model or paid API."""
from difflib import SequenceMatcher
import re

MAX_CHARS=120000
MAX_PARAGRAPHS=3000

def paragraphs(text):
    if not isinstance(text,str) or len(text)>MAX_CHARS:
        raise ValueError("Each excerpt must be text of at most 120,000 characters.")
    result=[re.sub(r"\s+"," ",p).strip() for p in re.split(r"\n\s*\n",text)]
    result=[p for p in result if p]
    if not result or len(result)>MAX_PARAGRAPHS:
        raise ValueError("Provide 1–3,000 nonempty paragraphs.")
    return result

def compare(previous,current):
    old,new=paragraphs(previous),paragraphs(current)
    matcher=SequenceMatcher(None,old,new,autojunk=False)
    changes=[]
    unchanged=0
    for kind,i,j,k,l in matcher.get_opcodes():
        if kind=="equal":
            unchanged+=j-i
            continue
        changes.append({"type":kind,"previous":old[i:j],"current":new[k:l]})
    return {"previousParagraphs":len(old),"currentParagraphs":len(new),"unchangedParagraphs":unchanged,"changes":changes,"method":"Exact normalized paragraph sequence comparison; not an assessment of materiality."}
