class Todos:
    def __init__(self):
        self.todos = [
            { "id": 1, "label": "Aprender Python", "done": False }
        ]
        
    def insertar_tarea(self, task):
        self.todos.append(task)
        return { "mensaje": "Tarea Insertada" }
    
    def obtener_tareas(self):
        return self.todos