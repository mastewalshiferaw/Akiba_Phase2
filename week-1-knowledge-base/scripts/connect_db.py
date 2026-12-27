import os
from pathlib import Path
import psycopg2
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
QUERIES_PATH = BASE_DIR / "database" / "queries.sql"


def load_db_config() -> dict:
    """Load and validate PostgreSQL configuration from .env."""
    load_dotenv(dotenv_path=ENV_PATH)

    config = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": os.getenv("DB_PORT", "5432"),
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
    }

    missing = [key for key, value in config.items() if not value]
    if missing:
        raise ValueError(
            f"Missing database configuration in .env: {', '.join(missing)}"
        )

    return config


def parse_queries(sql_path: Path) -> list[tuple[str, str]]:
    """Read SQL file and return a list of (title, query_sql) tuples."""
    if not sql_path.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_path}")

    raw_sql = sql_path.read_text(encoding="utf-8")
    parsed = []

    for chunk in raw_sql.split(";"):
        lines = chunk.strip().splitlines()
        comments = []
        sql_lines = []

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("--"):
                clean_comment = stripped.lstrip("-").strip()
                if clean_comment and not set(clean_comment) == {"="}:
                    comments.append(clean_comment)
            elif stripped:
                sql_lines.append(line)

        sql_statement = "\n".join(sql_lines).strip()
        if sql_statement:
            title = " | ".join(comments) if comments else "Query Result"
            parsed.append((title, sql_statement))

    return parsed


def print_table(columns: list[str], rows: list[tuple]) -> None:
    """Pretty-print query results as an aligned table."""
    if not rows:
        print("(0 rows returned)\n")
        return

    widths = [len(col) for col in columns]
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(str(value)))

    header = " | ".join(col.ljust(widths[i]) for i, col in enumerate(columns))
    separator = "-+-".join("-" * widths[i] for i in range(len(columns)))

    print(header)
    print(separator)
    for row in rows:
        print(" | ".join(str(val).ljust(widths[i]) for i, val in enumerate(row)))
    print(f"({len(rows)} rows)\n")


def main() -> None:
    connection = None
    cursor = None

    try:
        config = load_db_config()
        print(f"Connecting to PostgreSQL database '{config['dbname']}'...")

        connection = psycopg2.connect(**config)
        cursor = connection.cursor()
        print("Connected successfully!\n")

        queries = parse_queries(QUERIES_PATH)
        for index, (title, sql) in enumerate(queries, start=1):
            print(f"=== Query {index}: {title} ===")
            cursor.execute(sql)

            if cursor.description:
                columns = [desc[0] for desc in cursor.description]
                rows = cursor.fetchall()
                print_table(columns, rows)
            else:
                print("Executed successfully.\n")

    except psycopg2.OperationalError as err:
        print(f"Database connection error: {err}")
    except psycopg2.Error as err:
        print(f"SQL execution error: {err}")
    except Exception as err:
        print(f"Error: {err}")
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and not connection.closed:
            connection.close()
            print("Database connection closed properly.")


if __name__ == "__main__":
    main()