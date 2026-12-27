// SawitSenseMY's outside timer (D37, #61): a Cloudflare Worker.
//
// GitHub drops most of this repository's scheduled runs (K29). On 11 Dec 2026,
// the midday watch's first weekday, it ran none of the watch's 11 starts. A
// run started by request (a dispatch) starts at once, so Cloudflare runs this
// Worker on a Cron Trigger (wrangler.toml), and the Worker does one thing: it
// asks GitHub to start a workflow on `main`. At 11:50 and 13:50 MYT that is the
// midday watch (.github/workflows/midday_watch.yml); at 16:05 it is the 16:00
// check (deadline_check.yml, D40). They do the rest, tested, in this
// repository. The scraper stays the only writer.
//
// It signs in as a GitHub App, and asks only for Actions in this repository.
// Its two settings are Cloudflare secrets, never files here (README.md):
//   GITHUB_APP_CLIENT_ID    the app's Client ID
//   GITHUB_APP_PRIVATE_KEY  the app's private key: the .pem file GitHub gives
//
// It has no web page: `fetch` answers 404, and wrangler.toml turns off its
// workers.dev address.
//
// This file exports only the handler. Cloudflare's runtime refuses to start a
// Worker whose entry file exports anything else, such as a constant. The first
// version, deployed on 11 Dec 2026, also exported four names for the tests, and
// none of its starts reached GitHub. What it does is in start_watch.mjs.
//
// Author: SS (Claude Code), Dec 2026

import { tick, workflowFor } from "./start_watch.mjs";

export default {
  async scheduled(controller, env) {
    console.log(`Cron "${controller.cron}", due ${new Date(controller.scheduledTime).toISOString()}`);
    // The JWT is timed by the clock now; the workflow by the start Cloudflare meant.
    await tick(env, undefined, Date.now(), workflowFor(controller.scheduledTime));
  },
  fetch() {
    return new Response("Not found", { status: 404 });
  },
};
