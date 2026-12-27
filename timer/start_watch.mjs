// What the outside timer (D37, worker.mjs) does: sign in to GitHub as its App,
// then start a workflow on `main`. A start before 16:00 MYT starts the midday
// watch (.github/workflows/midday_watch.yml); a start at or after 16:00 starts
// the 16:00 check (deadline_check.yml, D40).
//
// It is kept apart from worker.mjs because Cloudflare refuses to start a Worker
// whose entry file exports anything but its handlers: the tests need these
// names, so they are exported here. It uses only what Cloudflare's runtime and
// Node share (fetch, WebCrypto), so it needs no packages. try_once.mjs runs the
// same `tick` from a computer.
//
// Author: SS (Claude Code), Dec 2026

export const OWNER = "creator35lwb-web";
export const REPO = "SawitSenseMY";
export const WORKFLOW = "midday_watch.yml";
export const DEADLINE_CHECK = "deadline_check.yml";
export const REF = "main";

const API = "https://api.github.com";
const HEADERS = {
  Accept: "application/vnd.github+json",
  // In this version a dispatch answers 200 with the new run's link.
  "X-GitHub-Api-Version": "2026-03-10",
  "User-Agent": "sawitsense-midday-timer",
};
const SECRETS = ["GITHUB_APP_CLIENT_ID", "GITHUB_APP_PRIVATE_KEY"];

// DER of the rsaEncryption algorithm: OID 1.2.840.113549.1.1.1 with NULL parameters.
const RSA_ALGORITHM = [0x30, 0x0d, 0x06, 0x09, 0x2a, 0x86, 0x48, 0x86, 0xf7, 0x0d, 0x01, 0x01, 0x01, 0x05, 0x00];
const PEM_BEGIN = "-----BEGIN ";
const PEM_END = "-----END ";
const DASHES = "-----";

function base64url(bytes) {
  let binary = "";
  for (const byte of bytes) binary += String.fromCodePoint(byte);
  // Base64 uses "=" only as padding, which a JWT leaves out.
  return btoa(binary).replaceAll("+", "-").replaceAll("/", "_").replaceAll("=", "");
}

function derLength(length) {
  if (length < 0x80) return [length];
  const bytes = [];
  for (let n = length; n > 0; n = Math.floor(n / 256)) bytes.unshift(n % 256);
  return [0x80 + bytes.length, ...bytes];
}

// GitHub gives an app's key in PKCS#1 form; WebCrypto reads only PKCS#8. A
// PKCS#8 key is the PKCS#1 key wrapped: SEQUENCE { INTEGER 0, rsaEncryption,
// OCTET STRING { the PKCS#1 key } }.
function wrapPkcs1(pkcs1) {
  const octetString = [0x04, ...derLength(pkcs1.length)];
  const inner = 3 + RSA_ALGORITHM.length + octetString.length + pkcs1.length;
  const head = [0x30, ...derLength(inner), 0x02, 0x01, 0x00, ...RSA_ALGORITHM, ...octetString];
  const der = new Uint8Array(head.length + pkcs1.length);
  der.set(head);
  der.set(pkcs1, head.length);
  return der;
}

// The key as PKCS#8 DER. It reads the .pem file as GitHub gives it, or the
// same pasted on one line, or with its line breaks written out as \n. Errors
// never quote the key.
export function pkcs8Key(pem) {
  const text = String(pem).replaceAll(String.raw`\n`, "\n");
  const start = text.indexOf(PEM_BEGIN);
  const labelEnd = start < 0 ? -1 : text.indexOf(DASHES, start + PEM_BEGIN.length);
  const end = labelEnd < 0 ? -1 : text.indexOf(PEM_END, labelEnd);
  const label = labelEnd < 0 ? "" : text.slice(start + PEM_BEGIN.length, labelEnd);
  if (end < 0 || !/^[A-Z ]{1,40}$/.test(label)) {
    throw new Error("The private key isn't a PEM file: use the whole .pem file GitHub gave for the app");
  }
  const body = text.slice(labelEnd + DASHES.length, end).replaceAll(/\s/g, "");
  const der = Uint8Array.from(atob(body), (c) => c.codePointAt(0));
  if (label === "RSA PRIVATE KEY") return wrapPkcs1(der);
  if (label === "PRIVATE KEY") return der;
  throw new Error(`The file holds a ${label}, not the app's private key: use the .pem file GitHub gave for the app`);
}

// A JWT that identifies the app to GitHub, signed with its key. GitHub takes
// one for at most 10 minutes; it starts 60 s back to allow for clock drift.
export async function appJwt(clientId, pem, nowSeconds) {
  const encode = (value) => base64url(new TextEncoder().encode(JSON.stringify(value)));
  const claims = { iat: nowSeconds - 60, exp: nowSeconds + 540, iss: clientId };
  const unsigned = `${encode({ alg: "RS256", typ: "JWT" })}.${encode(claims)}`;
  const algorithm = { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" };
  const key = await crypto.subtle.importKey("pkcs8", pkcs8Key(pem), algorithm, false, ["sign"]);
  const signature = await crypto.subtle.sign(algorithm.name, key, new TextEncoder().encode(unsigned));
  return `${unsigned}.${base64url(new Uint8Array(signature))}`;
}

async function github(fetchFn, method, path, credential, body) {
  const headers = { ...HEADERS, Authorization: `Bearer ${credential}` };
  if (body) headers["Content-Type"] = "application/json";
  const response = await fetchFn(`${API}${path}`, { method, headers, body: body ? JSON.stringify(body) : undefined });
  if (!response.ok) {
    // GitHub's answer names the problem (a wrong key, the app not installed);
    // it never repeats the credential. Only printable characters are kept, so
    // the answer can't add lines to the log.
    const answer = (await response.text()).slice(0, 300).replaceAll(/[^\x20-\x7E]/g, "?");
    throw new Error(`GitHub answered ${response.status} to ${method} ${path}: ${answer}`);
  }
  return response.status === 204 ? {} : response.json();
}

// An ID from GitHub's answer, as a whole number, or null. Only such a number
// goes into a URL or the log, so an odd answer can't steer a call or forge a line.
function githubId(value) {
  const id = Number(value);
  return Number.isSafeInteger(id) && id > 0 ? id : null;
}

// A token for this repository's Actions only, whatever more the app may
// later be given. It lasts an hour and never leaves the Worker.
export async function installationToken(fetchFn, jwt) {
  const installation = await github(fetchFn, "GET", `/repos/${OWNER}/${REPO}/installation`, jwt);
  const installationId = githubId(installation.id);
  if (installationId === null) throw new Error("GitHub's answer gave no installation ID for the app");
  const access = await github(fetchFn, "POST", `/app/installations/${installationId}/access_tokens`, jwt, {
    repositories: [REPO],
    permissions: { actions: "write" },
  });
  return access.token;
}

const NAMES = { [WORKFLOW]: "the midday watch", [DEADLINE_CHECK]: "the 16:00 check" };
const MYT_MS = 8 * 60 * 60 * 1000;

// Which workflow a start runs, from the time Cloudflare meant it for. Before
// 16:00 MYT the watch has a price to wait for; from 16:00 the check has a day
// to judge. A test start in the evening (README.md, step 5) runs the check.
export function workflowFor(scheduledMs) {
  return new Date(scheduledMs + MYT_MS).getUTCHours() >= 16 ? DEADLINE_CHECK : WORKFLOW;
}

export async function startWatch(fetchFn, token, workflow = WORKFLOW) {
  return github(fetchFn, "POST", `/repos/${OWNER}/${REPO}/actions/workflows/${workflow}/dispatches`, token, {
    ref: REF,
  });
}

// One tick: sign in as the app, then start the workflow. A failure throws,
// so Cloudflare marks the run as failed; the next tick tries again.
export async function tick(env, fetchFn = (input, init) => fetch(input, init), nowMs = Date.now(),
  workflow = WORKFLOW) {
  if (!NAMES[workflow]) throw new Error(`The timer doesn't start ${workflow}`);
  for (const name of SECRETS) {
    if (!env[name]) throw new Error(`The Worker's secret ${name} isn't set (see timer/README.md)`);
  }
  const clientId = String(env.GITHUB_APP_CLIENT_ID).trim();
  const jwt = await appJwt(clientId, env.GITHUB_APP_PRIVATE_KEY, Math.floor(nowMs / 1000));
  const token = await installationToken(fetchFn, jwt);
  const run = await startWatch(fetchFn, token, workflow);
  // The link is built here from the run's ID; GitHub's own link isn't logged.
  const runId = githubId(run.workflow_run_id);
  console.log(runId === null
    ? `Asked GitHub to start ${NAMES[workflow]} on ${REF}; its answer gave no run ID`
    : `Started ${NAMES[workflow]} on ${REF}: https://github.com/${OWNER}/${REPO}/actions/runs/${runId}`);
  return run;
}
