#!/usr/bin/env python3

import sys
import svg


def get_svg() -> svg.SVG:
    w: int = 150
    h: int = 100

    canvas = svg.SVG(
        width=w,
        height=h,
        elements=[
            svg.Rect(x=0, y=0, width=w, height=h, fill="#363636"),
            svg.Line(x1=w/2, y1=h/2 - 10, x2=w/2, y2=h/2 + 10, stroke="black"),
            svg.Line(x1=w/2 - 10, y1=h/2, x2=w/2 + 10, y2=h/2, stroke="black"),
        ],
    )

    return canvas


def __main__():
    with open(sys.argv[1], "w") as file:
        file.write(str(get_svg()))


if __name__ == "__main__":
    __main__()
