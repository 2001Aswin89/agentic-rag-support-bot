import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_order(order_id: int):
    conn = psycopg2.connect(DATABASE_URL)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            order_id,
            customer_name,
            status
        FROM orders
        WHERE order_id = %s
        """,
        (order_id,),
    )

    order = cursor.fetchone()

    cursor.close()
    conn.close()

    return order


if __name__ == "__main__":
    result = get_order(4521)
    print(result)