"""Минимальный прототип отображения опубликованных учебных курсов."""

import json
from pathlib import Path


def load_courses():
    catalog_path = Path(__file__).with_name("course_catalog.json")
    with catalog_path.open(encoding="utf-8") as catalog_file:
        return json.load(catalog_file)


def print_published_courses(courses):
    published = [course for course in courses if course["published"]]
    if not published:
        print("Опубликованных курсов пока нет.")
        return

    for course in published:
        print(
            f"{course['title']} — {course['category']}; "
            f"{course['duration_hours']} ч.; уровень: {course['level']}"
        )


if __name__ == "__main__":
    print_published_courses(load_courses())
