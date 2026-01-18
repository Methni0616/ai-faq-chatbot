function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value;
    input.value = "";

    const chatBox = document.getElementById("chat-box");
    chatBox.innerHTML += `<p><b>You:</b> ${message}</p>`;

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    })
    .then(res => res.json())
    .then(data => {
        chatBox.innerHTML += `<p><b>Bot:</b> ${data.reply}</p>`;
    });
}

// ✅ This MUST be outside sendMessage()
function quickAsk(text) {
    document.getElementById("user-input").value = text;
    sendMessage();
}
