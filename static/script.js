// ===============================
// KPRIET AI COUNSELLOR SCRIPT
// ===============================

// Page Load - First Bot Message
window.onload = function () {
    const chatbox = document.getElementById("chatbox");

    addBotMessage("What is your name?");

    loadCourses();
};


// ===============================
// LOAD ALL COURSES IN SIDEBAR
// ===============================

function loadCourses() {
    fetch("/courses")
    .then(response => response.json())
    .then(data => {
        const list = document.getElementById("courseList");
        list.innerHTML = "";

        data.courses.forEach(course => {
            const li = document.createElement("li");
            li.textContent = course;

            li.onclick = function () {
                document.getElementById("userInput").value = course;
            };

            list.appendChild(li);
        });
    })
    .catch(error => {
        console.error("Error loading courses:", error);
    });
}


// ===============================
// SEND MESSAGE
// ===============================

function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value.trim();
    const chatbox = document.getElementById("chatbox");

    if (message === "") return;

    addUserMessage(message);
    input.value = "";

    showTyping();

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        removeTyping();
        addBotMessage(data.response);
    })
    .catch(error => {
        removeTyping();
        addBotMessage("Server error. Please try again.");
    });
}


// ===============================
// USER MESSAGE UI
// ===============================

function addUserMessage(message) {
    const chatbox = document.getElementById("chatbox");

    const userDiv = document.createElement("div");
    userDiv.className = "user";
    userDiv.innerHTML = "You: " + message;

    chatbox.appendChild(userDiv);
    scrollToBottom();
}


// ===============================
// BOT MESSAGE UI
// ===============================

function addBotMessage(message) {
    const chatbox = document.getElementById("chatbox");

    const botDiv = document.createElement("div");
    botDiv.className = "bot";

    // Convert \n to <br>
    botDiv.innerHTML = "Bot: " + message.replace(/\n/g, "<br>");

    chatbox.appendChild(botDiv);
    scrollToBottom();
}


// ===============================
// TYPING EFFECT
// ===============================

function showTyping() {
    const chatbox = document.getElementById("chatbox");

    const typingDiv = document.createElement("div");
    typingDiv.className = "bot";
    typingDiv.id = "typingIndicator";
    typingDiv.innerHTML = "Bot is typing...";

    chatbox.appendChild(typingDiv);
    scrollToBottom();
}

function removeTyping() {
    const typingDiv = document.getElementById("typingIndicator");
    if (typingDiv) {
        typingDiv.remove();
    }
}


// ===============================
// ENTER KEY SUPPORT
// ===============================

document.getElementById("userInput").addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});


// ===============================
// AUTO SCROLL
// ===============================

function scrollToBottom() {
    const chatbox = document.getElementById("chatbox");
    chatbox.scrollTop = chatbox.scrollHeight;
}