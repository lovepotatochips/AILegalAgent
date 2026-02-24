import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

print(f"Current directory: {os.getcwd()}")
print(f"Script directory: {os.path.dirname(__file__)}")

from app.core.vector_db import VECTOR_DB_PATH
print(f"VECTOR_DB_PATH: {VECTOR_DB_PATH}")
print(f"Path exists: {os.path.exists(VECTOR_DB_PATH)}")
print(f"Contents: {os.listdir(VECTOR_DB_PATH) if os.path.exists(VECTOR_DB_PATH) else 'N/A'}")
