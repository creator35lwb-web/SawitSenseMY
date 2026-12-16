# Reasoning Log: the timer's first real start, and its key (16 Dec 2026)

**Agent:** SS (Claude Code) · **Date:** 16 Dec 2026, evening
**Related:** handoff `.macp/handoffs/20261216_SS_timer-key.md`, #74, #73, D37, D38, K31, K32

## Why a test start the same evening
- K31 went unnoticed for five days because nothing checked the Worker where it really runs. An extra start uses Cloudflare's own timer, runtime and secrets, so it tests everything the daily start does.
- It paid off at once: the Worker starts now, and the next fault, K32, showed itself that evening and not at 11:50 the next day.
- After 16:00 the watch checks once and stops, so a test start changes nothing on the site.

## The 18:40 start
- SS told Alton it couldn't say whether the start was too soon for Cloudflare's network or the timer had failed. The log listener had lost its connection at about 18:41.
- The 19:10 start ran 47 seconds after its minute. If the 18:40 one did too, it ran just as the connection dropped, and it would have failed in the same way. That is likely, not proven.
- For the 19:10 start SS left 24 minutes, and wrote it with weekday names like the real ones.

## Why send the key from its file
- The file worked on 11 Dec, and the pasted copy didn't. Pasting again could have lost the same part, because nobody knows what went wrong the first time.
- `wrangler secret put` reads the value from the file and keeps its line breaks. The key goes from the disk to Cloudflare, without passing through the clipboard or this conversation.
- SS set itself the rule that Alton enters the secrets. This way SS runs the command, so Alton is asked first. SS still never opens the file.
- A new key was needed because Alton had deleted the old file on 11 Dec, as the guide says. Alton deleted the old key as well, so whatever the old secret held is useless now.
- SS sent the Client ID again too. If the two values had been swapped on 11 Dec, the error would have been the same, and only the key would have been put right.
- **The result:** the Worker signed in with the new key at its next start, 20:45 MYT, and started the watch. `timer/README.md` now gives this way only.

## What SS should have done on 11 Dec
- SS took two signs as proof that weren't: the deploy succeeded, and both secrets were listed by name. The handoff of that night did say that the first scheduled run would test the rest, but the next weekday was three days away, and then nobody looked until 16 Dec.
- One extra start that night would have shown K31, and after its fix K32. Step 5 of the guide now asks for one after every change.

## Not done: a Worker that accepts a key without its first and last lines
- It might have made the stored value work without a new key. But nobody knows what the secret holds, so it would be a guess, and it would hide a wrong paste next time.

## Fewer permissions
- On 11 Dec Wrangler asked for its full list, about 30 permissions, and SS had to look up the account's ID from a debug log. With `--scopes` it asks for 4, and they were enough to deploy, to list the secrets' names and to read the log.
- `WRANGLER_WRITE_LOGS=false` keeps Wrangler from writing log files, so nothing about the account stays on the disk.

## The `preview_urls` warning
- Before uploading, Wrangler warned that the setting would change from off to on. Its code compares with its own default there. The step that sets it sends no value, and it warns again if Cloudflare's answer differs. That second warning didn't appear, so the setting stayed off.
- Writing `preview_urls = false` settles it whatever Wrangler's defaults are.
