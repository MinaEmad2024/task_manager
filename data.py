import sqlite3


sql_statements = [ 
    """CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY, 
            name text NOT NULL
        );""",

    """CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY, 
            task_name TEXT NOT NULL, 
            duration TEXT NOT NULL, 
            outcome TEXT NOT NULL, 
            location TEXT , 
            category_id INT NOT NULL, 
            end_date DATE , 
            FOREIGN KEY (category_id) REFERENCES categories (id)
        );"""
]

# create a database connection
try:
    with sqlite3.connect('HITS.db') as conn:
        # create a cursor
        cursor = conn.cursor()

        # execute statements
        for statement in sql_statements:
            cursor.execute(statement)

        # commit the changes
        conn.commit()

        print("Tables created successfully.")
except sqlite3.OperationalError as e:
    print("Failed to create tables:", e)


# class Categories_data:

#     def __init__(self,conn, category):
#         self.conn = conn
#         self.category = category
#         self.add_category(self.category)

#     def add_category(self):
#         cursor.execute("INSERT INTO categories (name) values (?)", self.category)
#         conn.commit()

#     def delete_category(self):
#         pass

#     def fetch_all_categories(self):
#         pass

# cat = Categories_data()

# cat.add_category(conn, family )

