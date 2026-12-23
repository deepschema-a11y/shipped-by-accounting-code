"""new_app.py - creates the folder and record for a new app."""
import pathlib
import sys

README = """# {name}
Owner: {owner}
Data: {data}
Review date: {review}
"""

def create(root, name, owner, data, review):
    path = pathlib.Path(root) / name
    path.mkdir(parents=True, exist_ok=False)
    (path / "README.md").write_text(README.format(name=name, owner=owner,
                                                  data=data, review=review))
    (path / ".gitignore").write_text(".env\n")
    return path

if __name__ == "__main__":
    create(*sys.argv[1:6])
