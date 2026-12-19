from datetime import date

class Loan:
    def __init__(self, loan_id, member_id, book_id, loan_date, due_date,
                 return_date="", status="AKTIF", fine=0.0):
        self.loan_id = loan_id
        self.member_id = member_id
        self.book_id = book_id
        self.loan_date = loan_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status
        self.fine = fine

    def to_line(self):
        return "|".join([
            str(self.loan_id),
            str(self.member_id),
            str(self.book_id),
            self.loan_date,
            self.due_date,
            self.return_date,
            self.status,
            str(self.fine),
        ])

    @staticmethod
    def from_line(line):
        p = line.split("|")
        return Loan(int(p[0]), int(p[1]), int(p[2]),
                    p[3], p[4], p[5], p[6], float(p[7]))

    def is_overdue(self, today):
        if self.status != "AKTIF":
            return False
        return today > date.fromisoformat(self.due_date)

    def calculate_fine(self, today, daily_fine):
        if not self.is_overdue(today):
            return 0.0
        late_days = (today - date.fromisoformat(self.due_date)).days
        return late_days * daily_fine
    