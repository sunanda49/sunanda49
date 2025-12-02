import React, { useState } from "react";

const ChatWithMic = () => {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);

  const sendMessage = () => {
    if (!input) return;
    setMessages([...messages, { sender: "user", text: { message: input } }]);
    setInput("");
    // TODO: call backend/chatbot here
  };

  // Speech recognition setup
  const startListening = () => {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      alert("Your browser does not support speech recognition");
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      setInput(transcript); // auto-fill input box
    };

    recognition.onerror = (event) => {
      console.error("Speech recognition error:", event.error);
    };

    recognition.start();
  };

  return (
    <div style={{ maxWidth: "400px", margin: "auto" }}>
      <div
        style={{
          border: "1px solid #ccc",
          padding: "1rem",
          height: "300px",
          overflowY: "scroll",
          display: "flex",
          flexDirection: "column",
          gap: "0.5rem",
        }}
      >
        {messages.map((msg, idx) => (
          <div
            key={idx}
            style={{
              alignSelf: msg.sender === "user" ? "flex-end" : "flex-start",
              backgroundColor: msg.sender === "user" ? "#DCF8C6" : "#F1F0F0",
              padding: "0.5rem 0.75rem",
              borderRadius: "12px",
              maxWidth: "80%",
            }}
          >
            <strong>{msg.sender}: </strong>
            {msg.text.message}
          </div>
        ))}
      </div>

      <div style={{ display: "flex", marginTop: "0.5rem" }}>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          style={{ flex: 1, padding: "0.5rem", borderRadius: "4px" }}
        />
        <button
          onClick={sendMessage}
          style={{
            marginLeft: "0.5rem",
            padding: "0.5rem 1rem",
            borderRadius: "4px",
            backgroundColor: "#007BFF",
            color: "white",
            border: "none",
          }}
        >
          Send
        </button>
        <button
          onClick={startListening}
          style={{
            marginLeft: "0.5rem",
            padding: "0.5rem 1rem",
            borderRadius: "4px",
            backgroundColor: "#28a745",
            color: "white",
            border: "none",
          }}
        >
          🎤
        </button>
      </div>
    </div>
  );
};

export default ChatWithMic;
