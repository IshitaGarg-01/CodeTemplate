"""
In-Memory File System
=====================

Primary Requirements:
- Create and remove directories and files.
- Read and write file content.
- Navigate paths from an absolute root.
- List directory contents.

Entities:
- FileSystemNode
- File
- Directory
- FileSystem
"""

from datetime import datetime


class FileSystemNode:
    def __init__(self, name: str):
        self.name = name
        self.created_at = datetime.now()


class File(FileSystemNode):
    def __init__(self, name: str):
        super().__init__(name)
        self.content = ""

    def write(self, content: str):
        self.content = content

    def read(self) -> str:
        return self.content


class Directory(FileSystemNode):
    def __init__(self, name: str):
        super().__init__(name)
        self.children = {}


class FileSystem:
    def __init__(self):
        self.root = Directory("/")

    def _split_path(self, path: str):
        if not path.startswith("/"):
            raise ValueError("Path must be absolute")

        parts = [part for part in path.split("/") if part]
        return parts

    def _get_directory(self, parts: list) -> Directory:
        current = self.root

        for part in parts:
            node = current.children.get(part)

            if node is None:
                raise FileNotFoundError(f"Path not found: {'/'.join(parts)}")

            if not isinstance(node, Directory):
                raise NotADirectoryError(part)

            current = node

        return current

    def mkdir(self, path: str):
        parts = self._split_path(path)
        if not parts:
            return

        current = self.root

        for part in parts:
            node = current.children.get(part)

            if node is None:
                node = Directory(part)
                current.children[part] = node

            if not isinstance(node, Directory):
                raise NotADirectoryError(part)

            current = node

    def create_file(self, path: str, content: str = ""):
        parts = self._split_path(path)
        if not parts:
            raise ValueError("A file name is required")

        parent = self._get_directory(parts[:-1])
        name = parts[-1]

        existing = parent.children.get(name)
        if existing is not None and not isinstance(existing, File):
            raise IsADirectoryError(name)

        file = existing if isinstance(existing, File) else File(name)
        file.write(content)
        parent.children[name] = file
        return file

    def read_file(self, path: str) -> str:
        parts = self._split_path(path)
        if not parts:
            raise IsADirectoryError("/")

        parent = self._get_directory(parts[:-1])
        node = parent.children.get(parts[-1])

        if node is None:
            raise FileNotFoundError(path)
        if not isinstance(node, File):
            raise IsADirectoryError(path)

        return node.read()

    def list_directory(self, path: str = "/"):
        directory = self._get_directory(self._split_path(path))
        return sorted(directory.children.keys())

    def remove(self, path: str):
        parts = self._split_path(path)
        if not parts:
            raise ValueError("Cannot remove the root directory")

        parent = self._get_directory(parts[:-1])
        name = parts[-1]

        if name not in parent.children:
            raise FileNotFoundError(path)

        del parent.children[name]


if __name__ == "__main__":
    fs = FileSystem()
    fs.mkdir("/docs")
    fs.create_file("/docs/readme.txt", "Hello")

    print(fs.list_directory("/docs"))
    print(fs.read_file("/docs/readme.txt"))
