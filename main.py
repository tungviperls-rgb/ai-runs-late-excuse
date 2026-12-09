import os

ENTRY = "Sorry I'm late \u2014 my 6 a.m. update queued behind 2,318 AIs for 47 minutes, and my calendar rescheduled my morning before I woke up."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
