import sqlite3
from pathlib import Path

class easytable:
    def __init__(self,db_name,table_name : str,**columns) -> None:
        self.db_name = db_name
        self.table_name = table_name
        self.columns = columns
        #tratamento do input do dicionário para comando sql
        sql_list = [' '.join([key,value.upper()]) for key,value in columns.items()]
        sql = ", ".join(sql_list)
        
        
        ROOT_DIR = Path(__file__).parent
        DB_NAME = self.db_name+'.sqlite3'
        DB_FILE = ROOT_DIR / DB_NAME

        self.con = sqlite3.connect(DB_FILE)
        self.cursor = self.con.cursor()
        
        self.cursor.execute(f'DROP TABLE IF EXISTS {self.table_name}')
        
        
        self.cursor.execute(
        f'CREATE TABLE IF NOT EXISTS {self.table_name}'
        '('
        'id INTEGER PRIMARY KEY AUTOINCREMENT,'
        f'{sql}'
        ')'
        )

    def insert(self,*values):

        sql = (
            f'INSERT INTO {self.table_name}'
            f'(id, {", ".join(self.columns)})'
            'VALUES'
            f'(NULL, :{", :".join(self.columns)})'
        )
        self.cursor.execute(sql,dict(zip(self.columns,values)))

    def delete(self,*flags):    
        where = f'WHERE {flags[0]} ="{flags[1]}"'
        sql = (
            f'DELETE FROM {self.table_name} {where}'
        )
        self.cursor.execute(sql)
        
    def deleteALL(self):
        self.cursor.execute(f'DELETE FROM {self.table_name}')
    
    def update(self,*where,**set):
        set_key = list(set)[0]
        set_value = list(set.values())[0]
        
        sql = (
            f'UPDATE {self.table_name} '
            f'SET {set_key} = "{set_value}" '#mútiplos valores (nome=x, idade igual a 20)
            f'WHERE {where[0]} = {where[1]}'
        )
        self.cursor.execute(sql)
        
    def deleteTABLE(self):
        self.cursor.execute(f'DROP TABLE IF EXISTS {self.table_name}')
        
    def read(self, *col, **flags):
        join = ''
        groupby = ''
        having = ''
        orderby = '' #será desenvolvido quando eu aprender sobre isso
        col = ", ".join(col) if col else '*'
        limit = (f'LIMIT {flags.get("limit")}') if flags.get('limit') else ''
        where = (f'WHERE {flags.get("where")}') if flags.get('where') else ''
        
        
        query = (f'SELECT {col} FROM {self.table_name} '
                 f'{join} '
                 f'{where} '
                 f'{groupby} '
                 f'{having} '
                 f'{orderby} '
                 f'{limit}')
        
        self.cursor.execute(query)
        row = self.cursor.fetchall()
        return row
        #self.cursor.execute(f'PRAGMA table_info({self.table_name})') >>mostrar colunas
        #print(self.cursor.fetchall())
        
    def doit(self):
        self.con.commit() 
        self.cursor.close()
        self.con.close()