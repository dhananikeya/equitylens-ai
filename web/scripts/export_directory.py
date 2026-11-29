import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
    source=ROOT/"data/sec_symbol_directory.json"
    target=ROOT/"web/generated/directory.json"
    target.parent.mkdir(parents=True,exist_ok=True)
    payload=json.loads(source.read_text()) if source.exists() else {"retrievedAt":None,"rows":[]}
    target.write_text(json.dumps(payload,ensure_ascii=False),encoding="utf-8")
if __name__=="__main__":main()
