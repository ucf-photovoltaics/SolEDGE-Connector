"""
author: Albert
description:
Queries the PostgreSQL database for module metadata, stores results in an efficient data structure,
and interfaces with the NSF (OSN) storage system to retrieve the corresponding files for analysis.
"""
import psycopg2
from dotenv import dotenv_values
import os
#from nsf_operations import get_files, put_files

# load the dotenv
config = dotenv_values(".env") #Reads the .env files

class ModuleManager:
    def __init__(self,dbname:str):
        self.dbname = dbname
        self.user = config.get("USER")
        self.host = config.get("HOST")
        self.port = int(config.get("PORT"))
        self.password=config.get("PASSWORD")

        self.conn = None
        self.cur = None

        try:
            conn = psycopg2.connect(f"dbname={self.dbname} user={self.user} password={self.password} host={self.host} port={int(self.port)}")
            self.cur = conn.cursor()
            print("Connection Successful")
        except psycopg2.DatabaseError as e:
            raise e
    
    def query_modules(self, sql_query):
        try:
            self.cur.execute(sql_query)
            results = self.cur.fetchall() #Gets all rows based on the query
            return results
        except psycopg2.Error as e:
            raise e
    def close(self):
        if self.cur:
            self.cur.close()
        if self.conn:
            self.conn.close()
    
    

#### Testing
def main():
    module_access = ModuleManager(dbname="fsecdatabase")
    query = "SELECT * FROM instrument_data.el_metadata LIMIT 5" # Insuffient Permissions
    results = module_access.query_modules(query)
    for row in results:
        print(row)
    module_access.close()


if __name__ == "__main__":
    main()

"""
--Basic Plan
1. Establish a connection between postgres database ### Connction works
2. Process queries (refer to read_records_from files) ### In testing.
3. Return subset of data based on identifiers like (module_ids)### Need to add this feature
4. Store the recieved modules to look in an efficient data structure
5. Request the OSN database to return the requested moduele for analysis
"""