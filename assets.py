
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

# VineHostAgency brand colours
COLORS = {
    "primary": "#0E3B2E",
    "primary_dark": "#09291F",
    "primary_light": "#477A65",
    "secondary": "#174D3D",
    "accent": "#D4E0D9",

    "background": "#F7F8F5",
    "surface": "#FFFFFF",
    "white": "#FFFFFF",

    "charcoal": "#1C2923",
    "text": "#1C2923",
    "muted": "#68766F",
    "border": "#DCE4DE",

    "danger": "#B42318",
}

# VineHostAgency logos
LOGO = ASSETS_DIR / "vinehost-logo.webp"
DARK_LOGO = ASSETS_DIR / "vinehost-dark.png"

# Confirm that logo files exist
if not LOGO.exists():
    raise FileNotFoundError(f"Main logo not found: {LOGO}")

if not DARK_LOGO.exists():
    raise FileNotFoundError(f"Dark logo not found: {DARK_LOGO}")
