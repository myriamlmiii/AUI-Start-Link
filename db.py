"""Optional database connectivity check, independent of the web app."""
import os


def main():
    import psycopg2

    dsn = os.environ.get("DATABASE_URL")
    if not dsn:
        raise SystemExit("Set DATABASE_URL in your local environment.")
    try:
        connection = psycopg2.connect(dsn, connect_timeout=5, sslmode="require")
    except psycopg2.Error:
        raise SystemExit("Connection failed. Check your local configuration.") from None
    connection.close()
    print("Connection successful")


if __name__ == "__main__":
    main()
