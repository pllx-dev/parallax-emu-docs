# Parallax EMU

**Classic EverQuest zones, with eras you switch yourself, on the modern Tears of Blood client.**

Parallax EMU is a semi-custom EverQuest emulator server. You start the world in Classic and move it on through the later eras when you're ready. It runs on the modern Tears of Blood (ToB) client as well as the older RoF2 client. It adds many quality-of-life touches. You run it all from the Dais, a control panel in your browser, and your players get a web page of their own, the Player Portal.

It's built on [EQEmu](https://github.com/EQEmu/EQEmu), the open-source server the EverQuest emulator community has developed for more than twenty years.

> **Not released yet.** Everything below runs on the project's own test servers. The installer and the player app are **coming soon**, so you can't install Parallax EMU yourself yet. These guides are written ahead of the release.

## What you get

### Classic zones, with era switching

- **You choose the era.** Classic, then Kunark, Velious, Luclin, the Planes of Power, Legacy of Ykesha and Lost Dungeons of Norrath. The operator moves the world forward with one setting, and zones, items, spells and AAs follow the era. *(Working on the test servers.)*
- **Switches that turn off cleanly.** Features such as parcels have an on/off switch. On a test copy, switching parcels off returned the world's data exactly to how it was.

### The modern Tears of Blood client

- **Play on ToB or RoF2.** The same server lets in both clients. *(Working on the test servers.)*
- **Extra space on ToB.** General inventory slots 11 and 12 are open to every player. *(Working on the test servers.)*

### Quality of life

- **The Plane of Knowledge as a hub.** New characters of every race can start in PoK at their class guildmaster. It's a switch. *(Working on a test server.)*
- **Item stacks to 1000.** *(Working on the test servers.)*
- **Bazaar buying from anywhere,** with the goods delivered by parcel. *(Working on the test servers.)*
- **A parcel merchant at every bank.** *(Coming soon: built and proved on a test copy.)*
- **Mercs:** hire a companion of any race and class, and give it orders with plain commands such as `/say mercs follow`. *(Being built: orders already work on a test server.)*

### Great admin in the Dais

- **Server settings in your browser:** start and stop, logs, the era, feature switches, and your own server name and logo. Built on EQEmu's [Spire](https://github.com/EQEmu/spire). *(Working on the test servers.)*
- **Send to a player:** a message alone, or coin and items as a parcel, to any character, from one page. *(Working on a test server.)*
- **Backups and rollback:** era changes are backed up first and can be undone today, using the installer's tools. *(Coming soon: one-click backups and rollback in the Dais.)*

### The Player Portal

Your players get their own web page, served by the Dais. *(Being built.)*

- **Sign-in and their characters.** Player login works on a test server.
- **Research:** look up items, NPCs, zones, spells, drops, merchants and quests, like Allakhazam, but era-aware: it shows only what your server's era allows. *(Item research is being built; the rest is coming soon.)*
- **Character browser:** a character's gear, AAs, skills, and keys and flags, like Magelo. Each player chooses what others can see. *(Coming soon.)*
- **The star chart:** a map of your world's zones and travel routes, boats and ports included, drawn from your own server's data at its era. *(Working on a test server.)*
- **My Mercs** (companions' gear and looks) and **parcels.** *(Coming soon.)*

More on the [Players](players/index.md) page.

## Set up your own server

| Setup | For | In short |
|---|---|---|
| [Home: just you and friends](setups/home.md) | One person or a few friends, on a spare PC, a virtual machine or WSL on Windows | Private. Nothing is opened to the internet. |
| [Home lab](setups/home-lab.md) | An always-on server at home | Your own login server and world, reachable through a few router port forwards, or through a rented VPS. |
| [Public server on a VPS](setups/public-vps.md) | Running a server for the public | Only the game's ports face the internet. Admin goes through a private VPN. |

Also: [Which setup?](setups/index.md) · [Join a public login server](setups/join-login-server.md) · [Prompted runbooks](prompted-runbooks.md) (let your own AI assistant walk you through a guide)

> **Coming soon:** the one-line installer (one command on a fresh Linux machine) and the Dais first-run wizard (server name, era, admin account, backups).

## Play

- [Players](players/index.md): the Player Portal, Launch Control and optional add-ons, in one place.
- [Launch Control and patches](players/launch-control-and-patches.md): how your client gets set up and patched, and why your live game folder is never touched. *(Launch Control is coming soon.)*
- [MacroQuest and RGMercs](players/macroquest-rgmercs.md): optional, and allowed.
- [Troubleshooting](troubleshooting.md): not in the server list, stuck at loading, can't connect from outside.

## Built on the work of others

Parallax EMU wouldn't exist without EQEmu, Spire, the ProjectEQ database and MacroQuest. See [Credits](credits.md).

EverQuest is a registered trademark of Daybreak Game Company LLC. Parallax EMU is a free fan project. It's not affiliated with or endorsed by Daybreak. You need your own EverQuest client to play.
