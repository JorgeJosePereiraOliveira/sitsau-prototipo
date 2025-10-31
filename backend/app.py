from flask import Flask, request, jsonify
import sqlite3
import json

app = Flask(__name__)
DATABASE = 'sitsau_users.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_completo TEXT NOT NULL,
            cpf TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            cargo_sus TEXT NOT NULL,
            funcionalidades TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/registrar', methods=['POST'])
def registrar_usuario():
    data = request.get_json()
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO usuarios (nome_completo, cpf, senha, cargo_sus, funcionalidades)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            data['nome_completo'],
            data['cpf'],
            data['senha'],
            data['cargo_sus'],
            json.dumps(data['funcionalidades'])
        ))
        conn.commit()
        conn.close()
        return jsonify({'mensagem': 'Usuário registrado com sucesso!'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'erro': 'CPF já registrado.'}), 409

@app.route('/login', methods=['POST'])
def login_usuario():
    data = request.get_json()
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT nome_completo, funcionalidades FROM usuarios WHERE cpf=? AND senha=?',
                   (data['cpf'], data['senha']))
    resultado = cursor.fetchone()
    conn.close()
    if resultado:
        nome, funcionalidades_json = resultado
        funcionalidades = json.loads(funcionalidades_json)
        return jsonify({
            'nome': nome,
            'primeira_funcionalidade': funcionalidades[0],
            'todas_funcionalidades': funcionalidades
        }), 200
    else:
        return jsonify({'erro': 'CPF ou senha inválidos.'}), 401

if __name__ == '__main__':
    app.run(debug=True)
