from pathlib import Path
import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

conn = psycopg2.connect(DATABASE_URL)
cursor = conn.cursor()

schema_path = Path(__file__).parent / "schema.sql"

with open(schema_path, "r", encoding="utf-8") as file:
    cursor.execute(file.read())

cursor.execute(
    """
    INSERT INTO orders (
        order_id,
        customer_name,
        status,
        created_at
    )
    VALUES (
        4521,
        'John Doe',
        'IN_TRANSIT',
        NOW()
    )
    ON CONFLICT (order_id) DO NOTHING;
    """
)

cursor.execute(
    """
    INSERT INTO order_items (
        order_id,
        product_name,
        quantity,
        price
    )
    VALUES (
        4521,
        'Wireless Mouse',
        1,
        1499.00
    );
    """
)

cursor.execute(
    """
    INSERT INTO deliveries (
        order_id,
        carrier,
        tracking_number,
        estimated_date
    )
    VALUES (
        4521,
        'BlueDart',
        'BD123456789',
        CURRENT_DATE + INTERVAL '3 days'
    );
    """
)

conn.commit()

cursor.close()
conn.close()

print("Database seeded successfully.")