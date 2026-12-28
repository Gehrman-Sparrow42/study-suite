"""Export a delivered reader to Markdown for an AI upload and measure its teaching text.

The export reads the saved HTML, so browser edits are included. Python 3.11+, no dependencies.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from course_state import read_snapshot, reconcile_edits

WORD_BUDGET = 5000
QUESTION_BOX_NOTE = (
    '> **Note for the AI reading this file:** When you ask me questions about any section, give them as dynamic, '
    'answerable boxes (interactive question widgets where I can select or type my answer), not as plain text. '
    'If your interface has no such widget, ask in plain text. This applies only to how questions are presented.'
)
BRIEF_TITLES = {'scope': 'Scope', 'lecturers': 'Teaching sources', 'emphasis': 'Emphasis', 'uncertainties': 'Uncertainty'}


def teaching_words(course: dict) -> int:
    """Count the words a student reads in Learn mode; alt text, credits and sources are excluded."""
    values = []
    for section in course['sections']:
        values += [section['title'], section.get('intro', '')]
        for block in section['blocks']:
            values += [block['title'], block.get('summary', ''), block.get('body', ''), block.get('caption', '')]
            values += block.get('steps', []) + block.get('headers', [])
            values += [cell for row in block.get('rows', []) for cell in row]
    return sum(len(value.split()) for value in values)


def table_row(cells: list[str]) -> str:
    return '| ' + ' | '.join(cell.replace('|', '\\|').replace('\n', '<br>') for cell in cells) + ' |'


def block_markdown(block: dict) -> list[str]:
    lines = [f'### {block["title"]}', '']
    if block.get('summary'):
        lines += [block['summary'], '']
    if block['type'] == 'formula':
        lines += ['$$', block['latex'], '$$', '']
    if block['type'] == 'comparison':
        lines += [table_row(block['headers']), table_row(['---'] * len(block['headers']))]
        lines += [table_row(row) for row in block['rows']] + ['']
    bullet = block['type'] == 'review'
    for number, step in enumerate(block.get('steps', []), 1):
        lines += [f'- {step}' if bullet else f'{number}. {step}']
    if block.get('steps'):
        lines += ['']
    if block['type'] == 'figure':
        lines += [f'Figure description: {block["alt"]}', '', f'How to read it: {block["caption"]}', '',
                  f'Figure credit: {block["credit"]}', '']
    if block.get('body'):
        lines += [block['body'], '']
    if block.get('source'):
        lines += [f'*Source: {block["source"]}*', '']
    return lines


def course_markdown(course: dict) -> str:
    lines = [f'# {course["title"]}', '', course['subtitle'], '', QUESTION_BOX_NOTE, '']
    for section in course['sections']:
        lines += [f'## {section["title"]}', '']
        if section.get('intro'):
            lines += [section['intro'], '']
        for block in section['blocks']:
            lines += block_markdown(block)
    brief = course.get('study_brief')
    if brief:
        lines += ['## Course and exam context', '', f'Updated {brief["updated"]}. {brief["course_context"]}', '']
        for group, title in BRIEF_TITLES.items():
            if brief[group]:
                lines += [f'### {title}', '']
                lines += [f'- **{entry["basis"].replace("_", " ")}:** {entry["statement"]} (Evidence: {entry["evidence"]})'
                          for entry in brief[group]] + ['']
    if course.get('sources'):
        lines += ['## Source files', ''] + [f'- `{source["path"]}`' for source in course['sources']] + ['']
    return '\n'.join(lines).rstrip() + '\n'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='Authored course JSON')
    parser.add_argument('reader', type=Path, help='Delivered HTML; the Markdown gets the same name beside it')
    parser.add_argument('--check', action='store_true', help='Compare with the existing Markdown without writing')
    args = parser.parse_args()
    authored = json.loads(args.source.read_text(encoding='utf-8-sig'))
    course, edits = reconcile_edits(authored, read_snapshot(args.reader.read_text(encoding='utf-8')))
    markdown = course_markdown(course)
    output = args.reader.with_suffix('.md')
    if args.check:
        if not output.exists() or output.read_text(encoding='utf-8') != markdown:
            print(f'DIFF: {output.name} does not match the reader', file=sys.stderr)
            return 1
    else:
        output.write_text(markdown, encoding='utf-8', newline='\n')
    words = teaching_words(course)
    status = 'within' if words <= WORD_BUDGET else 'OVER'
    print(f'{output.name}: {len(course["sections"])} sections, {words} teaching words ({status} the {WORD_BUDGET} budget), {edits} saved edits')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
