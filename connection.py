import sqlite3

def connect():
    con = sqlite3.connect("movieDb.sqlite3",check_same_thread=False)
    cur = con.cursor()
    
    return(con,cur)

