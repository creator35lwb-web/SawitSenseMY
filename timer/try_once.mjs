// Start the midday watch once from this computer, with the GitHub App's key,
// to check the app before Cloudflare is set up (README.md here, step 2):
//
//   node timer/try_once.mjs <the app's Client ID> <path to the app's .pem file>
//
// It prints the new run's link, never the key or a token. At a weekend, or
// after 16:00 MYT, the watch makes one check and stops.

import { readFile } from "node:fs/promises";

import { tick } from "./start_watch.mjs";

const [clientId, keyFile] = process.argv.slice(2);
if (clientId && keyFile) {
  await tick({ GITHUB_APP_CLIENT_ID: clientId, GITHUB_APP_PRIVATE_KEY: await readFile(keyFile, "utf8") });
} else {
  console.error("Usage: node timer/try_once.mjs <the app's Client ID> <path to the app's .pem file>");
  process.exitCode = 2;
}
