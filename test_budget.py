import unittest
from unittest.mock import Mock
from budget import Budget


def body(amount='0.02'):
    return dict(code='ok', meta={'billing':dict(currency='USD',amount=amount)},
                page=dict(next_cursor='abc',has_more=True),data={'items':[{}]})


class TestBudget(unittest.TestCase):
    def setUp(self):
        self.c = Mock()
        self.c.call.return_value = body()
        self.b = Budget(self.c, '0.02','0.03')

    def test_before_sending(self):
        self.b.call('op', {})
        with self.assertRaises(ValueError):
            self.b.call('op', {})
        self.assertEqual(self.c.call.call_count, 1)
        self.assertEqual(self.c.call.call_args.kwargs['max_price'],'0.02')

    def test_timeout(self):
        self.c.call.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            list(self.b.pages('op',{},3))
        self.assertEqual(self.c.call.call_count,1)

    def test_missing(self):
        self.c.call.return_value = {}
        with self.assertRaises(KeyError):
            self.b.call('op',{})

    def test_bad_amount(self):
        for cost in ['NaN','-1','0.021','1e-8']:
            self.c.call.return_value = body(cost)
            with self.assertRaises(ValueError):
                self.b.call('op',{})

    def test_cursor(self):
        self.c.call.return_value = body('0')
        with self.assertRaises(ValueError):
            list(self.b.pages('op',{},5))
        self.assertEqual(self.c.call.call_count,2)
        self.assertEqual(self.c.call.call_args.args[1]['cursor'],'abc')

    def test_selection(self):
        from export import select
        from types import SimpleNamespace
        self.c.call.return_value = dict(body(),data={'items':[dict(id='one'),dict(id='two')]})
        self.assertEqual(select(self.b,SimpleNamespace(id=None,query='same',pick=2)),{'id':'two'})
