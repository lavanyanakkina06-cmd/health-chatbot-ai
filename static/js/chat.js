document.addEventListener("DOMContentLoaded", () => {
    const chatBox = document.getElementById("chat-box");
    const userInput = document.getElementById("user-input");
    const sendBtn = document.getElementById("send-btn");
    const typingIndicator = document.getElementById("typing-indicator");

    // Scroll to bottom
    const scrollToBottom = () => {
        chatBox.scrollTop = chatBox.scrollHeight;
    };

    // Add a message to the chat
    const appendMessage = (message, sender) => {
        const msgDiv = document.createElement("div");
        msgDiv.className = `message ${sender}-message`;
        
        const contentDiv = document.createElement("div");
        contentDiv.className = "message-content";
        contentDiv.textContent = message;

        msgDiv.appendChild(contentDiv);
        chatBox.appendChild(msgDiv);
        scrollToBottom();
    };

    // Handle sending message
    const sendMessage = async () => {
        const text = userInput.value.trim();
        if (!text) return;

        // 1. Display user message
        appendMessage(text, "user");
        userInput.value = "";
        
        // 2. Show typing indicator
        chatBox.appendChild(typingIndicator); // move to bottom
        typingIndicator.style.display = "flex";
        scrollToBottom();

        try {
            // 3. Call backend API
            const response = await fetch("/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message: text })
            });

            const data = await response.json();

            // Simulate slight network delay for realism
            setTimeout(() => {
                typingIndicator.style.display = "none";
                appendMessage(data.response, "bot");
            }, 600);
            
        } catch (error) {
            console.error("Error communicating with bot API", error);
            typingIndicator.style.display = "none";
            appendMessage("Sorry, I'm having trouble connecting to my servers.", "bot");
        }
    };

    // Event listeners
    sendBtn.addEventListener("click", sendMessage);

    userInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter") {
            sendMessage();
        }
    });

    // Handle button accessibility
    userInput.focus();
});
