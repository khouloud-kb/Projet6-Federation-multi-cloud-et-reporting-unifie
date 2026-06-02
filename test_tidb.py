import mysql.connector

try:
    conn = mysql.connector.connect(
        host="gateway01.eu-central-1.prod.aws.tidbcloud.com",
        port=4000,
        user="vrBub9oyhC1JqSU.root",
        password="QnDpP8aQnK1m4Gsz",
        database="test"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients_backup LIMIT 5")
    result = cursor.fetchall()
    print(f"SUCCESS: {len(result)} records found")
    for row in result:
        print(row)
    conn.close()
except Exception as e:
    print(f"ERROR: {e}")
