import sqlite3


def get_connection() -> tuple[sqlite3.Connection, sqlite3.Cursor]:
    """Open the restaurant database and return a connection and a cursor.

    Creates `restaurant.db` if it doesn't exist yet. The caller is
    responsible for committing and closing the connection.

    Returns:
        (con, cur): the open connection and a cursor on it.
    """

    con = sqlite3.connect("restaurant.db")
    cur = con.cursor()
    return con, cur


def initialize_db() -> None:
    """Create the database tables if they don't exist yet.

    Creates three tables:
        menu: one row per food or drink, with CHECK constraints on
            category, course, special_diet, gluten/lactose flags and availability.
        ingredients: unique ingredient names.
        food_ingredients: links foods to ingredients (many-to-many).

    Safe to run repeatedly, because of `IF NOT EXISTS`.
    """
    con, cur = get_connection()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS menu(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL, 
        price REAL NOT NULL, 
        category TEXT NOT NULL
            CHECK (category IN ('food', 'drinks')), 
        cuisine TEXT,
        course TEXT 
            CHECK (course IN ('appetizer', 'main', 'dessert')),
        
        special_diet TEXT
            CHECK (special_diet IN('vegan', 'vegeterian', 'keto', 'carnivore')),
        gluten_free INTEGER 
            CHECK  (gluten_free IN (0, 1)),
        lactose_free INTEGER
            CHECK (lactose_free IN (0, 1)),
        availability TEXT NOT NULL
            CHECK (availability IN ('high', 'low', 'unavailable'))
        )
        """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS ingredients(
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     name TEXT NOT NULL UNIQUE
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS food_ingredients(
    food_id INTEGER NOT NULL,
    ingredient_id INTEGER NOT NULL,

    PRIMARY KEY (food_id, ingredient_id),
    FOREIGN KEY (food_id) REFERENCES menu(id),
    FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
    
    )
    


    """)

    #category will be broken into more categories for foods and drinks not right now -> pending
    #ingredients instead of text will be a foreign key of a sub table  that goes to another table with all the ingredients -> done
    #every food will have an ingredients table for itself -> done

    con.commit()
    con.close()