import unittest
from beta_feedback import make_feedback, RATINGS

class BetaFeedbackTests(unittest.TestCase):
    def test_valid_feedback_excludes_personal_identifiers(self):
        data = make_feedback("Student", ["Company search"], ["Slow loading"], dict.fromkeys(RATINGS, 4))
        self.assertEqual(set(data), {"schema_version","date_utc","profile","tasks","issues","ratings"})
        self.assertEqual(data["ratings"]["Clarity"], 4)

    def test_invalid_ratings_are_rejected(self):
        for value in (0,6,True,"4"):
            with self.assertRaises(ValueError):
                make_feedback("Student", [], [], dict.fromkeys(RATINGS,value))

    def test_unrecognized_categories_rejected(self):
        with self.assertRaises(ValueError):
            make_feedback("Student", ["unrecognized"], [], dict.fromkeys(RATINGS,3))
