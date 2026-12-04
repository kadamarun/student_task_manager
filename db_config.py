import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tldbcloud.com",
        user = "2VtztP4u7dt4kK3.root",
        password = "YilhLd3h0Lbu1wEi",
        database = "sys"
    )
    return connection


