import random
import sqlite3

db = sqlite3.connect("database.db")
db.execute("PRAGMA foreign_keys = ON")

db.execute("DELETE FROM replies")
db.execute("DELETE FROM item_classes")
db.execute("DELETE FROM comments")
db.execute("DELETE FROM items")
db.execute("DELETE FROM users")

user_count = 1000
item_count = 10**6
comment_count = 10**7

for i in range(1, user_count + 1):
    db.execute(
        "INSERT INTO users (username) VALUES (?)",
        ["user" + str(i)],
    )

for i in range(1, item_count + 1):
    db.execute(
        """INSERT INTO items (title, artist, rating, user_id)
           VALUES (?, ?, ?, ?)""",
        ["item" + str(i), "artist", random.randint(1, 5),
         random.randint(1, user_count)],
    )

for i in range(1, comment_count + 1):
    item_id = random.randint(1, item_count)
    user_id = random.randint(1, user_count)
    db.execute(
        """INSERT INTO comments (content, item_id, user_id)
           VALUES (?, ?, ?)""",
        ["comment" + str(i), item_id, user_id],
    )

db.commit()
db.close()
