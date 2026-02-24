import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from app.core.vector_db import vector_db

print("Testing vector query...")
print(f"Laws count: {vector_db.get_collection_count('legal_laws')}")

try:
    results = vector_db.query("legal_laws", "刑事责任", n_results=3)
    print(f"Query results: {results}")
    print(f"Documents found: {len(results.get('documents', [[]])[0])}")
    if results.get('documents'):
        for i, (doc, meta) in enumerate(zip(results['documents'][0], results['metadatas'][0])):
            print(f"\n{i+1}. {doc[:100]}...")
            print(f"   Metadata: {meta}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
