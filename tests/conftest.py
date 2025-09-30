# tests/conftest.py
import sys
import os

# add the parent dir (project root) to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
