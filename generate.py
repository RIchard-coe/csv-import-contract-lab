import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def generate(destination):
    destination.mkdir(parents=True, exist_ok=True)
    for case in json.loads((ROOT / 'cases.json').read_text(encoding='utf-8')):
        (destination / (case['name'] + '.csv')).write_bytes(case['raw'].encode('utf-8'))

if __name__ == '__main__':
    generate(ROOT / 'fixtures')
