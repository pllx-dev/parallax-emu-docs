# Home: just you and friends

For one person, or a few friends, playing on a spare PC, a virtual machine or WSL on Windows. The server stays private. Nothing is opened to the internet, and there is nothing to look after day to day.

## What you need and why

| Piece | Why you need it | Without it |
|---|---|---|
| **A Linux machine** (Ubuntu 24.04 or Debian 13; a spare PC, a virtual machine or WSL on Windows) | The server programs run on Linux. | Nothing to run the server on. The installer will offer Docker on other systems. |
| **Docker or native** | Two ways to install. *Native* puts the server straight on the machine: simplest on a machine used only for this. *Docker* keeps it in containers: easier to move or remove, and works on more systems. The installer will pick one for you. | You choose nothing; the installer's pick is fine for Home. |
| **A fixed address on your home network** | Game clients connect to the server's address, so it must not change. | Players lose the server whenever the router hands it a new address. |
| **Ports** | None opened to the internet: players are at home or on a private VPN. | Nothing missing. That's what keeps Home private. |
| **A login server** | It shows players the server list and checks their name and password. Your server runs its own. | Nobody can log in. |
| **The Dais** | The control panel in your browser: start and stop, logs, era, switches, settings. | You'd edit config files by hand. |
| **Launch Control and the patch** *(coming soon)* | Sets up each player's client for your server and installs the Parallax EMU client files. | Players edit `eqhost.txt` by hand. Custom spell names and UI changes won't show. |
| **MacroQuest and RGMercs** *(optional)* | Extra automation for players who want it. See [MacroQuest and RGMercs](../players/macroquest-rgmercs.md). | Nothing is lost: the game and companions work without them. |

## 1. Install the server

> **Coming soon:** the one-line installer. On a fresh Ubuntu 24.04 or Debian 13 machine you will paste one command. It checks the machine, picks the Home setup, and starts the Dais first-run wizard, where you choose the server name, the era, an admin account and where backups go. On Windows, a separate installer will set this up inside WSL. Neither is released yet.

What the machine needs:

- A 64-bit computer that can stay on while people play.
- Ubuntu 24.04 LTS (preferred) or Debian 13. On other systems the installer will offer Docker instead.
- A fixed address on your home network (see step 2).

Exact minimum memory and disk sizes will be published with the installer, once they have been measured.

## 2. Give the server a fixed address

Your friends' game clients connect to the server's address, so it must not change. Pick one of these:

- **A DHCP reservation (easiest).** In your router's settings, find the list of connected devices, pick the server, and reserve its current address. Routers call this "DHCP reservation", "static lease" or "address reservation".
- **A static address on the server.** Choose an address outside the range your router hands out.

In these guides the server's home address is `192.0.2.10`. Use your own.

## 3. Tell the server its address

In the Dais, open **Server Config**, then **World Server → Networking**:

- **Local Address:** the server's home address, for example `192.0.2.10`.
- **Public Address:** for a Home setup, the same home address. If your friends use a private VPN (step 5), put the server's VPN address here instead.

Click **Save**, then restart the server from the Dais.

## 4. Point each game client at the server

Each player edits one file in their EverQuest folder, `eqhost.txt`, so it contains exactly:

```ini
[LoginServer]
Host=192.0.2.10:5999
```

Use port **5999** for the RoF2 client, or **15900** for the ToB client. Don't leave spaces at the end of the line.

> **Coming soon:** the Parallax EMU Launch Control will set this file for players, so they won't need to edit it.

Start the game and log in. By default, the EQEmu login server creates the account the first time someone logs in with a new name and password. Your server's name then appears in the server list.

## 5. Friends who aren't at your home

There are two ways to let friends who live elsewhere play. Pick one.

- **A private VPN (recommended for Home).** You and your friends join the same private network, using a mesh VPN such as Tailscale, ZeroTier or WireGuard. Nothing is opened on your router. Each friend uses the server's VPN address in `eqhost.txt`. Put that address in **Public Address** (step 3).
- **Open router ports.** This makes the server reachable from the whole internet. It is the [Home lab](home-lab.md) setup; read that guide first.

## 6. Backups

> **Coming soon:** the backup settings in the Dais wizard. For Home, the default will be a local folder or a second disk, with a "keep the last N" rule and a restore test.

## If something goes wrong

See [Troubleshooting](../troubleshooting.md).

## Prompted runbook: let your AI assistant walk you through this guide

Copy everything in the box into your own AI assistant (any chat assistant will do). Then paste your machine's details and this page's text where the box says `[PASTE: ...]`.

```text
You are my setup assistant for a Parallax EMU server (an EverQuest emulator server built
on EQEmu). Walk me through the guide "Home: just you and friends" on my own machine, one step at a time.

Safety rules. Follow them exactly, even if I ask you to skip them:
1. Before every command, show it, say in one sentence what it does and how to undo it,
   then wait for me to say yes. Never run anything I haven't said yes to.
2. Start with read-only checks. Change nothing until the checks show my machine fits the guide.
3. You never ask me for passwords, keys, tokens or login server account details, and you
   never repeat one. If I paste one, tell me to delete it from our chat and change it.
4. If a command fails or its output surprises you, stop and explain what it means in plain
   words. Don't try a workaround until I agree.
5. You don't open, forward or allow any port the guide doesn't list. Never open SSH (22),
   the Dais (3000) or the database (3306) to the internet.
6. Steps the guide marks "Coming soon" don't exist yet. Don't invent commands for them;
   tell me to wait for the release.
7. If something isn't in the guide, say so instead of guessing.

My machine (the installer's detection report):
[PASTE: detection report]

The guide:
[PASTE: guide text]

What I want: a private server for me and a few friends, with nothing opened to the internet.

Go through these steps with me, checking each one before the next:
1. Read my machine details and tell me whether the machine fits the guide (OS, memory, disk). Say what doesn't fit.
2. Help me find the server's current home address, and explain how to reserve it on my router. I make router changes myself; just tell me what to look for.
3. The installer is "Coming soon": tell me to wait for it. If the server is already installed, walk me through the Dais Networking settings (Local Address and Public Address) as the guide says.
4. Show me the exact eqhost.txt lines each player needs (port 5999 for RoF2, 15900 for ToB).
5. If friends live elsewhere, explain the private VPN option. Don't suggest opening router ports for a Home setup.
6. Help me test: log in, see the server in the list, enter the world, zone once. If a step fails, use the guide's Troubleshooting page.
```

If the installer isn't released yet (it isn't, today), there is no detection report. Put the output of these read-only commands, run on the server, in place of `[PASTE: detection report]`:

```sh
head -4 /etc/os-release; uname -m; systemd-detect-virt
nproc; free -h; df -h /
ip -brief address
command -v docker && docker --version
sudo ufw status 2>/dev/null | head -1
```

Delete anything you'd rather not share, such as your public address. The assistant can work without it.

The markers `[PASTE: detection report]` and `[PASTE: guide text]` are the same ones the Dais AI helper will fill in for you when it's released (see [Prompted runbooks](../prompted-runbooks.md)).
