"""Shared browser expectations from the validated canonical course inventory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def course_groups():
    groups = {}
    for course in json.loads((ROOT / 'data/courses.json').read_text()):
        groups.setdefault(course['institution'], []).append(course['id'])
    return groups


def course_columns(institution, width):
    return 1 if institution == 'University of Nebraska at Kearney' or width <= 600 else 2
