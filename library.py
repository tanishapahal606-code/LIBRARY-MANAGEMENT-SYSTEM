from datetime import datetime, timedelta
from utils import calculate_fine

class Library:
    def __init__(self):
        self.books = {
            101: {"title": "Python Basics", "available": True},
            102: {"title": "Data Structures", "available": True},
            103: {"title": "Algorithms", "available": True},
        }

        self.issued_books = {}
        self.login_records = []

    def student_login(self, roll_no, branch, course):
        login_time = datetime.now()

        record = {
            "roll_no": roll_no,
            "branch": branch,
            "course": course,
            "login_time": login_time
        }

        self.login_records.append(record)

        print("\n✅ Login Successful!")
        print(f"🆔 Roll No: {roll_no}")
        print(f"🏫 Branch: {branch}")
        print(f"📘 Course: {course}")
        print(f"⏰ Login Time: {login_time.strftime('%d-%m-%Y %H:%M:%S')}")

    def show_login_records(self):
        if not self.login_records:
            print("\n📭 No login records found.")
            return

        print("\n📋 Student Login Records:")
        for rec in self.login_records:
            print(f"Roll No: {rec['roll_no']} | Branch: {rec['branch']} | Course: {rec['course']}")
            print(f"Login Time: {rec['login_time'].strftime('%d-%m-%Y %H:%M:%S')}")
            print("-"*40)

    def display_books(self):
        print("\n📚 Available Books:")
        for book_id, info in self.books.items():
            status = "Available" if info["available"] else "Issued"
            print(f"ID: {book_id} | {info['title']} | Status: {status}")

    def issue_book(self, book_id, student_name, days):
        if book_id not in self.books:
            print("❌ Invalid Book ID!")
            return

        if not self.books[book_id]["available"]:
            print("❌ Book already issued!")
            return

        # ✅ Restrict to max 7 days
        if days > 7:
            print("❌ Book can only be issued for maximum 7 days!")
            print("👉 Please re-issue the book after returning it.")
            return

        issue_date = datetime.now()
        return_date = issue_date + timedelta(days=days)

        self.books[book_id]["available"] = False
        self.issued_books[book_id] = {
            "student": student_name,
            "issue_date": issue_date,
            "return_date": return_date,
            "days": days
        }

        print("\n✅ Book Issued Successfully!")
        print(f"📖 Book: {self.books[book_id]['title']}")
        print(f"👤 Student: {student_name}")
        print(f"📅 Issue Date: {issue_date.strftime('%d-%m-%Y')}")
        print(f"📅 Return Date: {return_date.strftime('%d-%m-%Y')}")

    def return_book(self, book_id):
        if book_id not in self.issued_books:
            print("❌ This book was not issued!")
            return

        record = self.issued_books[book_id]
        today = datetime.now()
        due_date = record["return_date"]

        delay_days = (today - due_date).days

        fine = 0
        if delay_days > 0:
            fine = calculate_fine(delay_days)

        self.books[book_id]["available"] = True
        del self.issued_books[book_id]

        print("\n📥 Book Returned Successfully!")
        print(f"📖 Book: {self.books[book_id]['title']}")
        print(f"👤 Student: {record['student']}")

        if fine > 0:
            print(f"⚠ Late Return: {delay_days} days")
            print(f"💰 Fine to Pay: ₹{fine}")
        else:
            print("✅ Returned on time. No fine!")

    def show_issued_books(self):
        if not self.issued_books:
            print("\n📭 No books issued.")
            return

        print("\n📌 Issued Books Details:")
        today = datetime.now()

        for book_id, record in self.issued_books.items():
            issue_date = record["issue_date"]
            return_date = record["return_date"]

            days_passed = (today - issue_date).days

            print(f"\n📖 Book ID: {book_id} | {self.books[book_id]['title']}")
            print(f"👤 Student: {record['student']}")
            print(f"📅 Issue Date: {issue_date.strftime('%d-%m-%Y')}")
            print(f"📅 Return Date: {return_date.strftime('%d-%m-%Y')}")

            # ✅ Reminder on 6th day
            if days_passed == 6:
                print("🔔 Reminder: Please return the book tomorrow to avoid fine!")