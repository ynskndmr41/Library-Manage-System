import os
from loan import Loan
from models import Book, Member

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

    def load_loans(self):
        loans = []
        for line in self.read_lines(self.LOANS_FILE):
            loans.append(Loan.from_line(line))
        return loans

    def save_loans(self, loans):
        lines = []
        for loan in loans:
            lines.append(loan.to_line())
        self.write_lines(self.LOANS_FILE, lines)

    def load_books(self):
        books = []
        for line in self.read_lines(self.BOOKS_FILE):
            books.append(Book.from_line(line))
        return books

    def save_books(self, books):
        lines = []
        for book in books:
            lines.append(book.to_line())
        self.write_lines(self.BOOKS_FILE, lines)

    def load_members(self):
        members = []
        for line in self.read_lines(self.MEMBERS_FILE):
            members.append(Member.from_line(line))
        return members
    
    def save_members(self, members):
        lines = []
        for member in members:
            lines.append(member.to_line())
        self.write_lines(self.MEMBERS_FILE, lines)
        