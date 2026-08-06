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

  private static read(file: string) {
    return JSON.parse(fs.readFileSync(file, "utf8"));
  }

  private static write(file: string, data: any) {
    fs.writeFileSync(file, JSON.stringify(data, null, 2));
  }

  // Conversation
  static getConversation() {
    return this.read(files.conversation);
  }

  static saveConversation(data: any[]) {
    this.write(files.conversation, data);
  }

  static clearConversation() {
    this.write(files.conversation, []);
  }

  // Profile
  static getProfile() {
    return this.read(files.profile);
  }

  static saveProfile(data: any) {
    this.write(files.profile, data);
  }

  // Preferences
  static getPreferences() {
    return this.read(files.preferences);
  }

  static savePreferences(data: any) {
    this.write(files.preferences, data);
  }

  // Projects
  static getProjects() {
    return this.read(files.projects);
  }

  static saveProjects(data: any[]) {
    this.write(files.projects, data);
  }
}

export default Memory;