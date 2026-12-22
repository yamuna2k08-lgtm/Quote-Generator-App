from flask import Flask, render_template, request, redirect, url_for
import sqlite3, requests

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS quotes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, quote TEXT UNIQUE, author TEXT)''')
    conn.commit()
    conn.close()

init_db()

def get_history():
    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()
    c.execute('SELECT quote, author FROM quotes ORDER BY id DESC LIMIT 10')
    rows = c.fetchall()
    conn.close()
    return rows

@app.route('/')
def index():
    return render_template('index.html', quote=None, history=get_history(), error=None)

@app.route('/new', methods=['POST'])
def new_quote():
    try:
        res = requests.get('https://dummyjson.com/quotes/random', timeout=5)
        res.raise_for_status()
        data = res.json()
        q = data['quote']
        a = data['author']
        conn = sqlite3.connect('quotes.db')
        c = conn.cursor()
        c.execute('INSERT OR IGNORE INTO quotes (quote, author) VALUES (?, ?)', (q, a))
        conn.commit()
        conn.close()
        return render_template('index.html', quote=(q, a), history=get_history(), error=None)
    except Exception as e:
        return render_template('index.html', quote=None, history=get_history(), error="API la irunthu quote edukka mudiyala. Konjam neram kalichu try pannu.")

if __name__ == '__main__':
    app.run(debug=True)
