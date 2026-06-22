from flask import Flask, render_template, redirect, request, url_for
import psycopg2
import os
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)
def get_db():
    conn = psycopg2.connect(
        dbname=os.environ.get("DB_NAME", "nairadb"),
        user=os.environ.get("DB_USER", "nairauser"),
        password=os.environ.get("DB_PASS", "nairapass"),
        host=os.environ.get("DB_HOST", "db")
    )
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS rates (
        id SERIAL PRIMARY KEY,
        currency VARCHAR(10) NOT NULL,
        rate NUMERIC NOT NULL,
        date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

@app.route('/')
def home():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM rates ORDER BY date_added DESC")
    rates = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('index.html', rates=rates)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        currency = request.form['currency']
        rate = request.form['rate']

        conn = get_db()
        cur = conn.cursor()
        cur.execute( "INSERT INTO rates (currency, rate) VALUES (%s, %s)", ( currency, rate)
        )

        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('home'))

    return render_template('add.html')

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute( "DELETE FROM rates WHERE id = %s", (id,) 
    )
    conn.commit()
    cur.close()
    conn.close() 
    return redirect(url_for('home'))

if os.environ.get('FLASK_SKIP_INIT') !='1':
    init_db()

if __name__ == '__main__':
    app.run(host='0.0.0.0' , port=5000, debug=False)
