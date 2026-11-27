"""16x16 pixel-art panda for a small LED matrix (e.g. WS2812 / HUB75 16x16).

Legend: . off, W white, K dim grey (eye patches and ears), P pink cheeks,
R red hat, Y hat band, B pink bow tie. Black cannot be shown on an LED, so
K is a dim grey that reads as "dark" next to the bright white face.
"""

PANDA = [
    "......RRRR......",
    "..KK..RYYR..KK..",
    ".KKKKRRRRRRKKKK.",
    ".KKKWWWWWWWWKKK.",
    ".WWWWWWWWWWWWWW.",
    ".WKKKWWWWWWKKKW.",
    ".WKKWKWWWWKWKKW.",
    ".WKKKKWWWWKKKKW.",
    ".WWPPWWKKWWPPWW.",
    ".WWWWWKWWKWWWWW.",
    ".WWWWWWKKWWWWWW.",
    "..WWWWWWWWWWWW..",
    ".....BB..BB.....",
    ".....BBBBBB.....",
    ".....BB..BB.....",
    "................",
]

COLORS = {
    ".": (0, 0, 0),
    "W": (235, 235, 235),
    "K": (45, 45, 60),
    "P": (255, 110, 150),
    "R": (230, 40, 50),
    "Y": (255, 200, 60),
    "B": (255, 90, 150),
}


def frame(hat: bool = True, bow: bool = True) -> list[str]:
    """Return the 16 rows with the hat and bow tie switched on or off."""
    rows = []
    for i, row in enumerate(PANDA):
        if not hat:
            row = row.replace("R", "W" if i == 2 else ".").replace("Y", ".")
        if not bow:
            row = row.replace("B", ".")
        rows.append(row)
    return rows


def rgb_pixels(hat: bool = True, bow: bool = True) -> list[tuple[int, int, int]]:
    """256 (r, g, b) tuples, row by row, left to right, top to bottom."""
    return [COLORS[c] for row in frame(hat, bow) for c in row]


def c_array(hat: bool = True, bow: bool = True) -> str:
    """Paste-ready C array of 0xRRGGBB values for Arduino / FastLED / Adafruit."""
    px = [f"0x{r:02X}{g:02X}{b:02X}" for r, g, b in rgb_pixels(hat, bow)]
    lines = ["  " + ", ".join(px[i : i + 16]) + "," for i in range(0, 256, 16)]
    return "const uint32_t panda[256] = {\n" + "\n".join(lines) + "\n};"


def led_svg(hat: bool = True, bow: bool = True, cell: int = 16) -> str:
    """Simulated LED matrix as an SVG, for previewing on screen."""
    n = 16 * cell
    dots = []
    for i, (r, g, b) in enumerate(rgb_pixels(hat, bow)):
        x, y = (i % 16) * cell + cell / 2, (i // 16) * cell + cell / 2
        fill = f"rgb({r},{g},{b})" if (r, g, b) != (0, 0, 0) else "#1a1d22"
        dots.append(f'<circle cx="{x}" cy="{y}" r="{cell * 0.4}" fill="{fill}"/>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n}" height="{n}">'
        f'<rect width="{n}" height="{n}" rx="10" fill="#0b0d10"/>' + "".join(dots) + "</svg>"
    )
