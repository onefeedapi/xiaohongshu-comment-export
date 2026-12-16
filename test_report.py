import json
import unittest
from pathlib import Path
from report import read_page,report,safe


class Tests(unittest.TestCase):
    def test_example(self):
        docs = json.loads(Path(__file__).with_name('sample.json').read_text(encoding='utf-8'))
        rows = list(report([read_page(x) for x in docs]))
        self.assertEqual([r['text'] for r in rows],['请问多少钱？','[redacted]'])

    def test_formula(self):
        self.assertEqual(safe(' =1+1'),"' =1+1")

    def test_error(self):
        with self.assertRaises(ValueError):
            read_page({'code':'error','data':{'items':[]}})

    def test_empty(self):
        self.assertEqual(read_page({'data':{'items':[]}}),[])
