import os

for root, _, files in os.walk("app"):
    for file in files:
        if file.endswith(".py"):
            path = os.path.join(root, file)
            with open(path, "r") as f:
                content = f.read()
            if "from __future__ import annotations" not in content and ("| None" in content or " | " in content):
                with open(path, "w") as f:
                    f.write("from __future__ import annotations\n" + content)
