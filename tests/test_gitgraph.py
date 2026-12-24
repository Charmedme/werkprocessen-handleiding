"""Tests of the gitgraph diagram type. Run: python3 -m unittest discover -s tests (from the repository root)."""
import copy
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from diagrams import build, check, gitgraph  # noqa: E402

CLEAN = {
    "type": "gitgraph",
    "title": "Squash merge en hotfix",
    "heading": "Squash merge",
    "branches": ["main", "feat-K12", "release"],
    "commits": [
        {"id": "a", "branch": "main", "label": "start", "tag": "v1.4"},
        {"id": "r", "branch": "release", "label": "van tag v1.4", "parent": "a"},
        {"id": "b", "branch": "feat-K12", "label": "stap 1"},
        {"id": "c", "branch": "feat-K12", "label": "stap 2"},
        {"id": "m", "branch": "main", "label": "K12",
         "merge": {"from": "feat-K12", "method": "squash", "label": "pull request"}},
        {"id": "p", "branch": "release", "label": "fix (kopie)",
         "pick": {"from": "m", "label": "cherry-pick -x"}, "tag": "v1.4.1"},
        {"id": "v", "branch": "main", "label": "K12 teruggedraaid", "revert": {"of": "m", "label": "revert"}},
    ],
    "note": "Een regel onder de graaf.",
}


def problems(spec):
    return build.render(spec)[1]


class GitgraphTests(unittest.TestCase):
    def test_clean_spec_renders_without_problems(self):
        svg, probs, _ = build.render(copy.deepcopy(CLEAN))
        self.assertEqual(probs, [])
        self.assertIn("<title", svg)
        self.assertIn("<desc", svg)
        self.assertIn("squash: pull request", svg)
        self.assertIn("cherry-pick -x", svg)

    def test_top_level_lists_give_the_same_drawing(self):
        spec = copy.deepcopy(CLEAN)
        for c in spec["commits"]:
            c.pop("merge", None)
            c.pop("pick", None)
        spec["merges"] = [{"commit": "m", "from": "feat-K12", "method": "squash", "label": "pull request"}]
        spec["picks"] = [{"commit": "p", "from_commit": "m", "label": "cherry-pick -x"}]
        self.assertEqual(build.render(spec)[0], build.render(copy.deepcopy(CLEAN))[0])

    def test_five_branches_is_a_problem(self):
        spec = copy.deepcopy(CLEAN)
        spec["branches"] += ["b4", "b5"]
        self.assertTrue(any("more than 4 branches" in p for p in problems(spec)))

    def test_thirteen_commits_is_a_problem(self):
        spec = copy.deepcopy(CLEAN)
        spec["commits"] += [{"id": f"x{i}", "branch": "main", "label": f"c{i}"} for i in range(6)]
        self.assertEqual(len(spec["commits"]), 13)
        self.assertTrue(any("more than 12 commits" in p for p in problems(spec)))

    def test_label_of_five_words_is_a_problem(self):
        for where in ("label", "merge", "tag"):
            spec = copy.deepcopy(CLEAN)
            long = "een twee drie vier vijf"
            if where == "label":
                spec["commits"][2]["label"] = long
            elif where == "merge":
                spec["commits"][4]["merge"]["label"] = long
            else:
                spec["commits"][0]["tag"] = long
            self.assertTrue(any("longer than 4 words" in p for p in problems(spec)), where)

    def test_overlapping_labels_are_found(self):
        spec = copy.deepcopy(CLEAN)
        spec["col_w"] = 40  # too narrow for the labels
        self.assertTrue(any(p.startswith("overlap") for p in problems(spec)))

    def test_merge_from_a_branch_without_commits_is_a_problem(self):
        spec = copy.deepcopy(CLEAN)
        spec["commits"][4]["merge"]["from"] = "release-2"
        self.assertTrue(any("no earlier commit" in p for p in problems(spec)))

    def test_slash_in_a_branch_name_is_allowed(self):
        spec = copy.deepcopy(CLEAN)
        spec["branches"][1] = "feat/K12"
        for c in spec["commits"]:
            if c["branch"] == "feat-K12":
                c["branch"] = "feat/K12"
        spec["commits"][4]["merge"]["from"] = "feat/K12"
        self.assertEqual(problems(spec), [])

    def test_lines_never_cross_text(self):
        cv, w, h = gitgraph.render(copy.deepcopy(CLEAN))
        self.assertFalse([p for p in check.run(cv, w, h) if "crosses" in p])
        self.assertTrue(cv.segs)


if __name__ == "__main__":
    unittest.main()
