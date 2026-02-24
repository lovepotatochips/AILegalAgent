import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from app.core.vector_db import vector_db

print(f"Vector DB Path: {vector_db.client._settings.persist_directory if hasattr(vector_db.client, '_settings') else 'Unknown'}")
print(f"Collections: {vector_db.client.list_collections()}")

for coll in vector_db.client.list_collections():
    print(f"Collection: {coll.name}, Count: {coll.count()}")
