class Student:
    def __init__(self):
        self.query = ""

    def all(self):
        self.query += "ALL|"

    def filter(self):
        self.query += "FILTER|"

    def log_query(self):
        print(self.query)

    def excute_on_db(self):
        print(self.query, "Is executed.")

    def __getitem__(self, key):
        self.query += f"LIMIT[{key.start}:{key.stop}]"

    def __iter__(self):
        self.excute_on_db()
        return iter([0, 1, 2])
