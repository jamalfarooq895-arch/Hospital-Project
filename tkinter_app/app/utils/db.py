import pyodbc

class DBConnection:
    """
    Singleton class to manage SQL Server database connection via pyodbc.
    """
    _instance = None
    _connection = None

    # Default connection settings for local development with SQL Server
    _server = r"DESKTOP-FIK5SPH" # Default local instance, adjust if needed
    _database = "hospital_db"
    # Using Windows Authentication (Trusted_Connection) by default
    _driver = "{ODBC Driver 17 for SQL Server}"

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DBConnection, cls).__new__(cls)
        return cls._instance

    @classmethod
    def get_connection(cls):
        """
        Returns the active SQL Server connection, reconnecting if necessary.
        """
        try:
            # Check if connection is still alive by executing a simple query
            if cls._connection:
                cls._connection.cursor().execute("SELECT 1").fetchall()
        except Exception:
            cls._connection = None

        if cls._connection is None:
            try:
                conn_str = (
                    f"DRIVER={cls._driver};"
                    f"SERVER={cls._server};"
                    f"DATABASE={cls._database};"
                    "Trusted_Connection=yes;"
                )
                cls._connection = pyodbc.connect(conn_str)
            except pyodbc.Error as e:
                print(f"Error connecting to SQL Server: {e}")
                return None
        return cls._connection

    @classmethod
    def _to_dict(cls, cursor, row):
        """Converts a pyodbc row into a dictionary using cursor.description"""
        if not row:
            return None
        columns = [column[0] for column in cursor.description]
        return dict(zip(columns, row))

    @classmethod
    def execute_query(cls, query, params=None):
        """
        Executes an INSERT, UPDATE, or DELETE query.
        Returns the last row id if it was an insert with OUTPUT inserted.id, True on success, False on failure.
        """
        conn = cls.get_connection()
        if not conn:
            return False
        
        try:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            
            # Since pyodbc doesn't have lastrowid, if we want the inserted ID, 
            # we should modify our queries to use 'OUTPUT INSERTED.id' and fetch it.
            # But to keep it simple across all queries:
            try:
                row = cursor.fetchone()
                last_id = row[0] if row else True
            except pyodbc.ProgrammingError:
                # No results to fetch (e.g., standard UPDATE/DELETE)
                last_id = True
                
            conn.commit()
            cursor.close()
            return last_id
        except pyodbc.Error as e:
            print(f"Error executing query: {e}")
            conn.rollback()
            return False

    @classmethod
    def fetch_all(cls, query, params=None):
        """
        Executes a SELECT query and returns all fetched rows as dictionaries.
        """
        conn = cls.get_connection()
        if not conn:
            return []
            
        try:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            rows = cursor.fetchall()
            results = [cls._to_dict(cursor, row) for row in rows]
            cursor.close()
            return results
        except pyodbc.Error as e:
            print(f"Error fetching all: {e}")
            return []

    @classmethod
    def fetch_one(cls, query, params=None):
        """
        Executes a SELECT query and returns a single row as a dictionary.
        """
        conn = cls.get_connection()
        if not conn:
            return None
            
        try:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            row = cursor.fetchone()
            result = cls._to_dict(cursor, row)
            cursor.close()
            return result
        except pyodbc.Error as e:
            print(f"Error fetching one: {e}")
            return None
