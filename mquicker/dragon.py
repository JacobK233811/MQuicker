"""Animated dragon mascot for the interactive menu.

A compact take on the MQuicker v2.0 terminal mascot
(``MQuicker_Mascot.txt``): the horned head, the big wing with ``///``
feathers and the ``~`` tail. It is redrawn small enough for an 80-column
terminal, and it idles while the menu opens: the wing lifts and settles
(breathing), the eye blinks and the tail tip flicks.

The loop writes a fixed block above the banner, redraws it in place with
cursor movement, then holds the rest frame while a prompt waits for input.
It never reads the keyboard, so typed keys go straight to the prompt.
Set ``MQUICKER_NO_ANIMATION=1`` to show only the rest frame.
"""

import os
import re
import sys
import time

from colorama import Fore

from . import ui

FRAME_DELAY = 0.22
CYCLES = 2
REST_INDEX = 0
WIDTH = 32
NO_ANIMATION_ENV = "MQUICKER_NO_ANIMATION"

FRAMES = tuple(
    tuple(frame.split("\n")[1:])
    for frame in (
        r"""

                   /\
                  /  \
                 /    \
      ,-.       /      \
     ( o )     /  ///   \
      `#:     /  /////   \
       `-'   /  /////  \  \
             \ ////    \  \
              \___/  /\ \__\
      ~~~~~~~~~~    /  \/   ~~""",
        r"""
                   /\
                  /  \
                 /    \
                /      \
      ,-.      /  ///   \
     ( o )    /  /////   \
      `#:    /  /////  \  \
       `-'   \ ////    \  \
              \___/  /\ \__\

      ~~~~~~~~~~    /  \/    ~~""",
        r"""
                   /\
                  /  \
                 /    \
                /      \
      ,-.      /  ///   \
     ( o )    /  /////   \
      `#:    /  /////  \  \
       `-'   \ ////    \  \
              \___/  /\ \__\

      ~~~~~~~~~~    /  \/     ~~""",
        r"""
                   /\
                  /  \
                 /    \
                /      \
      ,-.      /  ///   \
     ( - )    /  /////   \
      `#:    /  /////  \  \
       `-'   \ ////    \  \
              \___/  /\ \__\

      ~~~~~~~~~~    /  \/     ~~""",
        r"""

                   /\
                  /  \
                 /    \
      ,-.       /      \
     ( - )     /  ///   \
      `#:     /  /////   \
       `-'   /  /////  \  \
             \ ////    \  \
              \___/  /\ \__\
      ~~~~~~~~~~    /  \/     ~~""",
        r"""

                   /\
                  /  \
                 /    \
      ,-.       /      \
     ( o )     /  ///   \
      `#:     /  /////   \
       `-'   /  /////  \  \
             \ ////    \  \
              \___/  /\ \__\
      ~~~~~~~~~~    /  \/    ~~""",
    )
)

_ACCENT_RUN = re.compile(r"(/{2,}|(?<=\() [o-] (?=\)))")
_HIDE_CURSOR = "\x1b[?25l"
_SHOW_CURSOR = "\x1b[?25h"
_CLEAR_LINE = "\x1b[2K"


def frame(index):
    """Return one frame as a tuple of lines."""
    return FRAMES[index % len(FRAMES)]


def frame_text(index):
    """Return one frame as plain text."""
    return "\n".join(frame(index))


def _paint_line(line):
    parts = []
    for part in _ACCENT_RUN.split(line):
        if not part:
            continue
        if part.startswith("/"):
            parts.append(ui.paint(part, Fore.LIGHTBLUE_EX))
        elif part.strip() in ("o", "-"):
            parts.append(ui.paint(part, Fore.LIGHTYELLOW_EX))
        else:
            parts.append(ui.paint(part, Fore.GREEN))
    return "".join(parts)


def render_frame(index):
    """Return one frame as text with the app colours (when colour is on)."""
    return "\n".join(_paint_line(line) for line in frame(index))


def enabled(stream):
    """True when the stream is an interactive terminal and motion is allowed."""
    if os.environ.get(NO_ANIMATION_ENV):
        return False
    isatty = getattr(stream, "isatty", None)
    try:
        return bool(isatty and isatty())
    except (OSError, ValueError):
        return False


def _redraw(stream, index, height):
    stream.write(f"\x1b[{height}A")
    for line in render_frame(index).split("\n"):
        stream.write(_CLEAR_LINE + line + "\n")
    stream.flush()


def animate(stream=None, cycles=CYCLES, delay=FRAME_DELAY, sleep=time.sleep):
    """Print the dragon and play the idle loop above the banner.

    On a terminal the wing breathes, the eye blinks and the tail flicks for
    ``cycles`` loops, then the dragon holds the rest frame. On a plain
    stream (pipes, tests, log files) only the rest frame is printed.
    """
    stream = sys.stdout if stream is None else stream
    stream.write(render_frame(REST_INDEX) + "\n")
    stream.flush()
    if cycles <= 0 or not enabled(stream):
        return
    height = len(FRAMES[0])
    stream.write(_HIDE_CURSOR)
    try:
        for _ in range(cycles):
            for index in range(1, len(FRAMES)):
                sleep(delay)
                _redraw(stream, index, height)
        sleep(delay)
        _redraw(stream, REST_INDEX, height)
    finally:
        stream.write(_SHOW_CURSOR)
        stream.flush()
