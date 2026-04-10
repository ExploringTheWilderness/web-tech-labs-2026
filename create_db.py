import json
import sqlite3
import random
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CARS_JSON = os.path.join(BASE_DIR, "cars.json")
DEALERS_JSON = os.path.join(BASE_DIR, "dealers.json")
DB_PATH = os.path.join(BASE_DIR, "cars_dealers.db")


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def create_tables(cursor: sqlite3.Cursor) -> None:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dealers (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name    TEXT    NOT NULL,
            city    TEXT    NOT NULL,
            address TEXT    NOT NULL,
            area    TEXT,
            rating  REAL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cars (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            firm      TEXT    NOT NULL,
            model     TEXT    NOT NULL,
            year      INTEGER NOT NULL,
            power     INTEGER NOT NULL,
            color     TEXT    NOT NULL,
            price     INTEGER NOT NULL,
            dealer_id INTEGER NOT NULL,
            FOREIGN KEY (dealer_id) REFERENCES dealers (id)
        );
    """)


def insert_dealers(cursor: sqlite3.Cursor, dealers: list[dict]) -> list[int]:
    dealer_ids = []
    for d in dealers:
        cursor.execute(
            "INSERT INTO dealers (name, city, address, area, rating) VALUES (?, ?, ?, ?, ?);",
            (d["Name"], d["City"], d["Address"], d["Area"], d["Rating"]),
        )
        dealer_ids.append(cursor.lastrowid)
    return dealer_ids


def insert_cars(cursor: sqlite3.Cursor, cars: list[dict], dealer_ids: list[int]) -> None:
    for car in cars:
        dealer_id = random.choice(dealer_ids)
        cursor.execute(
            "INSERT INTO cars (firm, model, year, power, color, price, dealer_id) "
            "VALUES (?, ?, ?, ?, ?, ?, ?);",
            (car["firm"], car["model"], car["year"], car["power"], car["color"], car["price"], dealer_id),
        )


def main() -> None:
    cars_data = load_json(CARS_JSON)["cars"]
    dealers_data = load_json(DEALERS_JSON)

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    cursor = conn.cursor()

    create_tables(cursor)
    dealer_ids = insert_dealers(cursor, dealers_data)
    insert_cars(cursor, cars_data, dealer_ids)

    conn.commit()
    conn.close()

    print(f"База данных создана: {DB_PATH}")


if __name__ == "__main__":
    main()
