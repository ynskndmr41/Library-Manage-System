class Book:
    def __init__(self, book_id, title, author, isbn, category,
                 total_copies, available_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.category = category
        self.total_copies = total_copies
        self.available_copies = available_copies

    def is_available(self):
        return self.available_copies > 0

    def to_line(self):
        return "|".join([
            str(self.book_id),
            self.title,
            self.author,
            self.isbn,
            self.category,
            str(self.total_copies),
            str(self.available_copies),
        ])

    @staticmethod
    def from_line(line):
        p = line.split("|")
        return Book(int(p[0]), p[1], p[2], p[3], p[4], int(p[5]), int(p[6]))


class Member:
    def __init__(self, member_id, full_name, phone):
        self.member_id = member_id
        self.full_name = full_name
        self.phone = phone

    def to_line(self):
        return "|".join([
            str(self.member_id),
            self.full_name,
            self.phone,
        ])

    @staticmethod
    def from_line(line):
        p = line.split("|")
        return Member(int(p[0]), p[1], p[2])