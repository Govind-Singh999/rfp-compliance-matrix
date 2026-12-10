"""Extract numbered must/shall clauses into a human-reviewed requirement checklist."""
import re

def run(data):
    rows=[]
    for i,line in enumerate(data['text'].splitlines(),1):
        if re.search(r'\b(?:must|shall|required)\b',line,re.I):
            m=re.match(r'\s*(\d+(?:\.\d+)*)[.)]?\s+',line)
            rows.append({'line':i,'clause':m.group(1) if m else None,'text':line.strip(),'status':'review_required','negation':bool(re.search(r'\b(?:must|shall)\s+not\b',line,re.I))})
    return rows

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__ or 'JSON command line tool')
    parser.add_argument('input',nargs='?',default=str(Path(__file__).with_name('example.json')))
    args=parser.parse_args()
    print(json.dumps(run(json.loads(Path(args.input).read_text(encoding='utf-8'))),indent=2,ensure_ascii=False))
