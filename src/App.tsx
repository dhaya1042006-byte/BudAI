import { useState } from "react";
import "./App.css";

import Header from "./components/layout/Header";
import Background from "./components/background/Background";

import AICore from "./components/dashboard/AICore";

import ChatWindow from "./components/chat/ChatWindow";
import InputBar from "./components/chat/InputBar";

function App() {
  const [messages, setMessages] = useState<
    { text: string; sender: "user" | "ai" }[]
  >([]);

  const handleSend = async (text: string) => {
    setMessages((prev) => [
      ...prev,
      {
        text,
        sender: "user",
      },
    ]);

    try {
      const response = await fetch(
        "http://localhost:3001/api/chat",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            message: text,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Something went wrong");
      }

      setMessages((prev) => [
        ...prev,
        {
          text: data.reply,
          sender: "ai",
        },
      ]);

    } catch (error) {
      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          text: "Sorry, I couldn't connect to my AI core.",
          sender: "ai",
        },
      ]);
    }
  };

  return (
    <div className="app">

      <Background />

      <Header />

      <div className="content">

        <AICore />

        <ChatWindow messages={messages} />

        <InputBar onSend={handleSend} />

      </div>

    </div>
  );
}

export default App;