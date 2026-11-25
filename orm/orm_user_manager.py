
class Field:
    def __init__(self, field_type):
        self.field_type = field_type


class Model:
    @classmethod
    def get_fields(cls):
        return {
            name: field
            for name, field in vars(cls).items()
            if isinstance(field, Field)
        }

    @classmethod
    def get_table_name(cls):
        return cls.__name__.lower()

    @classmethod
    def create(cls, **kwargs):
        columns = ", ".join(kwargs.keys())
        values = ", ".join(repr(value) for value in kwargs.values())

        return (
            f"INSERT INTO {cls.get_table_name()} "
            f"({columns}) VALUES ({values});"
        )

    @classmethod
    def get(cls, **conditions):
        sql = f"SELECT * FROM {cls.get_table_name()}"

        if conditions:
            where = " AND ".join(
                f"{key} = {repr(value)}"
                for key, value in conditions.items()
            )
            sql += f" WHERE {where}"

        return sql + ";"

    @classmethod
    def update(cls, conditions=None, **kwargs):
        if not kwargs:
            raise ValueError("At least one field must be updated.")

        values = ", ".join(
            f"{key} = {repr(value)}"
            for key, value in kwargs.items()
        )

        sql = f"UPDATE {cls.get_table_name()} SET {values}"

        if conditions:
            where = " AND ".join(
                f"{key} = {repr(value)}"
                for key, value in conditions.items()
            )
            sql += f" WHERE {where}"

        return sql + ";"

    @classmethod
    def delete(cls, **conditions):
        sql = f"DELETE FROM {cls.get_table_name()}"

        if conditions:
            where = " AND ".join(
                f"{key} = {repr(value)}"
                for key, value in conditions.items()
            )
            sql += f" WHERE {where}"

        return sql + ";"


class User(Model):
    username = Field(str)
    age = Field(int)
    email = Field(str)


print(User.create(username="sajad", age=25, email="sajad@example.com"))

print(User.get(id=1))

print(User.update({"id": 1}, age=26, username="ali"))

print(User.delete(id=1))
