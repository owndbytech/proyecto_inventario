from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'clave_secreta_123'

def conectar_db():
    conexion = sqlite3.connect('inventario.db')
    conexion.row_factory = sqlite3.Row
    return conexion

def crear_tablas():
    conexion = conectar_db()
    conexion.execute('''
        CREATE TABLE IF NOT EXISTS piezas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            codigo TEXT NOT NULL,
            precio REAL NOT NULL,
            cantidad INTEGER NOT NULL
        )
    ''')
    conexion.commit()
    conexion.close()

@app.route('/')
def index():
    if 'usuario' in session:
        return redirect(url_for('inventario'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']
        
        if usuario == 'admin' and password == '1234':
            session['usuario'] = usuario
            return redirect(url_for('inventario'))
        else:
            error = 'Credenciales invalidas'
            
    return render_template('login.html', error=error)

@app.route('/inventario', methods=['GET', 'POST'])
def inventario():
    if 'usuario' not in session:
        return redirect(url_for('login'))
        
    conexion = conectar_db()
    
    if request.method == 'POST':
        nombre = request.form['nombre']
        codigo = request.form['codigo']
        precio = request.form['precio']
        cantidad = request.form['cantidad']
        
        conexion.execute('INSERT INTO piezas (nombre, codigo, precio, cantidad) VALUES (?, ?, ?, ?)',
                         (nombre, codigo, precio, cantidad))
        conexion.commit()
        return redirect(url_for('inventario'))
        
    piezas = conexion.execute('SELECT * FROM piezas').fetchall()
    conexion.close()
    
    return render_template('inventario.html', piezas=piezas)

@app.route('/logout')
def logout():
    session.pop('usuario', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    crear_tablas()
    app.run(debug=True)