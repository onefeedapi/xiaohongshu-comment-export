"""One run, one budget. Never retry an uncertain charge."""
import re
import sys
from decimal import Decimal
from uuid import uuid4


def usd(value):
    if not isinstance(value, str) or not re.fullmatch(r'[0-9]{1,7}(?:\.[0-9]{1,6})?', value):
        raise ValueError('Expected a USD decimal with up to six fractional digits')
    return Decimal(value)


class Budget:
    def __init__(self, client, price, total):
        self.client = client
        self.price, self.left = usd(price), usd(total)
        self.spent = Decimal(0)
        if min(self.price, self.left) <= 0:
            raise ValueError('Caps must be positive')

    def call(self, op, params):
        if self.left < self.price:
            raise ValueError('Remaining budget cannot cover another call at your cap')
        key = str(uuid4())
        print(op, 'request key', key, file=sys.stderr)
        body = self.client.call(op, params, max_price=str(self.price), idempotency_key=key)
        bill = body['meta']['billing']
        cost = usd(bill['amount'])
        if bill['currency'] != 'USD' or cost > self.price:
            raise ValueError('Invalid billing receipt')
        self.spent += cost
        self.left -= cost
        print('USD spent', self.spent, 'remaining', self.left, file=sys.stderr)
        if body['code'] != 'ok':
            raise ValueError('Unsuccessful request')
        return body

    def pages(self, op, params, count):
        seen = set()
        for _ in range(count):
            body = self.call(op, params)
            rows = body['data']['items']
            if not isinstance(rows, list):
                raise ValueError('Expected a list')
            yield rows
            page = body.get('page') or {}
            if page.get('has_more') is not True:
                return
            cursor = page.get('next_cursor')
            if not isinstance(cursor, str) or not cursor or cursor in seen:
                raise ValueError('Missing or repeated cursor')
            seen.add(cursor)
            params = dict(params, cursor=cursor)


def options(parser):
    parser.add_argument('--max-price', required=False)
    parser.add_argument('--max-budget', required=False)
    parser.add_argument('--max-pages', default=3, type=int)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--demo', action='store_true')
    parser.add_argument('--live', action='store_true')


def start(a, maximum):
    if not 1 <= a.max_pages <= 100:
        raise ValueError('Choose 1–100 pages')
    if a.live and a.demo:
        raise ValueError('Choose either --live or --demo')
    if a.dry_run or a.live:
        b = Budget(None, a.max_price, a.max_budget)
        if a.dry_run:
            print('0 paid requests made. Planned calls up to', maximum,
                  'USD range 0 to', min(b.price * maximum, b.left))
            return None
        from onefeedapi import OneFeedAPI
        b.client = OneFeedAPI()
        return b
    return None


def execute(main):
    try:
        main()
    except Exception as exc:
        reason = str(exc) if type(exc) is ValueError else type(exc).__name__
        sys.exit(f'Stopped ({reason}). Check receipts before retrying. Partial files are retained.')
