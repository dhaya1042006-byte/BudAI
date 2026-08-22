import { exec } from "child_process";
import path from "path";
import { fileURLToPath } from "url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const PS_SCRIPT = path.join(__dirname, "../../voice/commands/systemControl.ps1");

export class SystemControlService {
  private static runPowerShell(args: string[]): Promise<string> {
    return new Promise((resolve, reject) => {
      const command = `powershell -ExecutionPolicy Bypass -File "${PS_SCRIPT}" ${args.join(" ")}`;
      exec(command, (error, stdout, stderr) => {
        if (error) {
          reject(error.message || stderr);
        } else {
          resolve(stdout.trim());
        }
      });
    });
  }

  public static async getVolume(): Promise<number> {
    try {
      const res = await this.runPowerShell(["-Action", "GetVolume"]);
      return parseInt(res, 10) || 50;
    } catch {
      return 50;
    }
  }

  public static async setVolume(level: number): Promise<string> {
    const clamped = Math.max(0, Math.min(100, Math.round(level)));
    try {
      await this.runPowerShell(["-Action", "SetVolume", "-Value", clamped.toString()]);
      return `Volume set to ${clamped}%`;
    } catch (err) {
      return `Failed to set volume: ${err}`;
    }
  }

  public static async changeVolume(delta: number): Promise<string> {
    const current = await this.getVolume();
    return this.setVolume(current + delta);
  }

  public static async getBrightness(): Promise<number> {
    try {
      const res = await this.runPowerShell(["-Action", "GetBrightness"]);
      return parseInt(res, 10) || 50;
    } catch {
      return 50;
    }
  }

  public static async setBrightness(level: number): Promise<string> {
    const clamped = Math.max(0, Math.min(100, Math.round(level)));
    try {
      await this.runPowerShell(["-Action", "SetBrightness", "-Value", clamped.toString()]);
      return `Brightness set to ${clamped}%`;
    } catch (err) {
      return `Failed to set brightness: ${err}`;
    }
  }

  public static async changeBrightness(delta: number): Promise<string> {
    const current = await this.getBrightness();
    return this.setBrightness(current + delta);
  }
}

export default SystemControlService;
