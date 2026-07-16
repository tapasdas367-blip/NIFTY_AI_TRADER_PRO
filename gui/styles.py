# gui/styles.py

# ---------- COLORS ----------

BG_COLOR = "#1E1E1E"
PANEL_COLOR = "#2B2B2B"
BORDER_COLOR = "#3A3A3A"

TEXT_COLOR = "#FFFFFF"
TITLE_COLOR = "#00E676"

GREEN = "#00E676"
RED = "#FF5252"
YELLOW = "#FFC107"
BLUE = "#42A5F5"

BUTTON_BG = "#37474F"
BUTTON_HOVER = "#455A64"

# ---------- MAIN WINDOW ----------

MAIN_STYLE = f"""
QMainWindow {{
    background-color:{BG_COLOR};
    color:{TEXT_COLOR};
}}

QWidget {{
    background-color:{BG_COLOR};
    color:{TEXT_COLOR};
    font-size:11pt;
}}

QGroupBox {{
    background-color:{PANEL_COLOR};
    border:1px solid {BORDER_COLOR};
    border-radius:8px;
    margin-top:8px;
    padding:8px;
    font-weight:bold;
}}

QGroupBox::title {{
    subcontrol-origin: margin;
    left:10px;
    padding:0 5px;
    color:{TITLE_COLOR};
}}

QLabel {{
    color:{TEXT_COLOR};
}}

QPushButton {{
    background:{BUTTON_BG};
    color:white;
    border:none;
    border-radius:6px;
    padding:8px;
}}

QPushButton:hover {{
    background:{BUTTON_HOVER};
}}
"""

# ---------- STATUS COLORS ----------

STATUS_OK = f"""
QLabel {{
    color:{GREEN};
    font-weight:bold;
}}
"""

STATUS_BAD = f"""
QLabel {{
    color:{RED};
    font-weight:bold;
}}
"""

STATUS_WAIT = f"""
QLabel {{
    color:{YELLOW};
    font-weight:bold;
}}
"""

TITLE_STYLE = f"""
QLabel {{
    color:{TITLE_COLOR};
    font-size:22px;
    font-weight:bold;
}}
"""

VALUE_STYLE = """
QLabel{
    font-size:16px;
    font-weight:bold;
}
"""

SMALL_STYLE = """
QLabel{
    font-size:10px;
}
"""