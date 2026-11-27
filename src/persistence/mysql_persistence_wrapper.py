from mysql.connector.pooling import MySQLConnectionPool

class MySQLPersistenceWrapper:
    def __init__(self, config):
        self.config = config
    