import MemoryExtractor from "./services/memoryExtractor";
import MemoryService from "./services/memoryService";
import systemPrompt from "./prompts/systemPrompt";
import Memory from "./memory/memory";
import "dotenv/config";
import express from "express";
import cors from "cors";
import { GoogleGenAI } from "@google/genai";

const app = express();

console.log("Testing Memory...");
console.log(Memory.getConversation());

app.use(cors());
app.use(express.json());

const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY!,
});

// Test route
app.get("/", (_req, res) => {
  res.json({
    message: "BudAI backend is running",
  });
});

// Chat route
app.post("/api/chat", async (req, res) => {
  try {
    const { message } = req.body;

    if (!message || !message.trim()) {
      return res.status(400).json({
        error: "Message is required",
      });
    }

    const lower = message.toLowerCase();

    // =========================
    // Explicit Memory Commands
    // =========================

    if (lower.startsWith("remember")) {
      MemoryService.remember(message);

      return res.json({
        reply: "Got it bro 😎 I'll remember that.",
      });
    }

    if (lower.includes("what do you remember")) {
      const profile = MemoryService.recall();

      return res.json({
        reply:
          Object.keys(profile).length === 0
            ? "I don't remember anything yet, bro."
            : JSON.stringify(profile, null, 2),
      });
    }

    // =========================
    // Automatic Memory Extraction
    // =========================

    await MemoryExtractor.process(message);

    // =========================
    // Load Conversation
    // =========================

    const conversation = Memory.getConversation();

    // Add user message
    conversation.push({
      id: crypto.randomUUID(),
      sender: "user",
      text: message,
      timestamp: new Date().toISOString(),
    });

    // Convert BudAI memory format → Gemini format
    const geminiConversation = conversation.map((msg: any) => ({
      role: msg.sender === "user" ? "user" : "model",
      parts: [
        {
          text: msg.text,
        },
      ],
    }));

    // Gemini response comes next...

    const response = await ai.models.generateContent({
      model: "gemini-3.6-flash",
      config: {
        systemInstruction: systemPrompt,
      },
      contents: geminiConversation,
    });

    const reply =
      response.text || "Sorry bro, I couldn't generate a response.";

    // Save AI response
    conversation.push({
      id: crypto.randomUUID(),
      sender: "ai",
      text: reply,
      timestamp: new Date().toISOString(),
    });

    // Save conversation
    Memory.saveConversation(conversation);

    res.json({
      reply,
    });

  } catch (error) {
    console.error("Gemini error:", error);

    res.status(500).json({
      error:
        error instanceof Error
          ? error.message
          : "Failed to get response from Gemini",
    });
  }
});

app.listen(3001, () => {
  console.log("🤖 BudAI backend running on http://localhost:3001");
});