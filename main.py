from library import Library

def show_menu():
    print("\n" + "="*45)
    print("📚 LIBRARY MANAGEMENT SYSTEM")
    print("="*45)
    print("1. View Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View Issued Books")
    print("5. View Login Records")
    print("6. Exit")
    print("="*45)


def student_login_ui(lib):
    print("\n" + "="*45)
    print("🎓 STUDENT LOGIN")
    print("="*45)

    roll_no = input("Enter Roll Number: ").strip()
    branch = input("Enter Branch: ").strip()
    course = input("Enter Course: ").strip()

    # basic validation
    if not roll_no or not branch or not course:
        print("❌ All fields are required! Please login again.\n")
        return student_login_ui(lib)

    lib.student_login(roll_no, branch, course)


def main():
    lib = Library()

    # ✅ LOGIN BEFORE ACCESS
    student_login_ui(lib)

    while True:
        show_menu()

        try:
            choice = int(input("👉 Enter your choice (1-6): "))
        except ValueError:
            print("❌ Invalid input! Please enter a number between 1 and 6.")
            continue

        # 📚 View Books
        if choice == 1:
            lib.display_books()

        # 📖 Issue Book
        elif choice == 2:
            lib.display_books()

            try:
                book_id = int(input("Enter Book ID to issue: "))
                student_name = input("Enter Student Name: ").strip()

                if not student_name:
                    print("❌ Student name cannot be empty!")
                    continue

                days = int(input("Enter number of days (Max 7 days): "))

                # extra validation (UI side)
                if days <= 0:
                    print("❌ Days must be greater than 0!")
                    continue

                lib.issue_book(book_id, student_name, days)

            except ValueError:
                print("❌ Invalid input! Please enter correct values.")

        # 📥 Return Book
        elif choice == 3:
            try:
                book_id = int(input("Enter Book ID to return: "))
                lib.return_book(book_id)
            except ValueError:
                print("❌ Invalid Book ID!")

        # 📌 View Issued Books
        elif choice == 4:
            lib.show_issued_books()

        # 📋 View Login Records
        elif choice == 5:
            lib.show_login_records()

        # 🚪 Exit
        elif choice == 6:
            print("\n👋 Thank you for using the Library System!")
            print("📌 Visit Again!\n")
            break

        else:
            print("❌ Invalid choice! Please select between 1-6.")


if __name__ == "__main__":
    main()