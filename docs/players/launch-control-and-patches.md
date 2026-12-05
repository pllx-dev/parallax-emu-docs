# Launch Control and patches

For players. **Launch Control** is the Parallax EMU app for Windows that will set up your EverQuest client for a Parallax EMU server, keep it patched and launch it.

> **Coming soon:** Launch Control isn't released yet. Until it is, players set up the client by hand (see [Until Launch Control is out](#until-launch-control-is-out)). This page describes how it is designed to work. Don't look for downloads yet.

## What you need

- Your own EverQuest client. Parallax EMU never ships or downloads original EverQuest game files.
- A Windows PC.
- Launch Control *(coming soon)*.

## What a patch is

A **patch** is the small set of files a Parallax EMU server needs on your computer, beyond the normal client:

- spell and string changes (for example, custom spell names);
- user interface files;
- maps;
- our own small add-on files.

A patch never contains an **original EverQuest client file**, whether changed or unchanged. It contains only files the project made itself.

## How patching works

1. **You choose a client.** You point Launch Control at an EverQuest client folder.
2. **It makes its own copy.** Launch Control works on its own copies of the client, one per character you want to play at once. It never patches the folder you pointed it at.
3. **It reads the patch list.** The patch server publishes a list (a "manifest") of every file in the current patch, with each file's size and a checksum (SHA-256).
4. **It downloads and checks.** Each file is downloaded over HTTPS and checked against its size and checksum. A file that doesn't match is thrown away and never used.
5. **It keeps versions.** Each patch version is published once and never changed. If a new version causes problems, the project can point the list back at the previous version.
6. **It launches.** It sets the client's login server for you and starts the game.

## What it touches, and what it never touches

| Launch Control... | |
|---|---|
| Writes into | Its own copies of the client, and its own settings folder |
| Changes | Only the files the patch list names, plus the login server setting (`eqhost.txt`) in its copies |
| **Never touches** | The client folder you pointed it at, and any client you use for the official live game |
| **Never sends** | Your EverQuest files or your passwords to the project |

> **Keep your live game separate.** If you also play the official game, never point Launch Control at that install, and never copy patch files into it. Make a separate copy of the client for emulator servers.

## Until Launch Control is out

Make a separate copy of your client folder for Parallax EMU. In that copy, edit `eqhost.txt` as your server's admin tells you:

```ini
[LoginServer]
Host=203.0.113.25:5999
```

Use port 5999 for the RoF2 client, or 15900 for the ToB client. The address comes from your server's admin.

Without the patch, the game still works. Custom spell names and UI changes just won't show.

## If something goes wrong

- **Launch Control says a file failed its check:** it threw the file away. Try again later. If it keeps failing, tell the server's admin.
- **The game looks wrong after an update:** the project can roll the patch back to the previous version. Launch Control picks that up on its next check. *(Not built yet; how the rollback reaches your PC will be documented when Launch Control is released.)*
- **Can't log in:** see [Troubleshooting](../troubleshooting.md).
