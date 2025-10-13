import psycopg2

# Connection parameters
params = {
    "database": "postgres",
    "user": "postgres.jleuwlzwsljgjpnjxqsy",
    "password": "fumertue123@",
    "host": "aws-0-us-west-1.pooler.supabase.com",
    "port": "5432"
}

# Establishing the connection
conn = psycopg2.connect(**params)
cursor = conn.cursor()

# Example query
cursor.execute("SELECT version();")
record = cursor.fetchone()
print("You are connected to - ", record)

# Closing the connection
cursor.close()
conn.close()
