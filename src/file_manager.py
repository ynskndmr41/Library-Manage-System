import os

class FileManager:
    BOOKS_FILE = "books.txt"
    MEMBERS_FILE = "members.txt"
    LOANS_FILE = "loans.txt"

    def __init__(self):
        src_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_dir = os.path.join(src_dir, "..", "data")

    def ensure_files(self):
        os.makedirs(self.data_dir, exist_ok=True)
        for name in (self.BOOKS_FILE, self.MEMBERS_FILE, self.LOANS_FILE):
            path = os.path.join(self.data_dir,name)
            if not os.path.exists(path):
                open(path, "w", encoding="utf-8").close()

    def read_lines(self, filename):
        path = os.path.join(self.data_dir, filename)
        with open(path, "r", encoding="utf-8") as f:
            lines = f.read().splitlines()
        return [line for line in lines if line.strip()]

    def write_lines(self, filename, lines):
        path = os.path.join(self.data_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    def next_id(self, lines):
        if not lines:
            return 1
        ids = []
        for line in lines:
            ids.append(int(line.split("|")[0]))
        return max(ids) + 1