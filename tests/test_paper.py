import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import paper


class PaperTests(unittest.TestCase):
    def leg(self, status, odds=-110):
        return dict(status=status, odds=odds)

    def test_decimal_odds(self):
        self.assertAlmostEqual(paper.dec(-110), 1.9091, places=3)
        self.assertAlmostEqual(paper.dec(150), 2.5)

    def test_ticket_all_win(self):
        r = paper.ticket_result([self.leg("win"), self.leg("win")])
        self.assertAlmostEqual(r, 1.9091 ** 2 - 1, places=3)

    def test_ticket_one_loss_loses(self):
        self.assertEqual(paper.ticket_result([self.leg("win"), self.leg("lose")]), -1.0)

    def test_ticket_void_leg_dropped(self):
        r = paper.ticket_result([self.leg("win"), self.leg("void")])
        self.assertAlmostEqual(r, 0.9091, places=3)

    def test_ticket_pending(self):
        self.assertIsNone(paper.ticket_result([self.leg("win"), self.leg("pending")]))

    def prop(self, line, odds, kind="Total Points", pid=7):
        return {"type": {"name": kind}, "athlete": {"$ref": "http://x/seasons/2027/athletes/%d?lang=en" % pid},
                "odds": {"american": {"value": odds}, "total": {"value": line}}}

    def test_props_over_then_under(self):
        r = paper.parse_props([self.prop("12.5", "-105"), self.prop("12.5", "EVEN")])
        self.assertEqual(r, {(7, "pts"): (12.5, -105, 100)})

    def test_props_unclean_pairs_dropped(self):
        for items in ([self.prop("12.5", "-105")], [self.prop("12.5", "-105"), self.prop("13.5", "-115")],
                      [self.prop("12", "-105"), self.prop("12", "-115")],
                      [self.prop("12.5", "-105", "Points Milestones"), self.prop("12.5", "-115", "Points Milestones")]):
            self.assertEqual(paper.parse_props(items), {})

    def test_book_margin_removed(self):
        self.assertAlmostEqual(paper.fair(-110, -110), 0.5)
        self.assertAlmostEqual(paper.fair(-300, 220) + paper.fair(220, -300), 1.0)

    def test_shadow_reviewers(self):
        a = dict(player_id=1, rest=4, min_sd=5.0)
        b = dict(player_id=2, rest=1, min_sd=2.0)
        c = dict(player_id=3, rest=1, min_sd=0.5)
        self.assertEqual(paper.reviewers([a, a, b, c]), (b, b))
        self.assertEqual(paper.reviewers([]), (None, None))


if __name__ == "__main__":
    unittest.main()
