"""Export one selected source. Output is saved after each complete page."""
import argparse
import csv
import html
import json
from pathlib import Path
from budget import execute, options, start
from report import report, read_page, safe


SEARCH='xiaohongshu.notes.search'
LIST='xiaohongshu.notes.comments.list'
EXTRA='json'


def select(b, a):
    if a.id:
        return {'id': a.id}
    if getattr(a, 'url', None):
        return {'url': a.url}
    if not a.query:
        raise ValueError('Provide --id or --query')
    rows = b.call(SEARCH, {'query': a.query})['data']['items']
    if not rows:
        raise ValueError('No matches')
    for i, row in enumerate(rows, 1):
        print(i, json.dumps([row.get(k) for k in ('id','name','title','url')], ensure_ascii=False))
    choice = a.pick or int(input('Select one result by number, 0 to stop: '))
    if not 1 <= choice <= len(rows) or not rows[choice-1].get('id'):
        raise ValueError('No valid selection')
    return {'id': rows[choice-1]['id']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options(parser)
    source = parser.add_mutually_exclusive_group()
    source.add_argument('--id')
    source.add_argument('--query')
    if EXTRA == 'json':
        source.add_argument('--url')
    parser.add_argument('--pick', type=int)
    parser.add_argument('--out', type=Path, default=Path('export'))
    a = parser.parse_args()
    b = start(a, a.max_pages + int(bool(a.query)))
    if a.dry_run:
        return
    if not b and (a.id or a.query or getattr(a, 'url', None)):
        raise ValueError('Add --live with caps to use real inputs')
    a.out.mkdir(mode=0o700)
    if b:
        pages = b.pages(LIST, select(b, a), a.max_pages)
    else:
        pages = map(read_page, json.loads(Path(__file__).with_name('sample.json').read_text()))
    saved = []
    with (a.out/'rows.csv').open('x', encoding='utf-8-sig', newline='') as f:
        writer = None
        for row in report(pages):
            if writer is None:
                writer = csv.DictWriter(f, fieldnames=list(row))
                writer.writeheader()
            writer.writerow({k:safe(v) for k,v in row.items()})
            f.flush()
            saved.append(row)
    if EXTRA == 'json':
        content = json.dumps(saved, ensure_ascii=False, indent=2)
    else:
        content = '# Article index\n\n<pre>\n' + '\n'.join(
            html.escape(' | '.join(str(r.get(k) or '') for k in ('published_at','title','url')))
            for r in saved) + '\n</pre>\n'
    (a.out/('rows.'+EXTRA)).write_text(content, encoding='utf-8')
    print(len(saved), 'rows', a.out)


if __name__ == '__main__':
    execute(main)
