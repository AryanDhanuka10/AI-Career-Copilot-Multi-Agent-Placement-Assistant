import os

folders = [
    "app/agents",
    "app/rag",
    "app/llm",
    "app/utils",
    "data",
    "tests"
]

files = {
    "app/main.py": "",
    "app/agents/resume_agent.py": "",
    "app/rag/embedder.py": "",
    "app/rag/vector_store.py": "",
    "app/llm/llm_client.py": "",
    "app/utils/file_loader.py": "",
    "config.py": "",
    ".env": "",
    "README.md": "# AI Career Copilot\n",
    "requirements.txt": ""
}

def create_structure():
    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    for file_path, content in files.items():
        with open(file_path, "w") as f:
            f.write(content)

    print("Project structure created successfully.")

if __name__ == "__main__":
    create_structure()