# MacroQuest and RGMercs

For players. Both are **optional**. You can play Parallax EMU, companions included, without either.

## What they are

- **[MacroQuest](https://github.com/macroquest/macroquest)** is a long-running, open-source add-on platform for the EverQuest client: extra windows, scripting and plugins.
- **[RGMercs](https://github.com/DerpleDude/rgmercs)** is a Lua script for MacroQuest that plays characters for you: buffs, heals, mezzes, assists and follows. It's popular for running several characters at once.

Both are community projects. Parallax EMU builds on them, and thanks their authors.

## Are they allowed?

Yes. MacroQuest and RGMercs are allowed on Parallax EMU servers run by the project. Other server admins set their own rules, so check with yours.

You don't need them for companions. Every companion order is a plain in-game command, such as `/say mercs follow`, `/say mercs assist` or `/say mercs heal me`, which you can put on a social button.

## Installing them

> **Coming soon:** Launch Control will install the Parallax EMU build of MacroQuest and RGMercs for you, if you choose to: the right build for your client (RoF2 or ToB), RGMercs with Parallax EMU class profiles, and the fixes below. Until then, there is no Parallax EMU download for them.

Stock MacroQuest and RGMercs from their own projects work with EverQuest emulator clients, but they don't include the Parallax EMU fixes described below.

## Main assist with companions (Mercs and bots)

RGMercs follows your group's **Main Assist**. When a companion tanks:

1. Open the Group window.
2. Right-click the companion and give it the **Main Assist** role.
3. Keep RGMercs on the group role: `/rgl set UseAssistList off`. Clear any old assist list with `/rgl assistclear`.

**Check:** your characters attack the companion's target. When the companion switches to another mob, they follow it within a few seconds.

## Bard settings

These apply to the Parallax EMU build of RGMercs (coming soon with Launch Control). Its fixes stop a bard from mezzing the main assist's target and from stalling or flickering between mobs.

- **Prioritize Mez** stays on (the default). The bard mezzes loose adds before it goes back to songs and melee.
- **AE mez** needs **Allow Mez Break** on. At the classic eras most bards have no AE mez song anyway, so they mez adds one at a time: about 3 seconds a song, up to 13 adds.
- **Mez waits while the main assist has no target.** That's usually a second or two while a pull comes in. If the tank companion is held or out of range, it never picks a target, so the bard never mezzes.

**If your bard stalls or hops between mobs**, type these as the bard (nothing needs closing):

- `/rgl set PriorityMez off`: songs and melee no longer wait for mez. Undo: `/rgl set PriorityMez on`.
- If it still hops: `/rgl set MezOn off` turns mez off completely. Undo: `/rgl set MezOn on`.

**To report a problem:** before the pull, type `/rgl tempset LogToFile true` and `/rgl tempset LogLevel 5`. Afterwards, send the server's admin the file `logs\RGMercs_<character name>.log` from your MacroQuest folder, with the time it happened. Never send passwords or account details.

## Not proven

- The bard fixes have been checked in game on a test server with the ToB client. They haven't been checked yet with the RoF2 client.
- Installing through Launch Control doesn't exist yet.
