import Memory from "../memory/memory";

class MemoryService {
  static remember(text: string) {
    console.log("🧠 MemoryService received:", text);

    const profile = Memory.getProfile();

    const lower = text.toLowerCase();

    if (lower.includes("my name is")) {
      const name = text
        .split(/my name is/i)[1]
        ?.trim();

      if (name) {
        profile.name = name;
      }
    }

    if (lower.includes("i like")) {
      const like = text
        .split(/i like/i)[1]
        ?.trim();

      if (like) {
        profile.likes ??= [];

        if (!profile.likes.includes(like)) {
          profile.likes.push(like);
        }
      }
    }

    console.log("🧠 Saving profile:", profile);

    Memory.saveProfile(profile);

    return profile;
  }

  static recall() {
    return Memory.getProfile();
  }
}

export default MemoryService;