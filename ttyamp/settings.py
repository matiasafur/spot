"""User settings in ~/.config/ttyamp/config.toml."""

import tomllib

from ttyamp.config import CONFIG_DIR

CONFIG_FILE = CONFIG_DIR / "config.toml"

DEFAULTS = {
    # Client ID of your Spotify app (https://developer.spotify.com/dashboard)
    "client_id": "",
    # Cover art style: halfblocks | pixels | ascii | ascii-color | braille | braille-color
    "cover_style": "halfblocks",
    # Panes hidden with Shift+1..4: library | items | lyrics | queue
    "hidden_panes": [],
}

HEADER = """# ttyamp settings
# client_id: Client ID of your Spotify app (redirect URI http://127.0.0.1:8989/login)
# cover_style: halfblocks | pixels | ascii | ascii-color | braille | braille-color
#   (press c in ttyamp to cycle through them; the choice is saved here)
# hidden_panes: panes hidden with Shift+1..4, e.g. ["lyrics", "queue"]
"""


def load() -> dict:
    try:
        with open(CONFIG_FILE, "rb") as f:
            return {**DEFAULTS, **tomllib.load(f)}
    except (OSError, tomllib.TOMLDecodeError):
        return dict(DEFAULTS)


def save(settings: dict) -> None:
    lines = [HEADER]
    for k, v in settings.items():
        if isinstance(v, str):
            lines.append(f'{k} = "{v}"')
        elif isinstance(v, (list, tuple)):
            lines.append(f"{k} = [" + ", ".join(f'"{x}"' for x in v) + "]")
        else:
            lines.append(f"{k} = {str(v).lower()}")
    CONFIG_FILE.write_text("\n".join(lines) + "\n")
