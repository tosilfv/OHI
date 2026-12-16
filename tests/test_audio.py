"""Check the approved campfire scheduler without opening an audio device."""
import random
import unittest
from types import SimpleNamespace
from ohi.audio import CampAudio


class FakeSound:
    def __init__(self, path):
        self.path = path
        self.volume = None
        self.plays = 0

    def set_volume(self, value):
        self.volume = value

    def play(self, **kwargs):
        self.plays += 1


class AudioTests(unittest.TestCase):
    def test_quiet_intermittent_crackles(self):
        mixer = SimpleNamespace(get_init=lambda: True, Sound=FakeSound)
        pg = SimpleNamespace(mixer=mixer, error=RuntimeError)
        audio = CampAudio(pg, random.Random(42))
        self.assertEqual(len(audio.sounds), 8)
        self.assertTrue(all(s.volume == .18 for s in audio.sounds))
        first = audio.next_crackle
        self.assertTrue(2 <= first <= 5)
        audio.update(first - .01)
        self.assertEqual(sum(s.plays for s in audio.sounds), 0)
        audio.update(first)
        self.assertEqual(sum(s.plays for s in audio.sounds), 1)
        self.assertTrue(4 <= audio.next_crackle - first <= 10)
        audio.update(first + 1)
        self.assertEqual(sum(s.plays for s in audio.sounds), 1)
