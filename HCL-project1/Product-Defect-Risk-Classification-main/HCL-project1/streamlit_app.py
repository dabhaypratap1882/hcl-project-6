import os
import sys

# Add the current project root to sys.path so Streamlit can import the app module reliably.
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Support a legacy nested folder if present, but prefer the current project root.
NESTED_DIR = os.path.join(ROOT_DIR, "Product-Defect-Risk-Classification-main")
if os.path.isdir(NESTED_DIR) and NESTED_DIR not in sys.path:
    sys.path.insert(0, NESTED_DIR)

# Import the Streamlit app from the current workspace.
from frontend import app  # noqa: F401
