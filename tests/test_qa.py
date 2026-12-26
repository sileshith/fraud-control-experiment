import sys
import unittest
import numpy as np
sys.path.insert(0, 'scripts')
from simulate import generate, load_config
from qa import check

class QATest(unittest.TestCase):
    def setUp(self):
        self.c, _ = load_config('config/simulation.json')
        self.df, _ = generate(self.c, 2000, rep=3)

    def test_clean(self):
        self.assertNotEqual(check(self.df, self.c, 2000)['status'], 'FAIL')

    def test_failure_injections(self):
        cases = {}
        cases['missing treatment row'] = self.df.drop(self.df[self.df.assignment == 1].index[0])
        cases['duplicate'] = self.df.copy()
        cases['duplicate'].loc[1, 'customer_id'] = cases['duplicate'].loc[0, 'customer_id']
        cases['differential missing outcome'] = self.df.copy()
        cases['differential missing outcome'].loc[cases['differential missing outcome'].assignment == 1, 'loss'] = np.nan
        cases['wrong assignment'] = self.df.copy()
        cases['wrong assignment'].loc[0, 'assignment'] = 1 - cases['wrong assignment'].loc[0, 'assignment']
        cases['srm'] = self.df.copy()
        cases['srm']['assignment'] = 1
        cases['contaminated covariate'] = self.df.assign(post_treatment=1)
        cases['latent truth'] = self.df.assign(loss0=0)
        cases['negative loss'] = self.df.copy()
        cases['negative loss'].loc[0, 'loss'] = -1
        cases['invalid type'] = self.df.copy()
        cases['invalid type'].loc[0, 'loss'] = 'bad'
        cases['invalid counts'] = self.df.copy()
        cases['invalid counts'].loc[0, 'completed'] = cases['invalid counts'].loc[0, 'attempts'] + 1
        cases['schema drift'] = self.df.drop(columns=['revenue'])
        for name, df in cases.items():
            with self.subTest(name=name):
                self.assertEqual(check(df, self.c, 2000)['status'], 'FAIL')
        self.assertEqual(check(self.df, self.c, 2001)['status'], 'FAIL')

if __name__ == '__main__':
    unittest.main()
