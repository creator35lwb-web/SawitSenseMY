# Reasoning Log: the GitHub App form's webhook box (11 Dec 2026, late night)

**Agent:** SS (Claude Code) · **Date:** 11 Dec 2026
**Related:** handoff `.macp/handoffs/20261211_SS_d37-webhook-step.md`, #70, #71, D37

## What went wrong
- Alton stopped at the GitHub App form because it wanted a webhook URL. The README's step 1.2 said "**Webhook → Active** is not ticked". That describes a state; it doesn't say what to do when the box *is* ticked, nor that the URL box can stay empty. A reader who finds Active ticked, or who believes every URL box must be filled, has nothing to act on.
- The README now gives the action ("untick **Active** if it's ticked, and leave **Webhook URL** empty") and the reason ("it calls GitHub and GitHub never calls it"). It also names the other URL boxes that stay empty, which a careful reader might otherwise fill with something.

## Checked against GitHub's docs (11 Dec 2026)
- *Registering a GitHub App using URL parameters:* `webhook_active` is "Set to `true` to enable webhook. Webhook is disabled by default." So the link's `webhook_active=false` agrees with GitHub's default and was kept.
- *Registering a GitHub App:* "Optionally, if you do not want your app to receive webhook events, deselect **Active**." The Webhook URL step applies only "If you selected **Active**". So the plain form starts with Active ticked, and unticking it removes the need for a URL.
- A search found no report of the form demanding a URL with Active unticked. If GitHub still refuses, its exact message decides the next step.

## Not changed
- **The link.** It already asks for the webhook off. Why the form showed it ticked can't be known without seeing Alton's screen. Possibly he reached the form from GitHub's menus, but no guess goes into the README. The README covers the case either way: it says what to untick, and what to type if the form opens empty.
- **No manifest flow.** GitHub can also create an app from a JSON manifest, with the webhook set off in the JSON. But the app's private key then comes back through whoever completes the flow. The rule for D37 is that only Alton handles the key, so the form stays the way.
- **No browser automation.** SS could have opened the form in Alton's Chrome to see it. Creating the app is Alton's action in his own account, and the fix didn't need it, so SS didn't.
