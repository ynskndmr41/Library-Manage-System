class Loan:
    def __init__(self, loan_id, member_id, book_id, loan_date, due_date, return_date="", status="AKTIF", fine=0.0):
        self.loan_id = loan_id
        self.member_id = member_id
        self.book_id = book_id
        self.loan_date = loan_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status
        self.fine = fine