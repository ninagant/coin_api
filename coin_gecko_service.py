import os
import psycopg2
from dotenv import load_dotenv


class service_layer():
    def __init__(self):
        load_dotenv()
        self.conn = None
        self.cur = None

    def get_all_elements(self):
        try:
            self.conn = psycopg2.connect(
                host=os.getenv("DB_HOSTNAME"),
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USERNAME"),
                password=os.getenv("DB_PASSWORD"),
                port=int(os.getenv("DB_PORT"))
            )
            self.cur = self.conn.cursor()
            self.cur.execute("SELECT * FROM coin_data;")
            rows = self.cur.fetchall()
            return rows
        except Exception as e:
            print(f"The error '{e}' occurred")
        finally:
            if self.cur is not None:
                self.cur.close()
            if self.conn is not None:
                self.conn.close()
    
    def get_price_by_name(self, element_name):
        try:
            self.conn = psycopg2.connect(
                host=os.getenv("DB_HOSTNAME"),
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USERNAME"),
                password=os.getenv("DB_PASSWORD"),
                port=int(os.getenv("DB_PORT"))
            )
            self.cur = self.conn.cursor()
            element_name = element_name.lower()
            self.cur.execute("SELECT name, symbol, price FROM coin_data WHERE name = %s;", (element_name,))
            row = self.cur.fetchone()
            if row is None:
                element_name = element_name.upper()
                self.cur.execute("SELECT name, symbol, price FROM coin_data WHERE symbol = %s;", (element_name,))
                row = self.cur.fetchone()
            if row:
                return row
            else:
                print("No cryptocurrency found with that name or symbol.")
                return None
        except Exception as e:
            print(f"The error '{e}' occurred")
        finally:
            if self.cur is not None:
                self.cur.close()
            if self.conn is not None:
                self.conn.close()

if __name__ == "__main__":
    service = service_layer()
    print(service.get_all_elements())
    