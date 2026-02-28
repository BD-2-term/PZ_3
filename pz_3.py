import mysql.connector
import pandas as pd

config_connection = mysql.connector.connect(
    host="srv221-h-st.jino.ru",
    database="j30084097_137",
    user="j30084097_137",
    password="Gruppa137")


class MySQL_Assistant():
    def __init__(self, table_name):
        self.connection = mysql.connector.connect(
            host="srv221-h-st.jino.ru",
            database="j30084097_137",
            user="j30084097_137",
            password="Gruppa137")
        self.cursor = self.connection.cursor(dictionary=True)
        self.table_name = table_name

    def connect(self):
        if self.connection.is_connected():
            print("Успешное подключение к MySQL")
        else:
            print("Ошибка подключения к MySQL")

    def create(self, data):
        query = f"CREATE TABLE {self.table_name}(id INT AUTO_INCREMENT PRIMARY KEY"
        for param, type in data.items():
            query += f", {param} {type}"
        query += ');'
        print(query)
        self.cursor.execute(query)
        self.connection.commit()

    def insert(self, data):
        params = ", ".join(data.keys())
        values = ", ".join(["%s"] * len(data))
        query = f"INSERT INTO {self.table_name} ({params}) VALUES ({values})"
        print(query)
        self.cursor.execute(query, tuple(data.values()))
        self.connection.commit()

    def update(self, id, column, new_text):
        query = f"UPDATE {self.table_name} SET {column} = '{new_text}' WHERE id = {id};"
        print(query)
        self.cursor.execute(query)
        self.connection.commit()

    def select_all(self):
        self.cursor.execute(f"SELECT * FROM {self.table_name};")
        df = self.cursor.fetchall()
        return pd.DataFrame(df)


table = MySQL_Assistant("online_market")
#table.connect()

#table.create({'name' : 'VARCHAR(255)', 'surename' : 'VARCHAR(255)', 'age' : 'INT(6)'})

#table.insert({'name': 'max', 'surename' : 'Brobn', 'age': 22})
#table.insert({'name': 'Alex', 'surename' : 'Rich', 'age': 26})
#table.insert({'name': 'Abu', 'surename' : 'Abdula', 'age': 45})

#table.update(1, 'name', 'Max')

print(table.select_all())