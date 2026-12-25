"""The Manga data model."""

from dataclasses import dataclass

from .config import DYNAMIC_SOURCES, STATUSES, YTS
from .utils import format_chapter, infer_status, parse_chapter


def parse_latest_line(line):
    """Read '150 wip' into (150, 'wip')."""
    parts = line.strip().split()
    if not parts:
        return 0, YTS
    chapter = parse_chapter(parts[0])
    status = parts[1] if len(parts) > 1 and parts[1] in STATUSES else infer_status(chapter)
    return chapter, status


@dataclass
class Manga:
    """One manga on the user's list."""

    name: str
    link: str
    source: str
    chapter: float = 0
    status: str = YTS

    @property
    def uses_dynamic_source(self):
        return self.source in DYNAMIC_SOURCES

    @classmethod
    def from_list_line(cls, line, latest_line=None):
        parts = [part.strip() for part in line.rstrip("\n").split("|")]
        name = parts[0] if parts else ""
        link = parts[1] if len(parts) > 1 else ""
        source = parts[2] if len(parts) > 2 else ""
        chapter, status = parse_latest_line(latest_line) if latest_line else (0, YTS)
        return cls(name=name, link=link, source=source, chapter=chapter, status=status)

    def to_list_line(self):
        return f"{self.name}|{self.link}|{self.source}|\n"

    def to_latest_line(self):
        return f"{format_chapter(self.chapter)} {self.status}\n"
