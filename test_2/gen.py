#!/usr/bin/env python3

import sys
from typing import Generator
import math

import svg


def get_tick(x: float, y: float) -> svg.Element:
    length = 1.2

    dir: float = \
        math.sin(x / 20 + 5) + \
        math.sin(y / 20 + 20) + \
        math.sin(x / 50 + 45) + \
        math.sin(y / 50 + 20) + \
        math.sin(x / 100 + 45) + \
        math.sin(y / 100 + 20)

    start = (x, y)
    end = (
        x + length * math.cos(dir),
        y + length * math.sin(dir),
    )

    return svg.G(
        elements=[
            svg.Line(x1=start[0], y1=start[1], x2=end[0], y2=end[1],
                     stroke="black", stroke_width=0.2),
        ]
    )


def split_range(min: float, max: float, count: int) -> Generator[float, None, None]:
    v: float = min
    offset = (max - min) / count
    while v <= max:
        yield v
        v += offset


def get_svg() -> svg.SVG:
    w: int = 100
    h: int = 100
    m: int = 5

    elements: list[svg.Element] = [
        svg.Rect(x=0, y=0, width=w, height=h, fill="#363636")]

    for x in split_range(m, w-m, 50):
        for y in split_range(m, h-m, 50):
            elements.append(get_tick(x, y))

    canvas = svg.SVG(
        width=w,
        height=h,
        elements=elements,
    )

    return canvas


def __main__():
    with open(sys.argv[1], "w") as file:
        file.write(str(get_svg()))


if __name__ == "__main__":
    __main__()
