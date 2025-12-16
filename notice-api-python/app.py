from flask import Flask, request, jsonify

app = Flask(__name__)

notes = {}

@app.route('/api/notes', methods=['POST'])
def create_note():
    data = request.get_json()
    note_id = data.get('id')
    new_note = {
        "id": note_id, 
        "content": data.get('content'),
        "color": data.get('color')
    }

    notes[note_id] = new_note
    return jsonify(new_note), 201

@app.route('/api/notes', methods=['GET'])
def get_all_notes():
    return jsonify(notes), 200

@app.route('/api/notes/<string:id>', methods=['GET'])
def get_note_by_id(id): 
    note = notes.get(id)
    if note is None:
        return jsonify({"Error": "note not found"}), 404
    return jsonify(note), 200

@app.route('/api/notes/<string:id>', methods=['DELETE'])
def delete_note(id):
    if id not in notes:
        return jsonify({"Error": "note not found"}), 404
    del notes[id]
    return jsonify({"Message": "note deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)


