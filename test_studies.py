import unittest
from studies import experiment,forecast,monitor

class Studies(unittest.TestCase):
    def test_experiment(self):
        a=experiment()
        self.assertEqual(sum(a['users']),40000)
        self.assertLess(a['interval'][0],a['lift'])
        self.assertGreater(a['interval'][1],a['lift'])
        self.assertEqual(a['decision']=='Roll out',a['interval'][0]>.006 and a['split_p']>=.01)
    def test_forecast(self):
        a=forecast()
        self.assertEqual(len(a['folds']),5)
        self.assertLess(a['model_mae'],a['baseline_mae'])
    def test_monitor(self):
        a=monitor()
        self.assertTrue(a['drift_alert'])
        self.assertEqual(a['decision'],'Pause and investigate')
        self.assertGreater(a['current']['brier'],a['reference']['brier'])
