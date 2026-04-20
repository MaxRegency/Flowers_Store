import sqlite3

# Connect to SQLite database (creates if doesn't exist)
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table (sub table)
cursor.execute('''
CREATE TABLE IF NOT EXISTS Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT
)
''')

# Create Flowers table (main table) with FK to Categories
cursor.execute('''
CREATE TABLE IF NOT EXISTS Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL,
    description TEXT,
    FOREIGN KEY (category_id) REFERENCES Categories (id)
)
''')

# Insert mock data into Categories (3-5 items)
categories_data = [
    ('Roses', 'Beautiful red and pink roses'),
    ('Tulips', 'Colorful spring flowers'),
    ('Lilies', 'Elegant white and yellow lilies'),
    ('Sunflowers', 'Bright and cheerful sunflowers'),
    ('Orchids', 'Exotic tropical flowers')
]

cursor.executemany('INSERT INTO Categories (name, description) VALUES (?, ?)', categories_data)

# Insert mock data into Flowers (3-5 items per category, but since FK, link to categories)
flowers_data = [
    ('Red Rose', 1, 15.99, 50, 'Classic red rose, symbol of love'),
    ('Pink Rose', 1, 12.99, 40, 'Soft pink rose for romance'),
    ('Yellow Tulip', 2, 8.99, 30, 'Bright yellow tulip'),
    ('Purple Tulip', 2, 9.99, 25, 'Royal purple tulip'),
    ('White Lily', 3, 20.99, 20, 'Pure white lily'),
    ('Yellow Lily', 3, 18.99, 15, 'Sunny yellow lily'),
    ('Giant Sunflower', 4, 25.99, 10, 'Large sunflower'),
    ('Mini Sunflower', 4, 14.99, 35, 'Smaller variety'),
    ('Phalaenopsis Orchid', 5, 35.99, 8, 'Popular white orchid'),
    ('Dendrobium Orchid', 5, 40.99, 5, 'Colorful dendrobium')
]

cursor.executemany('INSERT INTO Flowers (name, category_id, price, stock, description) VALUES (?, ?, ?, ?, ?)', flowers_data)

# Commit changes and close
conn.commit()
conn.close()

print("Database 'flowers_store.db' created successfully with tables and mock data.")