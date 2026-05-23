import sys
import os

lib_path = os.path.join(os.path.dirname(__file__), 'lib')
print(f"Lib path: {lib_path}")
print(f"Lib path exists: {os.path.exists(lib_path)}")

sys.path.insert(0, lib_path)
print(f"Python path: {sys.path[:5]}")

try:
    from fastapi import FastAPI
    print("FastAPI imported successfully!")
except ImportError as e:
    print(f"Import error: {e}")