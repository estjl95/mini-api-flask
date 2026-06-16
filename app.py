from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de dados simples em memória
items = []

@app.get("/items")
def get_items():
    return jsonify(items)

@app.post("/items")
def add_item():
    data = request.json
    items.append(data)
    return jsonify({"message": "Item adicionado", "item": data})

@app.put("/items/<int:index>")
def update_item(index):
    if index >= len(items):
        return jsonify({"error": "Item não encontrado"}), 404
    items[index] = request.json
    return jsonify({"message": "Item atualizado", "item": items[index]})

@app.delete("/items/<int:index>")
def delete_item(index):
    if index >= len(items):
        return jsonify({"error": "Item não encontrado"}), 404
    removed = items.pop(index)
    return jsonify({"message": "Item removido", "item": removed})

if __name__ == "__main__":
    app.run(debug=True)
