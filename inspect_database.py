import sqlite3

db = sqlite3.connect("chatbot_memory.sqlite")

print("\n========== DATABASE TABLES ==========")

tables = db.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

for table in tables:
    print(table[0])

print("\n========== SAVED CONVERSATIONS ==========")

if any(t[0] == "checkpoints" for t in tables):
    threads = db.execute(
        "SELECT DISTINCT thread_id FROM checkpoints"
    ).fetchall()

    for thread in threads:
        print(thread[0])
else:
    print("Checkpoints table not found.")

print("\n========== LONG-TERM MEMORIES ==========")

if any(t[0] == "long_term_memories" for t in tables):
    memories = db.execute(
        "SELECT user_id, memory_key, memory_value "
        "FROM long_term_memories"
    ).fetchall()

    for memory in memories:
        print(memory)
else:
    print("Long-term memory table not found.")

db.close()
