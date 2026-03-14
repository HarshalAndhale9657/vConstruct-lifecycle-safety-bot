import os

def load_txt_documents():

    # go from notebooks → project root
    project_root = os.path.abspath(os.path.join(os.getcwd(), ".."))

    base_path = os.path.join(project_root, "data", "txt")

    print("Scanning directory:", base_path)

    documents = []

    for root, dirs, files in os.walk(base_path):
        for file in files:

            if file.endswith(".txt"):

                file_path = os.path.join(root, file)

                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                documents.append({
                    "file": file,
                    "path": file_path,
                    "content": content
                })

    return documents