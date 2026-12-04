# Parallax EMU server guides

Parallax EMU is an EverQuest emulator server. It is built on [EQEmu](https://github.com/EQEmu/EQEmu), the open-source server that the EverQuest emulator community has developed for more than twenty years. Parallax EMU adds three things on top:

- **Eras.** You pick how far the world has grown: Classic, then Kunark, Velious, Luclin, the Planes of Power, Legacy of Ykesha and Lost Dungeons of Norrath. Zones, items, spells and AAs follow the era you choose.
- **Mercs** *(being built)*. Hire a companion of any race and class to fill out a small group.
- **The Dais.** A control panel in your web browser. You can start and stop the server, read the logs, change the era and switch features on and off without editing files. The Dais is built on [Spire](https://github.com/EQEmu/spire), EQEmu's own web admin tool.

Players connect with their own EverQuest client. Parallax EMU serves two client versions: **RoF2** (Rain of Fear 2, the client most EQEmu servers use) and the newer **ToB** client.

## What works today, and what is coming soon

These guides are written ahead of the first public release, so you can see how setup will go and plan your network now. Each guide labels its steps:

- Steps with no label work today with any EQEmu server, Parallax EMU included: router ports, addresses and the login server settings.
- Steps marked **Coming soon** describe pieces that are not released yet. Don't try them until the label is gone.

> **Coming soon:** the one-line installer (a single command you paste into a fresh Linux machine) and the Dais first-run wizard (server name, era, admin account, backups). Until they are released there is no public way to install Parallax EMU. Watch this site for the release.

## Pick your setup

| Setup | For | In short |
|---|---|---|
| [Home: just you and friends](setups/home.md) | One person or a few friends, on a spare PC, a virtual machine or WSL on Windows | Private. Nothing is opened to the internet. Friends join over your home network or a private VPN. |
| [Home lab](setups/home-lab.md) | Someone with a home server or Proxmox who wants an always-on server | Your own login server and world, reachable from outside through a few router port forwards, or through a rented VPS so you open nothing at home. |
| [Public server on a VPS](setups/public-vps.md) | Running a server for the public | Only the game's ports face the internet. Web pages go through a proxy, and admin goes through a private VPN. |

Already have a server and just want it listed on someone else's login server? See [Join a public login server](setups/join-login-server.md).

Not sure? Read [Which setup?](setups/index.md). Something not working? Go to [Troubleshooting](troubleshooting.md).

## Built on the work of others

Parallax EMU would not exist without EQEmu, Spire, the ProjectEQ database and MacroQuest. See [Credits](credits.md).

EverQuest is a registered trademark of Daybreak Game Company LLC. Parallax EMU is a free fan project. It is not affiliated with or endorsed by Daybreak. You need your own EverQuest client to play.
