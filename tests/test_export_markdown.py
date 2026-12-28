"""Markdown export and word-budget checks; run with unittest discovery."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from build import load_config, render_course  # noqa: E402 -- local scripts after path bootstrap
from course_state import read_snapshot, reconcile_edits  # noqa: E402 -- local scripts after path bootstrap
from export_markdown import (  # noqa: E402 -- local scripts after path bootstrap
    QUESTION_BOX_NOTE,
    course_markdown,
    teaching_words,
)


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.course = json.loads((ROOT / 'demo/sample_course.json').read_text(encoding='utf-8-sig'))

    def test_every_teaching_field_and_one_note_are_exported(self):
        value = course_markdown(self.course)
        restored = value.replace('\\|', '|').replace('<br>', '\n')
        self.assertEqual(value.count(QUESTION_BOX_NOTE), 1)
        for section in self.course['sections']:
            for block in section['blocks']:
                fields = [block.get(name) for name in ('title', 'summary', 'body', 'latex', 'alt', 'caption', 'source')]
                fields += block.get('steps', []) + block.get('headers', [])
                fields += [cell for row in block.get('rows', []) for cell in row]
                for field in filter(None, fields):
                    self.assertIn(field, restored)

    def test_note_stays_out_of_the_reader(self):
        value = render_course(self.course, ROOT / 'demo', load_config())
        self.assertNotIn('Note for the AI reading this file', value)
        course, edits = reconcile_edits(self.course, read_snapshot(value))
        self.assertEqual(edits, 0)
        self.assertEqual(teaching_words(course), teaching_words(self.course))

    def test_word_count_ignores_alt_text_and_sources(self):
        before = teaching_words(self.course)
        block = self.course['sections'][0]['blocks'][0]
        block['source'] = 'many extra source words'
        self.assertEqual(teaching_words(self.course), before)
        block['summary'] += ' two words'
        self.assertEqual(teaching_words(self.course), before + 2)


if __name__ == '__main__':
    unittest.main()
