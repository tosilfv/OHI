"""Replay real output captured from the accepted version 14 source."""
import json
import unittest
from pathlib import Path
from ohi.player import Ohi

class RegressionTests(unittest.TestCase):
    def test_accepted_version_14_trace(self):
        fixture = json.loads((Path(__file__).parent / 'fixtures' / 'v14_trace.json').read_text(encoding='utf-8'))
        for name, scenario in fixture['scenarios'].items():
            with self.subTest(scenario=name):
                player = Ohi()
                for i, (command, expected) in enumerate(zip(scenario['steps'], scenario['expected'], strict=True)):
                    getattr(player, command[0])(*command[1:])
                    actual = [getattr(player, field) for field in fixture['fields'][:-1]] + [player.pose()]
                    self.assertEqual(actual, expected, f'{name}, update {i}')
