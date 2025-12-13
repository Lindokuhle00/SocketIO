// My DOM Variables
const messageDiv = document.getElementById("messages");
const messageForm = document.getElementById("message-form"); 
let messageInput = document.getElementById("message-input");
let time = new Date();
let hours = time.getHours();
let minutes = time.getMinutes();

// ngrok http 5000    ---running an ngrok server
let socketio = io("https://nonadapting-larhonda-criminologically.ngrok-free.dev");

console.log(name)

socketio.on("connect", () => {
    socketio.emit("join_room", {
        name: name,
        room: room
    })
});

socketio.on('join_room_announcement', (data) => {
    console.log(data)
    const newNodeNotify = document.createElement("div");
    if (data.name === name) {
        newNodeNotify.classList.add("notification-my-message");
    } else {
        newNodeNotify.classList.add("notification-foreign-message");
    }
    newNodeNotify.innerHTML = `${data.name} has joined the room.`
    messageDiv.appendChild(newNodeNotify);
});

messageForm.addEventListener("submit", (e) => {
    e.preventDefault();
    let msg = messageInput.value;

    if (msg != "") {
        socketio.emit("send_message", {
            name: name,
            room : room,
            message: msg
        })
    }

    messageInput.value = "";
});


socketio.on('receive_message', (data) => {
    console.log(data)
    const newNodeMessage = document.createElement("div");
    if (data.name === name) {
        newNodeMessage.classList.add("speech-my-message-bubble");
    } else {
        newNodeMessage.classList.add("speech-foreign-message-bubble");
    }
    newNodeMessage.innerHTML = `<i>${data.name}</i>:&nbsp
                                ${data.message}&nbsp <sub class="sub-text">${new Date().getHours()}:${new Date().getMinutes()}</sub>`;
    messageDiv.appendChild(newNodeMessage);
});