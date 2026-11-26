from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

CATCHLOCK_ART = r"""
   ______      __       __    __    ____  ________ __
  / ____/___ _/ /______/ /_  / /   / __ \/ ____/ //_/
 / /   / __ `/ __/ ___/ __ \/ /   / / / / /   / ,<   
/ /___/ /_/ / /_/ /__/ / / / /___/ /_/ / /___/ /| |  
\____/\__,_/\__/\___/_/ /_/_____/\____/\____/_/ |_|  
"""


def print_banner(console: Console, tool_name: str = "CATCHLOCK") -> None:
    banner_art = Text(CATCHLOCK_ART.strip("\n"), style="bold bright_red")
    tagline = Text(
        f"{tool_name} // AI Agent Trap & Prompt-Injection Lab",
        style="bold bright_cyan",
    )
    copyright_line = Text(
        "© Hasitha Shyamain - KEYMAKER0X",
        style="bold yellow",
    )
    content = Align.center(
        Text.assemble(banner_art, "\n\n", tagline, "\n", copyright_line)
    )
    panel = Panel(
        content,
        border_style="bright_cyan",
        padding=(1, 2),
    )
    console.print(panel)