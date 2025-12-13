from flask import Flask, render_template, request, session, redirect, url_for
from flask_socketio import SocketIO, join_room, leave_room
import database

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")
app.config["SECRET_KEY"] = "xcvdkfnkjikjpserr"


@app.route("/", methods=["POST", "GET"])
def home():
    session.clear()
    if request.method == "POST":
        name = request.form.get("name")
        room = request.form.get("room")
        btn = request.form.get("btn", False)

        if btn != False and not name:
            return render_template("home.html", error="Please enter your name!", name=name, room=room)
        if btn != False and not room:
            return render_template("home.html", error="Please enter room!", name=name, room=room)
        
        session["name"] = name
        session["room"] = room

        database.insert_user(name, room)
        database.get_user()
        return redirect(url_for("chat"))
    
    return render_template("home.html")

@app.route("/chat")
def chat():
    name = session.get("name")
    room = session.get("room")

    if not name or not room:
        return redirect(url_for('home'))

    return render_template("chat.html", name=name, room=room)

@socketio.on("join_room")
def handle_join_room(data):
    app.logger.info(f"{data['name']} has joined room: {data['room']}")
    join_room(data['room'])

    socketio.emit("join_room_announcement", data, to=data['room'])

@socketio.on("send_message")
def handle_send_message(data):
    app.logger.info(f"{data['name']} has sent a message to the room {data['room']} : {data['message']}")
    socketio.emit('receive_message', data, to=data['room'])


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)