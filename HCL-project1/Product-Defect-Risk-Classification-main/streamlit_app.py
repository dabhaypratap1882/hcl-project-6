import os
import sys

# Add the nested project directory to sys.path so Streamlit can import the app module.
ROOT_DIR = os.path.dirname(__file__)
NESTED_DIR = os.path.join(ROOT_DIR, "Product-Defect-Risk-Classification-main")
if NESTED_DIR not in sys.path:
    sys.path.insert(0, NESTED_DIR)

# Import the nested Streamlit app.
from frontend import app  # noqa: F401
