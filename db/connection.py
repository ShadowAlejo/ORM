import mariadb

class DBConnection:
    HOST = "127.0.0.1"
    PORT = 3306
    USER = "root"
    PASSWORD = ""
    DATABASE = "miniorm_db"

    @classmethod
    def get_connection(cls, autocommit: bool = False):
        return mariadb.connect(
            host=cls.HOST,
            port=cls.PORT,
            user=cls.USER,
            password=cls.PASSWORD,
            database=cls.DATABASE,
            autocommit=autocommit
        )
