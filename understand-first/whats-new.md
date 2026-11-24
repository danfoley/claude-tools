## 0.15.0
- New off switch: turn understand-first off completely without disabling the plugin, from the Settings screen in the viewer or with `/understand-first:menu off`. While off it loads no rules or skill context, shows no status line or update notice, syncs nothing, and never asks you to turn it back on. The viewer keeps running so you can turn it on again there, or with `/understand-first:menu on`. The switch takes effect from the next session.

## 0.14.5
- The session start hook no longer exits when the status line script is missing on bash 5.2 (Ubuntu 24.04), which made the hook-version tests fail on GitHub but pass on a Mac.

## 0.14.4
- The Languages screen no longer comes up blank when the viewer server was started before an update and is older than the page. It now says so and tells you to restart the viewer.

## 0.14.3
- An example whose language can't be told from its file ending, such as `composer.json` or a GitHub workflow `.yml`, is now looked up on the web: Claude finds what reads the file and records that language or tool (for example PHP or GitHub Actions), cross-checks it against the example, and asks you when it is not sure. The warning at session start now says so.
- Format endings such as `.json`, `.yaml` and `.toml` are never tagged automatically, and a test fails if one is added.

## 0.14.2
- The Languages screen now lists, under each concept, the examples written in the selected language, each with where it was used and its code block. Each example records its language on a `lang:` line, which Claude writes for every new example.
- At session start, examples that have a code file but no `lang:` line are tagged automatically from the file ending (.php, .py, .ts, .js, .sh, .go and so on), after a backup. Examples it cannot tag are flagged to Claude so it can add the language.

## 0.14.1
- Session start now warns Claude when a concept has an "applied in" line for a language that is missing from the code dial, so the language gets added at rung 1 and shows up in the viewer.

## 0.14.0
- Your ledger, work log and events are backed up before any sync overwrites them, and at every session start (newest 10 of each kept in the backups folder next to the ledger).
- Sync no longer replaces your files with an empty or much smaller copy from the backend, and no longer pushes an empty or much smaller local file. It tells you instead.
- A lost or damaged sync history no longer duplicates your events or loses local work: the old file is saved and you are told.
- The session start pull gives up after 15 seconds instead of hanging.
- Saving a file no longer fails or loses data when two things write at the same moment, and logging an event now appends to the log instead of rewriting it. Windows line endings and bytes that are not valid text survive a save.
- A viewer on another port can no longer stop or replace your real viewer, and the viewer keeps updating itself after an old plugin folder is deleted. Bad numbers or odd lines in your files no longer crash the page.
- The sync lock, schedule and sync history are safer when two things run at once, and secrets in storage settings are hidden.
- The stats export, status line and session start handle a byte order mark, Windows line endings and one-line plugin files.
- The rules now say how to rename a concept without orphaning the work log, how to write events safely, and that nothing is committed or pushed before you have explained the change back.
- Turning storage off now forgets what was synced, so a new backend receives everything.

## 0.13.0
- Session start now gives Claude a short summary of your ledger (each concept with its status) instead of the whole file, kept under the 10,000 character limit on hook output so it is never cut off. Claude opens the full entry when a concept comes up.
- A ledger that exists but cannot be read, or a summary that fails, no longer makes Claude start a fresh ledger or paste the whole file.
- Odd characters (control characters, a byte order mark, Windows line endings, a capitalised status) in the ledger no longer break the session start.

## 0.12.0
- "Where in the code" now shows the real code as a block with line numbers and the key lines marked. The explanation sits under the block, not inside it. Examples recorded before this keep the old text-only box.
- New Docs tab in the viewer: what you can say ("I don't know", "skip the gates" and more) and the slash commands, at a glance.

## 0.11.2
- The session start line has a blank line above it.

## 0.11.1
- The session start line is now in bold and color so it stands out from other plugins' startup output. Set NO_COLOR to turn color off.

## 0.11.0
- The viewer now updates itself. Within about 30 seconds of a plugin update the running viewer restarts on the new version, and an open page reloads.
- The viewer has a lightbulb icon in the browser tab.

## 0.10.0
- New Projects screen: pick any PR, ticket or project and see the problem, what was done, the skills used with your current level in each, and the decisions behind it.
- Examples are one line each. Open one to see what it is, where in the code (now a code block with a Copy button) and why.
- Stats groups concepts by status and activity by day. The status counts are the filters.
- The page is wider, and the code dial shows all four rungs with their names.
- Every session start says "Running understand first at level N, view is here" with the viewer address.
- After an update, the next session start also shows what changed, like this.
