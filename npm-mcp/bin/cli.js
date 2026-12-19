#!/usr/bin/env node
"use strict";

const { spawn } = require("node:child_process");

const candidates = [];

if (process.env.OPENAPP_APIFY_MCP_COMMAND) {
  candidates.push(process.env.OPENAPP_APIFY_MCP_COMMAND.split(/\s+/).filter(Boolean));
}
if (process.env.OPENAPP_APIFY_MCP_PYTHON) {
  candidates.push([process.env.OPENAPP_APIFY_MCP_PYTHON, "-m", "openapp_apify_mcp"]);
}

candidates.push(
  ["uvx", "openapp-apify-mcp"],
  ["uv", "tool", "run", "openapp-apify-mcp"],
  ["python", "-m", "openapp_apify_mcp"],
  ["python3", "-m", "openapp_apify_mcp"],
  ["py", "-m", "openapp_apify_mcp"]
);

function run(index) {
  if (index >= candidates.length) {
    console.error(
      "Could not start openapp-apify-mcp. Install Python 3.10+ and run " +
        "'pip install openapp-apify-mcp' (or install uv for uvx)."
    );
    process.exit(1);
  }
  const [command, ...args] = candidates[index];
  let exitedOnError = false;
  let child;
  try {
    child = spawn(command, args, { stdio: "inherit", env: process.env });
  } catch (err) {
    if (err && err.code === "ENOENT") {
      run(index + 1);
      return;
    }
    console.error(err && err.message ? err.message : String(err));
    process.exit(1);
  }
  child.on("error", (err) => {
    if (err && err.code === "ENOENT") {
      exitedOnError = true;
      run(index + 1);
      return;
    }
    console.error(err && err.message ? err.message : String(err));
    process.exit(1);
  });
  child.on("exit", (code, signal) => {
    if (exitedOnError) return;
    if (signal) {
      process.kill(process.pid, signal);
      return;
    }
    process.exit(code === null ? 1 : code);
  });
  for (const sig of ["SIGINT", "SIGTERM"]) {
    process.on(sig, () => {
      if (child && !child.killed) child.kill(sig);
    });
  }
}

run(0);
