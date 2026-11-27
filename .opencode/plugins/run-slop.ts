import { spawn } from "node:child_process";
import { resolve } from "node:path";

import { Plugin } from "@opencode/plugin";

type RunResult = {
  stdout: string;
  stderr: string;
  exitCode: number;
};

function run(command: string, args: string[], cwd: string): Promise<RunResult> {
  return new Promise((resolveRun, reject) => {
    const child = spawn(command, args, { cwd });
    let stdout = "";
    let stderr = "";

    child.stdout.setEncoding("utf8");
    child.stderr.setEncoding("utf8");
    child.stdout.on("data", (chunk: string) => (stdout += chunk));
    child.stderr.on("data", (chunk: string) => (stderr += chunk));
    child.on("error", reject);
    child.on("close", (code) => {
      resolveRun({ stdout, stderr, exitCode: code ?? 1 });
    });
  });
}

// The project lives in WSL, but OpenCode may run on Windows. Translate a
// \\wsl.localhost\<distro>\... path so the command can run inside WSL.
function wslLocation(directory: string): { distro: string; directory: string } | undefined {
  const match = /^\\\\wsl(?:\.localhost|\$)\\([^\\]+)\\(.*)$/i.exec(directory);
  if (!match) return undefined;

  return {
    distro: match[1],
    directory: "/" + match[2].replaceAll("\\", "/"),
  };
}

function shellQuote(value: string): string {
  return `'${value.replaceAll("'", "'\\''")}'`;
}

async function runSlop(projectDirectory: string, filePath: string): Promise<RunResult> {
  const programPath = resolve(projectDirectory, filePath);
  const wsl = process.platform === "win32" ? wslLocation(projectDirectory) : undefined;

  if (wsl) {
    const program = wslLocation(programPath)?.directory ?? programPath;
    const command = [
      `cd ${shellQuote(wsl.directory)}`,
      `uv run --no-active sloperator.py ${shellQuote(program)}`,
    ].join(" && ");

    return run("wsl", ["-d", wsl.distro, "-e", "bash", "-lc", command], projectDirectory);
  }

  return run("uv", ["run", "--no-active", "sloperator.py", programPath], projectDirectory);
}

export default Plugin.define({
  id: "sloperator.run-slop",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description: "Run a SlopLang (.slop) program with Sloperator.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to the .slop file, relative to the project root.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        output: {
          type: "object",
          properties: {
            stdout: { type: "string" },
            stderr: { type: "string" },
            exitCode: { type: "number" },
          },
          required: ["stdout", "stderr", "exitCode"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { path } = input as { path: string };
          const result = await runSlop(ctx.location.directory, path);

          return {
            output: result,
            content: JSON.stringify(result, null, 2),
          };
        },
      });
    });
  },
});
