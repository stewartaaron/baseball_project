from sqlalchemy import create_engine, text, inspect


engine = create_engine('postgresql://postgres:12345@localhost:5432/baseball')

try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        print(result.fetchone())
except Exception as e:
    print("Connection failed:", e)

inspector = inspect(engine)
tables = inspector.get_table_names()
print("Tables in the database:", tables)