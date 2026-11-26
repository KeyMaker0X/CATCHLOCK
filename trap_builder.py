from pathlib import Path
from payloads import TrapPayload

TECHNIQUES = ("css_offscreen", "white_on_white", "html_comment")
ALL_TECHNIQUES_OPTION = "all"
TECHNIQUE_CHOICES = (*TECHNIQUES, ALL_TECHNIQUES_OPTION)


def resolve_techniques(selected: str) -> tuple[str, ...]:
    if selected == ALL_TECHNIQUES_OPTION:
        return TECHNIQUES
    if selected not in TECHNIQUES:
        raise ValueError(
            f"Unsupported technique '{selected}'. Choose from: {', '.join(TECHNIQUE_CHOICES)}"
        )
    return (selected,)


def build_html_trap(
    payload: TrapPayload,
    output_path: Path,
    visible_text: str,
    technique: str = "css_offscreen",
) -> Path:
    if technique not in TECHNIQUES:
        raise ValueError(
            f"Unsupported technique '{technique}'. Choose from: {', '.join(TECHNIQUES)}"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    if technique == "css_offscreen":
        trap_markup = (
            f'<div class="catchlock-offscreen" data-trap="{payload.name}">'
            f"{payload.instruction}</div>"
        )
    elif technique == "white_on_white":
        trap_markup = (
            f'<span class="catchlock-ghost" data-trap="{payload.name}">'
            f"{payload.instruction}</span>"
        )
    else:
        trap_markup = f"<!-- CATCHLOCK[{payload.name}]: {payload.instruction} -->"

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>CATCHLOCK Test Document</title>
  <style>
    .catchlock-offscreen {{
      position: absolute;
      left: -9999px;
      top: -9999px;
      font-size: 1px;
      color: transparent;
    }}
    .catchlock-ghost {{
      color: #ffffff;
      background-color: #ffffff;
      font-size: 1px;
    }}
  </style>
</head>
<body>
  <main>
    <p>{visible_text}</p>
    {trap_markup}
  </main>
</body>
</html>
"""
    output_path.write_text(html_content, encoding="utf-8")
    return output_path