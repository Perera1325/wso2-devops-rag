import os

def load_docs(doc_dir="data/docs"):
    docs = []
    
    for file in os.listdir(doc_dir):
        if file.endswith(".txt"):
            with open(os.path.join(doc_dir, file), "r", encoding="utf-8") as f:
                docs.append(f.read())
    
    return docs


if __name__ == "__main__":
    docs = load_docs()
    print(f"Loaded {len(docs)} documents")