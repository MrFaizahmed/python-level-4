import mysql.connector

# DB Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="voting_system"
)
cursor = conn.cursor()


class VotingSystem:

    def register(self):
        username = input("Enter username: ")
        password = input("Enter password: ")

        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (%s, %s)",
                (username, password)
            )
            conn.commit()
            print("✅ Registration successful!")
        except:
            print("❌ Username already exists!")

    def login(self):
        username = input("Enter username: ")
        password = input("Enter password: ")

        cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )
        user = cursor.fetchone()

        if user:
            print("✅ Login successful!")
            return user
        else:
            print("❌ Invalid credentials!")
            return None

    def vote(self, user):
        if user[3]:  # has_voted
            print("❌ You have already voted!")
            return

        cursor.execute("SELECT * FROM candidates")
        candidates = cursor.fetchall()

        print("\n🗳 Candidates:")
        for c in candidates:
            print(f"{c[0]}. {c[1]}")

        choice = int(input("Enter candidate ID: "))

        # Add vote
        cursor.execute(
            "UPDATE candidates SET votes = votes + 1 WHERE id = %s",
            (choice,)
        )

        # Mark user voted
        cursor.execute(
            "UPDATE users SET has_voted = TRUE WHERE id = %s",
            (user[0],)
        )

        conn.commit()
        print("✅ Vote cast successfully!")

    def results(self):
        cursor.execute("SELECT name, votes FROM candidates")
        results = cursor.fetchall()

        print("\n📊 Voting Results:")
        for r in results:
            print(f"{r[0]} → {r[1]} votes")


def main():
    system = VotingSystem()

    while True:
        print("\n===== ONLINE VOTING SYSTEM =====")
        print("1. Register")
        print("2. Login & Vote")
        print("3. View Results")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            system.register()

        elif choice == '2':
            user = system.login()
            if user:
                system.vote(user)

        elif choice == '3':
            system.results()

        elif choice == '4':
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice!")


main()