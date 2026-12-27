// Tests for the outside timer (D37). Run from the repository: node --test timer/worker.test.mjs
// Keys are made here for each run and never stored; GitHub is a fake.

import { test } from "node:test";
import assert from "node:assert/strict";
import { generateKeyPairSync, verify } from "node:crypto";

import { DEADLINE_CHECK, OWNER, REF, REPO, WORKFLOW, appJwt, pkcs8Key, tick, workflowFor } from "./start_watch.mjs";
import * as entry from "./worker.mjs";

const worker = entry.default;

const { privateKey, publicKey } = generateKeyPairSync("rsa", { modulusLength: 2048 });
// GitHub gives an app's key in PKCS#1 form.
const GITHUB_PEM = privateKey.export({ type: "pkcs1", format: "pem" });
const NOW = 1_797_000_000; // seconds
const CLIENT_ID = "Iv23test";
const ENV = { GITHUB_APP_CLIENT_ID: CLIENT_ID, GITHUB_APP_PRIVATE_KEY: GITHUB_PEM };
const TOKEN = "fake-installation-token";
const RUN = {
  workflow_run_id: 1,
  run_url: `https://api.github.com/repos/${OWNER}/${REPO}/actions/runs/1`,
  html_url: `https://github.com/${OWNER}/${REPO}/actions/runs/1`,
};

function claims(part) {
  return JSON.parse(Buffer.from(part, "base64url").toString("utf8"));
}

// The JWT's header and claims, after checking its signature with the public key.
function checkedJwt(jwt) {
  const [header, payload, signature] = jwt.split(".");
  const signed = verify("sha256", Buffer.from(`${header}.${payload}`), publicKey, Buffer.from(signature, "base64url"));
  assert.ok(signed, "the signature doesn't match the key");
  return { header: claims(header), payload: claims(payload) };
}

// A fake GitHub that gives `answers` in turn: [status, body]. The body is
// sent as JSON, or as it is when it's text, or left out.
function fakeGitHub(answers) {
  const calls = [];
  const fetchFn = async (url, init) => {
    calls.push({ url, method: init.method, headers: init.headers, body: init.body && JSON.parse(init.body) });
    const [status, body] = answers[calls.length - 1];
    const text = typeof body === "string" ? body : JSON.stringify(body);
    return new Response(body === undefined ? null : text, { status });
  };
  return { calls, fetchFn };
}

const ANSWERS = [
  [200, { id: 42 }],
  [201, { token: TOKEN, expires_at: "2026-12-14T04:50:00Z" }],
  [200, RUN],
];

test("the JWT is signed with the key as GitHub gives it, and lasts under 10 minutes", async () => {
  const { header, payload } = checkedJwt(await appJwt(CLIENT_ID, GITHUB_PEM, NOW));
  assert.deepEqual(header, { alg: "RS256", typ: "JWT" });
  assert.deepEqual(payload, { iat: NOW - 60, exp: NOW + 540, iss: CLIENT_ID });
});

test("GitHub's PKCS#1 key is wrapped exactly as Node's own PKCS#8 export", () => {
  const expected = privateKey.export({ type: "pkcs8", format: "der" });
  assert.deepEqual(Buffer.from(pkcs8Key(GITHUB_PEM)), expected);
});

test("a key already in PKCS#8 form is used as it is", async () => {
  checkedJwt(await appJwt(CLIENT_ID, privateKey.export({ type: "pkcs8", format: "pem" }), NOW));
});

test("a key pasted on one line, with spaces, or with \\n written out still reads", async () => {
  const pasted = [
    GITHUB_PEM.replaceAll("\n", ""),
    GITHUB_PEM.replaceAll("\n", " "),
    GITHUB_PEM.replaceAll("\n", String.raw`\n`),
    GITHUB_PEM.replaceAll("\n", "\r\n"),
  ];
  for (const pem of pasted) checkedJwt(await appJwt(CLIENT_ID, pem, NOW));
});

test("anything but a private key is refused, and the message never quotes it", () => {
  const publicPem = publicKey.export({ type: "spki", format: "pem" });
  assert.throws(() => pkcs8Key(publicPem), /holds a PUBLIC KEY, not the app's private key/);
  assert.throws(() => pkcs8Key("Iv23test"), /isn't a PEM file/);
  assert.throws(() => pkcs8Key(""), /isn't a PEM file/);
  const body = GITHUB_PEM.split("\n")[1];
  assert.throws(() => pkcs8Key(body), (error) => !error.message.includes(body));
});

test("a tick asks for a token for this repository's Actions only, then starts the watch on main", async () => {
  const { calls, fetchFn } = fakeGitHub(ANSWERS);
  assert.deepEqual(await tick(ENV, fetchFn, NOW * 1000), RUN);
  assert.deepEqual(
    calls.map((call) => `${call.method} ${call.url}`),
    [
      `GET https://api.github.com/repos/${OWNER}/${REPO}/installation`,
      "POST https://api.github.com/app/installations/42/access_tokens",
      `POST https://api.github.com/repos/${OWNER}/${REPO}/actions/workflows/${WORKFLOW}/dispatches`,
    ],
  );
  assert.equal(REPO, "SawitSenseMY");
  assert.equal(WORKFLOW, "midday_watch.yml");
  assert.equal(REF, "main");
  assert.deepEqual(calls[1].body, { repositories: [REPO], permissions: { actions: "write" } });
  assert.deepEqual(calls[2].body, { ref: REF });
  for (const call of calls) {
    assert.equal(call.headers["X-GitHub-Api-Version"], "2026-03-10");
    assert.ok(call.headers["User-Agent"]);
  }
});

test("the app's JWT asks for the token, and only the short-lived token starts the watch", async () => {
  const { calls, fetchFn } = fakeGitHub(ANSWERS);
  await tick(ENV, fetchFn, NOW * 1000);
  const [lookup, access, dispatch] = calls.map((call) => call.headers.Authorization);
  const { payload } = checkedJwt(lookup.replace("Bearer ", ""));
  assert.equal(payload.iss, CLIENT_ID);
  assert.equal(access, lookup);
  assert.equal(dispatch, `Bearer ${TOKEN}`);
});

test("a dispatch answered with 204 and no body is accepted too", async () => {
  const { fetchFn } = fakeGitHub([ANSWERS[0], ANSWERS[1], [204]]);
  assert.deepEqual(await tick(ENV, fetchFn, NOW * 1000), {});
});

test("a refusal stops the tick with GitHub's answer", async () => {
  const notInstalled = fakeGitHub([[404, { message: "Not Found" }]]);
  await assert.rejects(tick(ENV, notInstalled.fetchFn, NOW * 1000),
    /GitHub answered 404 to GET \/repos\/creator35lwb-web\/SawitSenseMY\/installation: .*Not Found/);
  const refused = fakeGitHub([ANSWERS[0], ANSWERS[1], [403, { message: "Resource not accessible by integration" }]]);
  await assert.rejects(tick(ENV, refused.fetchFn, NOW * 1000), /403 to POST .*dispatches: .*not accessible/);
});

test("an installation ID that isn't a whole number stops the tick before a token is asked for", async () => {
  for (const id of ["../../user", "42/../../orgs", -1, 1.5, undefined]) {
    const { calls, fetchFn } = fakeGitHub([[200, { id }]]);
    await assert.rejects(tick(ENV, fetchFn, NOW * 1000), /gave no installation ID/);
    assert.equal(calls.length, 1);
  }
});

test("an odd run ID or link from GitHub never reaches the log", async (t) => {
  const lines = [];
  t.mock.method(console, "log", (...args) => lines.push(args.join(" ")));
  const odd = { workflow_run_id: "1\nForged line", html_url: "https://example.invalid/\nForged line" };
  const { fetchFn } = fakeGitHub([ANSWERS[0], ANSWERS[1], [200, odd]]);
  await tick(ENV, fetchFn, NOW * 1000);
  assert.deepEqual(lines, ["Asked GitHub to start the midday watch on main; its answer gave no run ID"]);
});

test("GitHub's answer quoted in an error stays on one line", async () => {
  const { fetchFn } = fakeGitHub([[500, "Server error\nForged line"]]);
  await assert.rejects(tick(ENV, fetchFn, NOW * 1000), (error) => {
    assert.ok(!error.message.includes("\n"));
    assert.match(error.message, /GitHub answered 500 .*Server error\?Forged line/);
    return true;
  });
});

test("a missing secret is named", async () => {
  const { calls, fetchFn } = fakeGitHub([]);
  await assert.rejects(tick({ GITHUB_APP_CLIENT_ID: CLIENT_ID }, fetchFn), /GITHUB_APP_PRIVATE_KEY isn't set/);
  await assert.rejects(tick({ GITHUB_APP_PRIVATE_KEY: GITHUB_PEM }, fetchFn), /GITHUB_APP_CLIENT_ID isn't set/);
  assert.equal(calls.length, 0);
});

test("the log has the run's link, and never the key, the JWT or the token", async (t) => {
  const lines = [];
  t.mock.method(console, "log", (...args) => lines.push(args.join(" ")));
  t.mock.method(console, "error", (...args) => lines.push(args.join(" ")));
  const { calls, fetchFn } = fakeGitHub(ANSWERS);
  await tick(ENV, fetchFn, NOW * 1000);
  const log = lines.join("\n");
  assert.match(log, /Started the midday watch on main: https:\/\/github\.com\/.*\/actions\/runs\/1/);
  const jwt = calls[0].headers.Authorization.replace("Bearer ", "");
  for (const secret of [TOKEN, jwt, GITHUB_PEM.split("\n")[1]]) assert.ok(!log.includes(secret));
});

test("Cloudflare's timer runs a tick", async (t) => {
  const { calls, fetchFn } = fakeGitHub(ANSWERS);
  t.mock.method(globalThis, "fetch", fetchFn);
  t.mock.method(console, "log", () => {});
  await worker.scheduled({ cron: "50 3,5 * * MON-FRI", scheduledTime: MONDAY(3, 50) }, ENV);
  assert.equal(calls.length, 3);
  assert.match(calls[2].url, /\/workflows\/midday_watch\.yml\/dispatches$/);
  assert.deepEqual(calls[2].body, { ref: "main" });
});

// Mon 28 Dec 2026, at a time in UTC.
const MONDAY = (hour, minute) => Date.UTC(2026, 11, 28, hour, minute);

test("a start before 16:00 MYT starts the watch, and one from 16:00 starts the 16:00 check (D40)", () => {
  assert.equal(workflowFor(MONDAY(3, 50)), WORKFLOW);   // 11:50 MYT
  assert.equal(workflowFor(MONDAY(5, 50)), WORKFLOW);   // 13:50 MYT
  assert.equal(workflowFor(MONDAY(7, 59)), WORKFLOW);   // 15:59 MYT
  assert.equal(workflowFor(MONDAY(8, 0)), DEADLINE_CHECK);  // 16:00 MYT
  assert.equal(workflowFor(MONDAY(8, 5)), DEADLINE_CHECK);  // 16:05 MYT
  assert.equal(workflowFor(MONDAY(12, 45)), DEADLINE_CHECK);  // 20:45 MYT: a same-day test start
  assert.equal(DEADLINE_CHECK, "deadline_check.yml");
});

test("Cloudflare's 16:05 start dispatches the 16:00 check on main, and logs its link", async (t) => {
  const { calls, fetchFn } = fakeGitHub(ANSWERS);
  t.mock.method(globalThis, "fetch", fetchFn);
  const lines = [];
  t.mock.method(console, "log", (line) => lines.push(line));
  await worker.scheduled({ cron: "5 8 * * MON-FRI", scheduledTime: MONDAY(8, 5) }, ENV);
  assert.equal(calls[2].url, `https://api.github.com/repos/${OWNER}/${REPO}/actions/workflows/deadline_check.yml/dispatches`);
  assert.deepEqual(calls[2].body, { ref: "main" });
  assert.match(lines.join("\n"), /Started the 16:00 check on main: https:\/\/github\.com\/.*\/actions\/runs\/1/);
});

test("the timer starts no workflow but those two", async () => {
  const { calls, fetchFn } = fakeGitHub(ANSWERS);
  await assert.rejects(tick(ENV, fetchFn, NOW * 1000, "deploy_web.yml"), /doesn't start deploy_web\.yml/);
  assert.equal(calls.length, 0);
});

test("the Worker has no web page", async () => {
  const response = worker.fetch(new Request("https://example.invalid/"));
  assert.equal(response.status, 404);
  assert.equal(await response.text(), "Not found");
});

test("the entry file exports only its handler, or Cloudflare refuses to start it", () => {
  // The first version also exported the names these tests use. Node allows
  // that, but Cloudflare's runtime then refuses to start the Worker.
  assert.deepEqual(Object.keys(entry), ["default"]);
  assert.deepEqual(Object.keys(worker).sort(), ["fetch", "scheduled"]);
});
