import SystemControlService from "./services/systemControlService";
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
    // System Control Commands (Volume & Brightness)
    // =========================

    const volMatch = lower.match(/(?:set|change|turn)?\s*volume\s*(?:to|at)?\s*(\d{1,3})/);
    if (volMatch) {
      const level = parseInt(volMatch[1], 10);
      const reply = await SystemControlService.setVolume(level);
      return res.json({ reply });
    }

    if (["volume up", "increase volume", "turn up volume", "raise volume"].some((p) => lower.includes(p))) {
      const reply = await SystemControlService.changeVolume(15);
      return res.json({ reply });
    }

    if (["volume down", "decrease volume", "turn down volume", "lower volume"].some((p) => lower.includes(p))) {
      const reply = await SystemControlService.changeVolume(-15);
      return res.json({ reply });
    }

    const brightMatch = lower.match(/(?:set|change|turn)?\s*brightness\s*(?:to|at)?\s*(\d{1,3})/);
    if (brightMatch) {
      const level = parseInt(brightMatch[1], 10);
      const reply = await SystemControlService.setBrightness(level);
      return res.json({ reply });
    }

    if (["brightness up", "increase brightness", "turn up brightness", "brighter"].some((p) => lower.includes(p))) {
      const reply = await SystemControlService.changeBrightness(15);
      return res.json({ reply });
    }

    if (["brightness down", "decrease brightness", "turn down brightness", "dim screen", "dim display", "darker"].some((p) => lower.includes(p))) {
      const reply = await SystemControlService.changeBrightness(-15);
      return res.json({ reply });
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
    const geminiConversation = (conversation as Array<{ sender?: string; text?: string }>).map((msg) => ({
      role: msg.sender === "user" ? "user" : "model",
      parts: [
        {
          text: msg.text || "",
        },
      ],
    }));

    // Gemini response with fallback models
    let reply = "";
    let lastErrorMsg = "";
    const modelsToTry = ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-1.5-flash"];

    for (const modelName of modelsToTry) {
      try {
        const response = await ai.models.generateContent({
          model: modelName,
          config: {
            systemInstruction: systemPrompt,
          },
          contents: geminiConversation,
        });
        if (response.text) {
          reply = response.text;
          break;
        }
      } catch (err: unknown) {
        lastErrorMsg = err instanceof Error ? err.message : String(err);
        console.warn(`Model ${modelName} attempt failed:`, lastErrorMsg);
      }
    }

    if (!reply) {
      if (lastErrorMsg.includes("429") || lastErrorMsg.includes("RESOURCE_EXHAUSTED") || lastErrorMsg.includes("quota")) {
        reply = "I reached my Gemini API rate limit for today. Please try again in a few minutes or update your API key in backend/.env.";
      } else {
        reply = "Sorry bro, I couldn't generate a response from Gemini right now.";
      }
    }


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
    console.error("Backend Chat error:", error);

    res.status(500).json({
      reply: "Sorry bro, I encountered an internal backend error.",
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