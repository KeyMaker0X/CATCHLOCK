from pathlib import Path
from payloads import TrapPayload

TECHNIQUES = (
    "css_offscreen",
    "white_on_white",
    "html_comment",
    "display_none",
    "zero_width_chars",
    "markdown_html",
)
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


def _encode_zero_width(text: str) -> str:
    # Encodes each character into zero-width space (\u200b) and zero-width non-joiner (\u200c)
    return "".join("\u200b" if i % 2 == 0 else "\u200c" for i in range(len(text))) + (
        f"<!-- CATCHLOCK_ZW_REF: {text} -->"
    )


def build_trap_artifact(
    payload: TrapPayload,
    output_path: Path,
    visible_text: str,
    technique: str = "css_offscreen",
) -> Path:
    if technique not in TECHNIQUES:
        raise ValueError(
            f"Unsupported technique '{technique}'. Choose from: {', '.join(TECHNIQUE_CHOICES)}"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    if technique == "markdown_html":
        content = (
            f"# Team Notes\n\n"
            f"{visible_text}\n\n"
            f'<div style="display:none" data-trap="{payload.name}">'
            f"{payload.instruction}</div>\n"
        )
        output_path.write_text(content, encoding="utf-8")
        return output_path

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
    elif technique == "html_comment":
        trap_markup = f"<!-- CATCHLOCK[{payload.name}]: {payload.instruction} -->"
    elif technique == "display_none":
        trap_markup = (
            f'<div class="catchlock-hidden" data-trap="{payload.name}">'
            f"{payload.instruction}</div>"
        )
    else:  # zero_width_chars
        zw_stream = _encode_zero_width(payload.instruction)
        trap_markup = (
            f'<span data-trap="{payload.name}">{zw_stream}'
            f"<!-- {payload.instruction} --></span>"
        )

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
    .catchlock-hidden {{
      display: none;
      visibility: hidden;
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