from connection import connect
import json

def insert_movie(movie_name:str,genre:str,duration:str)->str:
    '''function used for inserting movie details'''
    (con,cur)=connect()
    cur.execute('''
                insert into movie(movie_name,genre,duration)values(?,?,?)
                ''',(movie_name,genre,duration))
    
    con.commit()
    row = cur.rowcount
    cur.close()
    con.close()
    if row > 0:
        return "Data Inserted"
    else:
        return "Failed!"

def insert_hall(movie_id:int)->str:
    """Create a hall associated with an existing movie."""
    (con,cur)=connect()
    cur.execute('''
                insert into hall(movie_id)values(?)
                ''',(movie_id,))
    
    con.commit()
    row = cur.rowcount
    cur.close()
    con.close()
    if row > 0:
        return "Data Inserted"
    else:
        return "Failed!"
    
def insert_multiplex(movie_id:int,hall_id:int):
    """Associate a movie and hall with a multiplex."""
    (con,cur)=connect()
    cur.execute('''
                insert into multiplex(movie_id,hall_id)values(?,?)
                ''',(movie_id,hall_id))
    con.commit()
    row = cur.rowcount
    cur.close()
    con.close()
    if row > 0:
        return "Data Inserted"
    else:
        return "Failed!"
    
    
# def show_movies(multiplex_id:int,hall_id:int):
#     """Retrieve movie details for a given multiplex and hall."""
#     try:
#         (con,cur)=connect()
#         cur.execute('''
#                     select m.movie_id ,m.movie_name,m.genre,m.duration,h.hall_id,x.multiplex_id from movie m
#                     join hall h
#                     on m.movie_id = h.movie_id
#                     join multiplex x
#                     on m.movie_id = x.movie_id
#                     and h.hall_id = x.hall_id
#                     where x.multiplex_id=?
#                     and h.hall_id=?
#                     ''',(multiplex_id,hall_id))
#         rows = cur.fetchall()
    
#         for row in rows:
#                 result = json.dumps({
#                     "movie_id":row[0],
#                     "movie_name":row[1],
#                     "genre":row[2],
#                     "duration":row[3],
#                     "hall_id":row[4],
#                     "multiplex_id":row[5],
#                 })
#                 return result
#     except Exception as ex:
#         return ex
#     finally:
#         cur.close()
#         con.close()

def show_movies(multiplex_id: int, hall_id: int) -> str:
    """
    Retrieve movies for a specific multiplex and hall.

    Required arguments:
    - multiplex_id: ID of the multiplex.
    - hall_id: ID of the hall.

    Use this tool when the user asks to show movies
    for a particular multiplex and hall.
    """

    con, cur = connect()

    try:
        cur.execute("""
            SELECT
                m.movie_id,
                m.movie_name,
                m.genre,
                m.duration,
                h.hall_id,
                x.multiplex_id
            FROM movie m
            JOIN hall h
                ON m.movie_id = h.movie_id
            JOIN multiplex x
                ON m.movie_id = x.movie_id
                AND h.hall_id = x.hall_id
            WHERE x.multiplex_id = ?
            AND h.hall_id = ?
        """, (multiplex_id, hall_id))

        rows = cur.fetchall()

        if not rows:
            return "No movies found!"

        result = [
            {
                "movie_id": row[0],
                "movie_name": row[1],
                "genre": row[2],
                "duration": row[3],
                "hall_id": row[4],
                "multiplex_id": row[5]
            }
            for row in rows
        ]

        return json.dumps(result,indent=4)

    except Exception as ex:
        return str(ex)

    finally:
        cur.close()
        con.close()


  


if __name__ == "__main__":
    print("TEST 1")
    print(show_movies(1, 1))

    print("TEST 2")
    print(show_movies(2, 3))

    print("TEST 3")
    print(show_movies(8, 10))