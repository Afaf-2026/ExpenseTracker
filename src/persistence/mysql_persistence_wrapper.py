from mysql.connector.pooling import MySQLConnectionPool

class MySQLPersistenceWrapper:
    def __init__(self, config):
        self.config = config
        connection_config = config["db"]["connection"] 
        pool_config = config["db"]["pool"]

        self.pool = MySQLConnectionPool(
            **connection_config,
            **pool_config
        )

    def get_connection(self):
        return self.pool.get_connection()    