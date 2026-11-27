"""A cute kawaii panda, drawn as an SVG string."""

MOODS = ("happy", "sleepy", "surprised")


def _eyes(mood: str) -> str:
    if mood == "sleepy":
        # Closed, curved eyes
        return """
        <path d="M 78 112 q 10 9 20 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>
        <path d="M 142 112 q 10 9 20 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>
        """
    r = 9 if mood == "surprised" else 7
    return f"""
    <circle cx="88" cy="112" r="{r}" fill="#fff"/>
    <circle cx="152" cy="112" r="{r}" fill="#fff"/>
    <circle cx="88" cy="113" r="{r - 3}" fill="#222"/>
    <circle cx="152" cy="113" r="{r - 3}" fill="#222"/>
    <circle cx="90" cy="110" r="2.2" fill="#fff"/>
    <circle cx="154" cy="110" r="2.2" fill="#fff"/>
    """


def _mouth(mood: str) -> str:
    if mood == "surprised":
        return '<ellipse cx="120" cy="148" rx="6" ry="8" fill="#e0707f"/>'
    if mood == "sleepy":
        return '<path d="M 112 144 q 8 6 16 0" stroke="#222" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return '<path d="M 108 142 q 6 9 12 0 q 6 9 12 0" stroke="#222" stroke-width="3" fill="none" stroke-linecap="round"/>'


def panda_svg(
    mood: str = "happy",
    blush: bool = True,
    bamboo: bool = True,
    hat: bool = False,
    bow: bool = False,
    bg: str = "#e8f5e9",
    size: int = 320,
) -> str:
    """Return the panda as an SVG string."""
    if mood not in MOODS:
        raise ValueError(f"mood must be one of {MOODS}")

    blush_svg = (
        '<ellipse cx="68" cy="136" rx="11" ry="7" fill="#ffb3c1" opacity="0.8"/>'
        '<ellipse cx="172" cy="136" rx="11" ry="7" fill="#ffb3c1" opacity="0.8"/>'
        if blush
        else ""
    )
    bamboo_svg = (
        """
        <g>
          <rect x="196" y="176" width="12" height="58" rx="5" fill="#7cb342"/>
          <rect x="196" y="192" width="12" height="3" fill="#558b2f"/>
          <rect x="196" y="212" width="12" height="3" fill="#558b2f"/>
          <path d="M 208 184 q 22 -6 26 -24 q -22 2 -26 24 z" fill="#9ccc65"/>
        </g>
        """
        if bamboo
        else ""
    )

    hat_svg = (
        """
        <g>
          <ellipse cx="120" cy="46" rx="40" ry="9" fill="#c62f3f"/>
          <rect x="94" y="8" width="52" height="38" rx="6" fill="#e5484d"/>
          <rect x="94" y="30" width="52" height="9" fill="#ffd166"/>
          <ellipse cx="120" cy="8" rx="26" ry="5" fill="#c62f3f"/>
        </g>
        """
        if hat
        else ""
    )
    bow_svg = (
        """
        <g transform="translate(120 172)">
          <path d="M 0 0 L -30 -16 L -30 16 Z" fill="#ff7aa2" stroke="#d6457a" stroke-width="2.5" stroke-linejoin="round"/>
          <path d="M 0 0 L 30 -16 L 30 16 Z" fill="#ff7aa2" stroke="#d6457a" stroke-width="2.5" stroke-linejoin="round"/>
          <rect x="-8" y="-9" width="16" height="18" rx="5" fill="#ff5c8f" stroke="#d6457a" stroke-width="2.5"/>
        </g>
        """
        if bow
        else ""
    )

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 260" width="{size}" height="{size * 260 // 240}">
  <rect width="240" height="260" rx="28" fill="{bg}"/>
  <!-- ears -->
  <circle cx="58" cy="62" r="24" fill="#222"/>
  <circle cx="182" cy="62" r="24" fill="#222"/>
  <circle cx="58" cy="62" r="11" fill="#ff9aa9" opacity="0.55"/>
  <circle cx="182" cy="62" r="11" fill="#ff9aa9" opacity="0.55"/>
  <!-- body -->
  <ellipse cx="120" cy="200" rx="58" ry="46" fill="#fff" stroke="#222" stroke-width="3"/>
  <ellipse cx="72" cy="196" rx="16" ry="26" fill="#222" transform="rotate(18 72 196)"/>
  <ellipse cx="168" cy="196" rx="16" ry="26" fill="#222" transform="rotate(-18 168 196)"/>
  <ellipse cx="92" cy="238" rx="18" ry="11" fill="#222"/>
  <ellipse cx="148" cy="238" rx="18" ry="11" fill="#222"/>
  <!-- head -->
  <ellipse cx="120" cy="108" rx="84" ry="68" fill="#fff" stroke="#222" stroke-width="3"/>
  <!-- eye patches -->
  <ellipse cx="88" cy="112" rx="19" ry="25" fill="#222" transform="rotate(20 88 112)"/>
  <ellipse cx="152" cy="112" rx="19" ry="25" fill="#222" transform="rotate(-20 152 112)"/>
  {_eyes(mood)}
  {blush_svg}
  <!-- nose + mouth -->
  <ellipse cx="120" cy="132" rx="9" ry="6" fill="#222"/>
  {_mouth(mood)}
  {bow_svg}
  {hat_svg}
  {bamboo_svg}
</svg>
""".strip()
