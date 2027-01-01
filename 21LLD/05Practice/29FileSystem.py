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
    """
    Base node for File and Directory.
    Input: name
    Output: node with name and creation timestamp
    """

    def __init__(self, name: str):
        self.name = name
        self.created_at = datetime.now()
        self.parent = None


class File(FileSystemNode):
    """
    Represents a file.
    Input: file name
    Output: file node with empty content
    """

    def __init__(self, name: str):
        super().__init__(name)
        self.content = ""

    def write(self, content: str):
        """
        Input: content text
        Output: None; replaces the stored file content
        """
        self.content = content

    def read(self) -> str:
        """
        Input: none
        Output: current file content
        """
        return self.content


class Directory(FileSystemNode):
    """
    Represents a directory.
    Input: directory name
    Output: directory node with a child-name-to-node mapping
    """

    def __init__(self, name: str):
        super().__init__(name)
        self.children = {}


class FileSystem:
    def __init__(self):
        self.root = Directory("/")

    def _split_path(self, path: str):
        """
        Input: absolute path, for example '/docs/projects'
        Output: path components, for example ['docs', 'projects']
        """
        if not path.startswith("/"):
            raise ValueError("Path must be absolute")

        parts = [part for part in path.split("/") if part]
        return parts

    def _get_directory(self, parts: list) -> Directory:
        """
        Input: directory components, for example ['docs', 'projects']
        Output: the Directory object representing /docs/projects
        """
        current = self.root

        for part in parts:
            node = current.children.get(part)

            if node is None:
                raise FileNotFoundError(f"Path not found: {'/'.join(parts)}")

            if not isinstance(node, Directory): # isinstance is a built-in function that checks if an object is an instance of a class or a subclass thereof.
                raise NotADirectoryError(part)

            current = node

        return current

    def mkdir(self, path: str):
        """
        Input: absolute directory path, for example '/docs/projects'
        Output: None; creates missing directories along the path
        """
        parts = self._split_path(path)
        if not parts:
            return

        current = self.root

        for part in parts:
            node = current.children.get(part)

            if node is None:
                node = Directory(part)
                node.parent = current
                current.children[part] = node

            if not isinstance(node, Directory):
                raise NotADirectoryError(part)

            current = node

    def create_file(self, path: str, content: str = ""):
        """
        Input: absolute file path and optional content
        Output: the created/existing File object
        """
        parts = self._split_path(path)
        if not parts:
            raise ValueError("A file name is required")

        parent = self._get_directory(parts[:-1])
        name = parts[-1]

        existing = parent.children.get(name)
        if existing is not None and not isinstance(existing, File):
            raise IsADirectoryError(name)

        file = existing if isinstance(existing, File) else File(name)
        file.parent = parent
        file.write(content)
        parent.children[name] = file
        return file

    def read_file(self, path: str) -> str:
        """
        Input: absolute file path
        Output: file content; raises if path is missing or is a directory
        """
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
        """
        Input: absolute directory path
        Output: sorted list of child names
        """
        directory = self._get_directory(self._split_path(path))
        return sorted(directory.children.keys())

    def remove(self, path: str):
        """
        Input: absolute file or directory path
        Output: None; removes the node and, for directories, all descendants
        """
        parts = self._split_path(path)
        if not parts:
            raise ValueError("Cannot remove the root directory")

        parent = self._get_directory(parts[:-1])
        name = parts[-1]

        if name not in parent.children:
            raise FileNotFoundError(path)

        del parent.children[name]

    def _get_node(self, path: str):
        """
        Input: absolute file or directory path
        Output: the corresponding File or Directory node
        """
        parts = self._split_path(path)
        if not parts:
            return self.root

        parent = self._get_directory(parts[:-1])
        node = parent.children.get(parts[-1])

        if node is None:
            raise FileNotFoundError(path)

        return node

    def search(self, path: str, name: str):
        """
        Input: absolute starting directory and a file/directory name
        Output: list of absolute paths whose final component matches name
        """
        directory = self._get_directory(self._split_path(path))
        matches = []

        def visit(current_directory: Directory, current_path: str):
            for child_name, node in current_directory.children.items():
                child_path = "/" + child_name if current_path == "/" else f"{current_path}/{child_name}"

                if child_name == name:
                    matches.append(child_path)

                if isinstance(node, Directory):
                    visit(node, child_path)

        visit(directory, "/" if path == "/" else path.rstrip("/"))
        return matches

    def rename(self, path: str, new_name: str):
        """
        Input: absolute source path and a new child name
        Output: None; renames the node in place
        """
        if not new_name or "/" in new_name:
            raise ValueError("New name must be a non-empty child name")

        parts = self._split_path(path)
        if not parts:
            raise ValueError("Cannot rename the root directory")

        parent = self._get_directory(parts[:-1])
        old_name = parts[-1]

        if old_name not in parent.children:
            raise FileNotFoundError(path)
        if new_name in parent.children:
            raise FileExistsError(new_name)

        node = parent.children.pop(old_name)
        node.name = new_name
        parent.children[new_name] = node

    def move(self, source_path: str, destination_path: str):
        """
        Input: absolute source path and absolute destination path
        Output: None
        - Existing directory destination: move source inside it
        - Missing destination: destination's final name becomes the new name
        """
        source_parts = self._split_path(source_path)
        destination_parts = self._split_path(destination_path)

        if not source_parts:
            raise ValueError("Cannot move the root directory")
        if not destination_parts:
            raise ValueError("Destination is required")

        source_parent = self._get_directory(source_parts[:-1])
        source_name = source_parts[-1]

        if source_name not in source_parent.children:
            raise FileNotFoundError(source_path)

        node = source_parent.children[source_name]

        destination_parts_path = "/".join(destination_parts)
        try:
            destination_node = self._get_node(destination_path)
        except FileNotFoundError:
            destination_node = None

        if isinstance(destination_node, Directory):
            destination_parent = destination_node
            destination_name = source_name
        else:
            destination_parent = self._get_directory(destination_parts[:-1])
            destination_name = destination_parts[-1]

        if destination_name in destination_parent.children:
            raise FileExistsError(destination_path)

        if isinstance(node, Directory):
            current = destination_parent
            while current is not None:
                if current is node:
                    raise ValueError("Cannot move a directory inside itself")
                current = getattr(current, "parent", None)

        del source_parent.children[source_name]
        node.parent = destination_parent
        destination_parent.children[destination_name] = node

if __name__ == "__main__":
    fs = FileSystem()
    fs.mkdir("/docs")
    fs.create_file("/docs/readme.txt", "Hello")

    print(fs.list_directory("/docs"))
    print(fs.read_file("/docs/readme.txt"))
