from flask import Flask, jsonify, request
from todos import Todos

app = Flask(__name__)
todos = Todos() # Instancia de clase Todos

@app.route('/')
def main():
    return jsonify({ "mensaje": "API con Flask" }), 200

@app.route('/api/todos', methods=['GET'])
def obtener_todos():
    tareas = todos.obtener_tareas()
    return jsonify({ "tareas": tareas })

@app.route('/api/todos', methods=['POST'])
def insertar_tarea():
    tarea = request.get_json() # obtenemos la tarea
    response = todos.insertar_tarea(tarea) # guardamos la tarea en todos
    return jsonify(response)
    

if __name__ == '__main__':
    app.run(debug=True)