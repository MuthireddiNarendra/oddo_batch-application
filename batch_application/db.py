
import psycopg2
from psycopg2.extras import execute_values
from typing import Dict, Any, List

# Supabase database credentials
DATABASE_USERNAME = "postgres.zgsprzxokhdcerppgqrl"
DATABASE_PASSWORD = "NArendra@123@"
DATABASE_HOST = "aws-0-ap-southeast-1.pooler.supabase.com"
DATABASE_NAME = "postgres"
DATABASE_PORT = "5432"

try:
    # Connect to PostgreSQL
    conn = psycopg2.connect(
        dbname=DATABASE_NAME,
        user=DATABASE_USERNAME,
        password=DATABASE_PASSWORD,
        host=DATABASE_HOST,
        port=DATABASE_PORT
    )
    cursor = conn.cursor()
    print("✅ Connected to the database")

except Exception as e:
    print("❌ Error:", e)


# ------------------ POST DATA FUNCTION ------------------
async def post_data(table_name: str, data: Any) -> Dict[str, Any]:
    """
    Insert data (dict or list of dicts) into given PostgreSQL table.
    """
    try:
        if not data:
            return {"error": "No data provided"}

        # Handle both single dict and list of dicts
        rows = data if isinstance(data, list) else [data]

        # Extract columns dynamically
        columns = list(rows[0].keys())
        values = [[row.get(col) for col in columns] for row in rows]

        # SQL statement
        insert_sql = f"""
            INSERT INTO {table_name} ({','.join(columns)})
            VALUES %s
            ON CONFLICT DO NOTHING
        """

        # Execute bulk insert
        execute_values(cursor, insert_sql, values)
        conn.commit()

        return {"success": True, "rows_inserted": len(rows)}

    except Exception as e:
        conn.rollback()
        return {"error": str(e)}
