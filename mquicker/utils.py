"""Small stateless helper functions."""

from .config import UTD, WIP, YTS


def num_puller(body):
    """Find numbers in a text. Returns [-1] when there are none."""
    numbers = []
    for word in str(body).split():
        word = word.replace(":", "").strip()
        try:
            numbers.append(int(word))
        except ValueError:
            try:
                numbers.append(float(word))
            except ValueError:
                pass
    return numbers or [-1]


def parse_chapter(value):
    """Turn '150', '305.1' or '150 wip' into a number. Bad input becomes 0."""
    if isinstance(value, (int, float)):
        return value
    numbers = num_puller(value)
    if not numbers or numbers[0] < 0:
        return 0
    return numbers[0]


def format_chapter(number):
    """Show 150.0 as '150' and 305.5 as '305.5'."""
    number = float(number)
    if number == int(number):
        return str(int(number))
    return str(number)


def infer_status(chapter, latest=None):
    """Return yts on chapter 0, utd on the latest chapter, wip otherwise."""
    chapter = parse_chapter(chapter)
    if chapter <= 0:
        return YTS
    if latest is not None and chapter >= parse_chapter(latest):
        return UTD
    return WIP
