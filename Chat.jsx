import { useState } from "react";
import API from "./api";

function Chat() {

    const [message, setMessage] = useState("");
    const [messages, setMessages] = useState([]);

    async function sendMessage() {

        if(message === ""){
            return;
        }

        // Add user message
        setMessages([
            ...messages,
            {
                sender: "You",
                text: message
            }
        ]);
const updatedMessages = [
    ...messages,
    {
        sender: "You",
        text: message
    }
];


const response = await API.post("/chat", {
    messages: updatedMessages
});

        // Add AI response
        setMessages((oldMessages) => [
            ...oldMessages,
            {
                sender: "AI",
                text: response.data.reply
            }
        ]);

        setMessage("");
    }
return (

    <div className="container">

        <h1>AI Healthcare Chatbot</h1>

        <div className="chat-box">

            {messages.map((msg,index)=>(

                <div
                    key={index}
                    className={msg.sender==="You" ? "user" : "ai"}
                >

                    <b>{msg.sender}:</b>

                    <p>{msg.text}</p>

                </div>

            ))}

        </div>

        <input
            type="text"
            placeholder="Ask your health question..."
            value={message}
            onChange={(e)=>setMessage(e.target.value)}
        />

        <button onClick={sendMessage}>
            Send
        </button>

    </div>

);

}

export default Chat;