"""Tests of src/generators/eeg_many_labs_page.py and of data/eeg_many_labs.json."""

import copy
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from generators import eeg_many_labs_page, paper_pages  # noqa: E402

DATA_DIR = ROOT / "data"


class EegManyLabsPageTestCase(unittest.TestCase):
    """The data file is consistent with the paper models, and the page shows every paper."""

    @classmethod
    def setUpClass(cls):
        cls.data = eeg_many_labs_page.load_data(DATA_DIR)
        cls.models = paper_pages.load_models(DATA_DIR)
        cls.stems = {m["stem"] for m in cls.models}
        with tempfile.TemporaryDirectory() as tmp:
            cls.written = eeg_many_labs_page.generate(Path(tmp), DATA_DIR, cls.models)
            cls.page = (Path(tmp) / "papers" / eeg_many_labs_page.PAGE).read_text(encoding="utf-8")

    def test_data_file_is_consistent(self):
        self.assertEqual(eeg_many_labs_page.check_data(self.data, self.stems), [])

    def test_every_paper_is_in_one_group(self):
        listed = [stem for group in self.data["groups"] for stem in group["papers"]]
        self.assertEqual(len(listed), len(set(listed)))
        self.assertEqual(set(listed), set(self.data["papers"]))

    def test_hand_written_text_is_ascii(self):
        texts = [self.data["title"], *self.data["intro"]]
        for group in self.data["groups"]:
            texts += [group["title"], group["lead"]]
        for paper in self.data["papers"].values():
            texts += [paper["description"], paper["replication"].get("outcome", "")]
        for text in texts:
            self.assertTrue(text.isascii(), text[:60])

    def test_check_reports_a_paper_without_a_model(self):
        problems = eeg_many_labs_page.check_data(self.data, self.stems - {"eimer_1993_effects_attention_stimulus"})
        self.assertEqual(len(problems), 1)
        self.assertIn("eimer_1993_effects_attention_stimulus", problems[0])

    def test_check_reports_a_paper_in_no_group(self):
        data = copy.deepcopy(self.data)
        data["groups"][0]["papers"].remove("donkers_2004_n2_go_nogo")
        problems = eeg_many_labs_page.check_data(data, self.stems)
        self.assertEqual(problems, ["eeg_many_labs.json: donkers_2004_n2_go_nogo is in no group"])

    def test_page_has_a_section_for_every_paper_and_group(self):
        self.assertEqual(self.written, 1)
        sections = re.findall(r"^### (.+)$", self.page, flags=re.MULTILINE)
        self.assertEqual(sections, [self.data["papers"][s]["heading"] for g in self.data["groups"] for s in g["papers"]])
        groups = re.findall(r"^## (.+)$", self.page, flags=re.MULTILINE)
        self.assertEqual(groups, ["Overview", *[g["title"] for g in self.data["groups"]], "Source"])

    def test_every_modeled_task_is_shown(self):
        for stem in self.data["papers"]:
            model = next(m["model"] for m in self.models if m["stem"] == stem)
            for entry in model["tasks"]:
                self.assertIn(f"**{entry['task_label']}**", self.page)

    def test_a_later_task_of_the_same_game_type_is_shown_as_differences(self):
        self.assertIn("- Differs from *Cued Go/Nogo letter task, experiment I* in:", self.page)

    def test_game_model_limits_are_shown_under_the_task(self):
        stem = next(iter(self.data["papers"]))
        model = next(m for m in self.models if m["stem"] == stem)
        entry = model["model"]["tasks"][0]
        before = entry.get("game_model_limits", "")
        entry["game_model_limits"] = "A limit written by this test."
        try:
            with tempfile.TemporaryDirectory() as tmp:
                eeg_many_labs_page.generate(Path(tmp), DATA_DIR, self.models)
                page = (Path(tmp) / "papers" / eeg_many_labs_page.PAGE).read_text(encoding="utf-8")
        finally:
            entry["game_model_limits"] = before
        self.assertIn("- Game model limits: A limit written by this test.", page)

    def test_a_paper_not_on_the_project_list_says_so(self):
        section = self.page.split("### Donkers and van Boxtel (2004)")[1].split("### ")[0]
        self.assertIn("not on the project's list of replications", section)
        self.assertNotIn("- Lead:", section)


if __name__ == "__main__":
    unittest.main()
