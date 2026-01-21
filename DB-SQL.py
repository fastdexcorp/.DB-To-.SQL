import sqlite3
import os
import re

def sanitize_filename(name):
    return re.sub(r'[<>:"/\\|?*]', '_', name.strip())

def export_db_to_sql(db_path, output_sql_path):
    try:
        with sqlite3.connect(db_path) as conn:
            tables_exported = 0
            with open(output_sql_path, 'w', encoding='utf-8') as sql_file:
                for line in conn.iterdump():
                    sql_file.write(f'{line}\n')
                    if line.upper().startswith('CREATE TABLE'):
                        tables_exported += 1
        print(f"Database exported successfully to '{output_sql_path}' with {tables_exported} tables.")
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

db_name = sanitize_filename(input("Enter the .db file name (without extension): "))
output_sql_name = sanitize_filename(input("Enter the output .sql file name (without extension): "))

db_path = db_name if os.path.isabs(db_name) else os.path.join(os.getcwd(), db_name + '.db')
output_sql_path = output_sql_name if os.path.isabs(output_sql_name) else os.path.join(os.getcwd(), output_sql_name + '.sql')

if not os.path.isfile(db_path):
    print(f"Error: The database file '{db_path}' does not exist.")
else:
    if os.path.isfile(output_sql_path):
        overwrite = input(f"The file '{output_sql_path}' already exists. Overwrite? (y/n): ").strip().lower()
        if overwrite != 'y':
            print("Export cancelled.")
        else:
            export_db_to_sql(db_path, output_sql_path)
    else:
        export_db_to_sql(db_path, output_sql_path)
