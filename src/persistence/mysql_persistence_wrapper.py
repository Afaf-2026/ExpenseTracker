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

    def add_category(self, name):
        connection = self.get-connection()
        cursor = connection.cursor()

        sql = "INSERT INTO categories (name) VALUES (%s)"
        cursor.execute(sql, (name,))
        

        connection.commit()
        cursor.close()
        connection.close()

    def get_category_id(self, name):
        connection = self.get_connection() 
        cursor = connection.cursor() 

        cursor.execute(
            "SELECT id FROM categories WHERE name = %s",
            (name,)
        )
        result = cursor.fetchone () 

        cursor.close() 
        connection.close()

        return result[0] if result else None 
 
    def add_expense(self, date, amount, category_id, description):
        connection = self.get_connection()   
        cursor = connection.cursor() 

        sql = """
        INSERT INTO expenses (date, amount, category_id, description)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql, (date, amount, category_id, description))

        connection.commit()
        cursor.close()
        connection.close()
        
