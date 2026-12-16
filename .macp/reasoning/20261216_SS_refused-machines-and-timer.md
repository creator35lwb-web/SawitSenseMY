# Reasoning Log: the refused machines and the timer that didn't start (16 Dec 2026)

**Agent:** SS (Claude Code) · **Date:** 16 Dec 2026
**Related:** handoff `.macp/handoffs/20261216_SS_refused-machines-and-timer.md`, #74, D37, D38, K30, K31

## From "some machines" to "Amazon's cloud"
- **The first reading was too vague.** Runs minutes apart got different answers from MPOB, so SS concluded that MPOB refuses some of GitHub's machines, about 4 in 10. The fix that followed from it was to pass the job to a new machine until one gets through. SS built that, with tests.
- **Testing it on GitHub showed it was wrong.** Of 10 machines started at once, MPOB refused 9. At that rate, ten tries in a row fail about one time in three. The same test also printed where each machine was, and the accepted one was the only one that answered as a Microsoft machine.
- **The log had said it all along.** *Set up job* names each machine's region and cloud. SS had noted earlier in the day that the logs don't show this. They do. With that line, 82 past runs could be sorted without asking MPOB anything, and the line was exact: 11 of 40 refused on AWS, 0 of 42 on Azure.
- **The lesson:** "some of them" is a sign that the cause isn't found yet. Compare a good and a bad run line by line before building around the difference.

## Why ARM machines (D38)
- **What GitHub says:** standard 2-core and 4-core Linux machines may run on AWS or Azure; Windows machines don't take part. Nothing names ARM. In GitHub's public image templates (`actions/runner-images`, read on 16 Dec), only the ordinary Ubuntu 24.04 and 26.04 have an Amazon build. The ARM ones are built for Azure only. An `amazon-ebs` source in `build.ubuntu-24_04-arm64.pkr.hcl` would be the early sign of a move.
- **What the tests say:** 25 of 25 ARM machines were on Azure. If ARM shared the ordinary type's mix, about half AWS, that would be a 1 in 30 million chance.
- **`ubuntu-22.04`** was on Azure too, but GitHub retires it on 17 April 2027, with days of planned failures in March and April.
- **`ubuntu-slim`** has one core and stops a job after 15 minutes. The watch may wait more than 5 hours.
- **Windows** is the only type the docs exclude by name. The workflows' steps are Bash scripts written for Linux, so it is a bigger change. It is the fallback.
- **The packages:** the lock file holds the hashes of every file of each release, ARM's included. CI's backend job moves to ARM as well, so a package without an ARM build fails on the pull request and not in the scraper.

## Why not keep the hand-over as a safety net
- It adds two steps and an input to two workflows, and a condition to every later step, one of them the step that writes to `main`. Nothing would use it today.
- If GitHub moves ARM to AWS, the alert fires and now says where to look. The change after that is one line.

## Is it right to step around a refusal?
- MPOB refuses the connection itself, before any request. So it can't know it is SawitSense, whose requests carry its name and address. It looks like a rule about Amazon's network, perhaps against bots in general. Why MPOB has it isn't known.
- The change puts the scraper back where it ran until 28 Oct. It doesn't hide anything, and it asks MPOB for no more than before.
- If MPOB ever refuses SawitSense itself, the answer is to ask MPOB, not to look for another way in.

## The timer (K31)
- **Why the tests passed:** they import the Worker in Node, and Node lets a module export anything. Cloudflare calls the entry file's exports, so it accepts only handlers and functions there. The deploy reported success, and SS took that as proof that it starts.
- **Why step 2 passed on 11 Dec:** `try_once.mjs` runs the same code in Node. It proved the GitHub side and said nothing about Cloudflare's. The handoff of 11 Dec said so, but SS could have run Cloudflare's runtime locally that night.
- **The fix:** the entry file holds the handler and nothing else. The test checks its list of exports.
- **No runtime test in CI.** It would mean downloading Cloudflare's runtime for every pull request, in a part of the project that has no packages. The unit test covers this mistake, and the README asks for one run in the real runtime before a deploy.
- **What isn't proven:** the Worker's log on Cloudflare hasn't been read. The local runtime and the 6 missed starts agree, but the next real start is the proof.

## Corrections to what SS said earlier
- "About 4 in 10 machines" was the share over the week's runs. At one moment it was 9 in 10. The share depends on where GitHub has room.
- 11 Dec wasn't a holiday for MPOB: it has a price, published late.
- GitHub's starts of the watch on 15 and 16 Dec were roughly 10 to 20 hours late. Which slot each belongs to isn't shown, so no exact figure is possible.
