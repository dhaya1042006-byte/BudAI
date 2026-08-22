import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

// Fix for __dirname in ES Modules
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const files = {
  conversation: path.join(__dirname, "conversation.json"),
  profile: path.join(__dirname, "profile.json"),
  preferences: path.join(__dirname, "preferences.json"),
  projects: path.join(__dirname, "projects.json"),
};

class Memory {

  private static read<T>(file: string): T {
    return JSON.parse(fs.readFileSync(file, "utf8"));
  }

  private static write(file: string, data: unknown) {
    fs.writeFileSync(file, JSON.stringify(data, null, 2));
  }

  // Conversation
  static getConversation() {
    return this.read<unknown[]>(files.conversation);
  }

  static saveConversation(data: unknown[]) {
    this.write(files.conversation, data);
  }

  static clearConversation() {
    this.write(files.conversation, []);
  }

  // Profile
  static getProfile() {
    return this.read<Record<string, unknown>>(files.profile);
  }

  static saveProfile(data: Record<string, unknown>) {
    this.write(files.profile, data);
  }

  // Preferences
  static getPreferences() {
    return this.read<Record<string, unknown>>(files.preferences);
  }

  static savePreferences(data: Record<string, unknown>) {
    this.write(files.preferences, data);
  }

  // Projects
  static getProjects() {
    return this.read<unknown[]>(files.projects);
  }

  static saveProjects(data: unknown[]) {
    this.write(files.projects, data);
  }
}

export default Memory;