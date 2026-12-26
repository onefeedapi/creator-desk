import json, unittest
from pathlib import Path
from research import report

class Reports(unittest.TestCase):
    def test_five_reports(self):
        data=json.loads(Path('samples.json').read_text(encoding='utf-8'))
        results={k:report(k,v) for k,v in data.items()}
        self.assertEqual([r['saves_per_100_likes'] for r in results['rednote']],[40,None])
        self.assertEqual([r['id'] for r in results['douyin']],['12'])
        self.assertEqual(len(results['wechat']),1)
        self.assertEqual(results['listening']['rednote']['价格'],1)
        self.assertIn('00:00:01,900 --> 00:00:03,100',results['transcript'])
        with self.assertRaises(ValueError):
            report('transcript',{'data':{'item':{'status':'processing'}}})
