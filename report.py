import argparse
import csv
import json
import re
from pathlib import Path


def read_page(body):
    if not isinstance(body,dict) or body.get('code','ok') != 'ok':
        raise ValueError('Expected a successful response')
    rows = (body.get('data') or {}).get('items')
    if not isinstance(rows,list) or not all(isinstance(row,dict) for row in rows):
        raise ValueError('Expected data.items')
    return rows


def safe(value):
    if isinstance(value,str) and value.lstrip().startswith(('=', '+', '-', '@', '＝', '＋', '－', '＠')):
        return "'" + value
    return value


def report(pages, keyword='coffee'):
    seen = set()
    for page in pages:
        for item in page:
            key = item.get('id')
            if key and key in seen:
                continue
            seen.add(key)
            text = re.sub(r'[\w.+-]+@[\w.-]+[.]\w+|(?<!\d)1[3-9]\d{9}(?!\d)', '[redacted]', item.get('text') or '')
            yield dict(id=key,text=text,likes=(item.get('metrics') or {}).get('likes'),published_at=item.get('published_at'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('files', nargs='*', type=Path)
    parser.add_argument('--out', type=Path, default=Path('report.csv'))
    parser.add_argument('--keyword', default='coffee')
    args = parser.parse_args()
    docs = ([json.loads(p.read_text(encoding='utf-8')) for p in args.files] if args.files
            else json.loads(Path(__file__).with_name('sample.json').read_text(encoding='utf-8')))
    rows = list(report([read_page(doc) for doc in docs], args.keyword))
    if not rows:
        parser.exit(0,'No rows. No CSV created.\n')
    with args.out.open('x',newline='',encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({k:safe(v) for k,v in row.items()})
    print(len(rows),'rows written to',args.out)
