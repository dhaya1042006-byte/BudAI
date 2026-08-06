import "dotenv/config";
import Memory from "../memory/memory";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY!,
});

class MemoryExtractor {
  static async extract(message: string) {
    try {
      const response = await ai.models.generateContent({
        model: "gemini-3.6-flash",

        config: {
          systemInstruction: `
You are BudAI's memory extraction system.

Your job is to identify information from the user's message that could be useful in future conversations.

Only remember information that is reasonably useful over time.

Examples of useful memories:
- Name or nickname
- Programming languages they use
- Skills
- Long-term goals
- Projects they are building
- Favorite technologies
- Preferences
- Important personal preferences
- Things they explicitly ask BudAI to remember

Do NOT remember:
- Temporary questions
- Random facts
- One-time requests
- Passwords
- API keys
- Sensitive information
- Private credentials

Return ONLY valid JSON.

If there is nothing worth remembering, return:

{}

Otherwise return a simple object.

Example:

{
  "name": "Alex"
}

or:

{
  "projects": [
    "Building an EV charging application"
  ]
}

or:

{
  "skills": [
    "Python",
    "JavaScript"
  ]
}
          `,
        },

        contents: message,
      });

      const text = response.text?.trim();

      if (!text) {
        return {};
      }

      // Remove accidental markdown code fences
      const cleaned = text
        .replace(/^```json\s*/i, "")
        .replace(/^```\s*/i, "")
        .replace(/\s*```$/i, "")
        .trim();

      return JSON.parse(cleaned);

    } catch (error) {
      console.error("Memory extraction error:", error);
      return {};
    }
  }

  static async process(message: string) {
    const extracted = await this.extract(message);

    if (Object.keys(extracted).length === 0) {
      return;
    }

    const profile = Memory.getProfile();

    for (const [key, value] of Object.entries(extracted)) {

      if (Array.isArray(value)) {
        profile[key] ??= [];

        for (const item of value) {
          if (!profile[key].includes(item)) {
            profile[key].push(item);
          }
        }

      } else {
        profile[key] = value;
      }
    }

    Memory.saveProfile(profile);

    console.log("🧠 Memory updated:", profile);
  }
}

export default MemoryExtractor;