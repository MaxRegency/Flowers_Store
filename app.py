from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect(os.path.join(os.getcwd(), 'flowers_store.db'))
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    flowers = conn.execute('SELECT f.*, c.name as category_name FROM Flowers f JOIN Categories c ON f.category_id = c.id').fetchall()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', page='home', flowers=flowers, categories=categories)

@app.route('/add_flower', methods=['GET', 'POST'])
def add_flower():
    if request.method == 'POST':
        name = request.form['name']
        category_id = request.form['category_id']
        price = request.form['price']
        stock = request.form['stock']
        description = request.form.get('description', '')
        conn = get_db_connection()
        conn.execute('INSERT INTO Flowers (name, category_id, price, stock, description) VALUES (?, ?, ?, ?, ?)',
                     (name, category_id, price, stock, description))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', page='add_flower', categories=categories)

@app.route('/edit_flower/<int:id>', methods=['GET', 'POST'])
def edit_flower(id):
    conn = get_db_connection()
    flower = conn.execute('SELECT * FROM Flowers WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        category_id = request.form['category_id']
        price = request.form['price']
        stock = request.form['stock']
        description = request.form.get('description', '')
        conn.execute('UPDATE Flowers SET name = ?, category_id = ?, price = ?, stock = ?, description = ? WHERE id = ?',
                     (name, category_id, price, stock, description, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', page='edit_flower', flower=flower, categories=categories)

@app.route('/delete_flower/<int:id>')
def delete_flower(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Flowers WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/categories')
def categories():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', page='categories', categories=categories)

@app.route('/add_category', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form.get('description', '')
        conn = get_db_connection()
        conn.execute('INSERT INTO Categories (name, description) VALUES (?, ?)', (name, description))
        conn.commit()
        conn.close()
        return redirect(url_for('categories'))
    return render_template('index.html', page='add_category')

@app.route('/edit_category/<int:id>', methods=['GET', 'POST'])
def edit_category(id):
    conn = get_db_connection()
    category = conn.execute('SELECT * FROM Categories WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        description = request.form.get('description', '')
        conn.execute('UPDATE Categories SET name = ?, description = ? WHERE id = ?',
                     (name, description, id))
        conn.commit()
        conn.close()
        return redirect(url_for('categories'))
    conn.close()
    return render_template('index.html', page='edit_category', category=category)

@app.route('/delete_category/<int:id>')
def delete_category(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Categories WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('categories'))

if __name__ == '__main__':
    app.run(debug=True)