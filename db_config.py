import certifi
import mysql.connector

def get_database_connection():
    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        port=4000,
        user="2VtztP4u7dt4kK3.root",
        password="tXy8j7QQF2K1ArUU",
        database="student_task_manager",
        
    )
    return connection
