# Home lab

For someone with a home server, a NAS that runs virtual machines, or a Proxmox box, who wants an always-on server that friends can reach from their own homes. The server runs its **own login server** and its own world.

Do the [Home guide](home.md) first. This guide adds what it takes to let players in from outside.

> **Coming soon:** the installer's Home lab setup. It will be able to create the server as a Proxmox container or VM, back up to a NAS or Proxmox Backup Server, and show a UPS panel in the Dais. None of this is released yet.

## What you need and why

| Piece | Why you need it | Without it |
|---|---|---|
| **A Linux machine that stays on** (a home server, a NAS that runs VMs, or a Proxmox container or VM) | The server must be up whenever friends want to play. | The server is only there while your PC is on. |
| **Docker or native** | *Native* is simplest on a VM or container used only for this. *Docker* is easier to move or rebuild. The installer will pick one. | The installer's pick is fine. |
| **A fixed address at home** | Your router's port forwards point at it. | The forwards break when the address changes. |
| **Router port forwards** (UDP 5999, 15900, 9000, 7000-7400; optionally 7778) | Players from outside reach the login server, the world, the zones and chat through them. | Outside players can't connect, or get stuck at the step whose port is missing. |
| **Your home's public address** (and no CGNAT) | Players outside connect to it, and the server must announce it. | Forwards can't work behind CGNAT. Use the VPS option instead. |
| **Your own login server** | It lists your server and checks players' names and passwords. | Nobody can log in, unless you [join a public login server](join-login-server.md). |
| **The Dais** | Settings such as Public Address, plus restarts and logs, from your browser. | You'd edit config files by hand. |
| **Launch Control and the patch** *(coming soon)* | Sets players' clients up for your server, with the Parallax EMU client files. | Players edit `eqhost.txt` by hand. Custom spell names and UI changes won't show. |
| **MacroQuest and RGMercs** *(optional)* | Extra automation for players who want it. | Nothing is lost. |

## How a player reaches your server

A player's client makes three kinds of connection, all over **UDP**:

1. To the **login server**, to sign in and see the server list.
2. To the **world server**, to pick a character.
3. To a **zone**, one for each zone they enter.

If the chat service is reachable, it also connects there for chat channels and in-game mail.

Each of these needs a port forward on your router. If any one is missing, the player gets stuck at that step (see [Troubleshooting](../troubleshooting.md)).

## 1. A fixed address at home

The server needs an address on your home network that never changes, so your router's forwards keep pointing at it. Use a DHCP reservation or a static address, as in the [Home guide, step 2](home.md#2-give-the-server-a-fixed-address). Here the server is `192.0.2.10`.

## 2. Forward the game ports

In your router or firewall, add a **port forward** (some routers call it "virtual server" or "NAT rule") for each line below. Each one goes to the server's home address, with the same port number on both sides and the protocol set to **UDP**.

| Ports (UDP) | What it is | Needed when |
|---|---|---|
| 5999 | Login server, RoF2 clients | Your own login server takes outside players |
| 15900 | Login server, ToB clients | Your own login server takes outside players |
| 9000 | World server | Always |
| 7000-7400 | Zones | Always. It must match **Zone Port Range Start/End** in the Dais (**Server Config → Zone Server**). |
| 7778 | Chat channels and in-game mail | You want outside players to have chat channels and mail |

**Never forward these.** They are for you, not for players:

- SSH (TCP 22)
- the Dais (TCP 3000)
- the database (TCP 3306)
- the TCP ports the server programs use to talk to each other (5998, 6000, 9000, 9001)

To manage the server from outside, use a private VPN such as Tailscale or WireGuard. Don't open a port for it.

If the server itself runs a firewall, allow the same UDP ports there too.

## 3. Tell the server its public address

Find your home's public internet address. Your router's status page shows it as the "WAN" or "Internet" address. In this guide it is `203.0.113.25`.

In the Dais, open **Server Config → World Server → Networking**:

- **Public Address:** your home's public address, `203.0.113.25`.
- **Local Address:** the server's home address, `192.0.2.10`.

If chat should work from outside, open **Server Config → UCS** and set **Host** to the same public address.

Click **Save**, then restart the server from the Dais.

Two things to check with your internet provider:

- **Does your public address change?** Many home lines get a new address now and then. When it changes, update **Public Address** and tell your players. A fixed address from your provider avoids this. Whether the game accepts a DNS name in place of an address hasn't been tested yet, so these guides don't rely on dynamic DNS.
- **Are you behind CGNAT?** Compare the WAN address on your router with the address a "what is my IP" website shows. If they differ, or the router's WAN address starts with anything from 100.64 to 100.127, your provider shares one address among many homes. Port forwards can't work then. Use [the VPS option](#the-through-a-vps-option) below, or ask your provider for a public address.

## 4. What players put in `eqhost.txt`

- **Players outside your home:** `Host=203.0.113.25:5999` (RoF2) or `Host=203.0.113.25:15900` (ToB).
- **Players inside your home:** the home address, `Host=192.0.2.10:5999`. Many home routers can't loop a connection from inside back to their own public address.

## 5. Test from outside

Ordinary online port checkers test TCP. They can't tell you whether a UDP game port works, so test with the game itself:

1. Take a laptop with the game client off your home network, for example onto a phone's hotspot. Don't use the home Wi-Fi.
2. Set `eqhost.txt` to the public address.
3. Log in. If your server shows in the list, the login port works.
4. Pick the server and reach character select. That proves the world port and **Public Address**.
5. Enter the world, then zone at least once. That proves the zone ports.
6. Join a chat channel (`/join test`). That proves the chat port.

If a step fails, [Troubleshooting](../troubleshooting.md) says which setting to look at.

## The "through a VPS" option

If you can't or don't want to open ports at home (CGNAT, a router you don't control, or you'd rather not expose your home address), you can rent a small VPS and let it carry the game traffic:

- The VPS and your home server join the same private VPN.
- Players connect to the VPS's public address.
- The VPS forwards the game's UDP ports over the VPN to your home server.
- Nothing is opened on your home router, and players never see your home address.
- **Public Address** on your server is set to the VPS's address.

> **Coming soon:** a tested, step-by-step relay setup, which the installer will configure for you. Until it is released, this page describes the idea only. The VPS should still follow the [public server security rules](public-vps.md): only game UDP ports open, admin through the VPN.

## Next

- Making the server public for anyone: [Public server on a VPS](public-vps.md).
- Listing it on someone else's login server instead of running your own: [Join a public login server](join-login-server.md).

## Prompted runbook: let your AI assistant walk you through this guide

Copy everything in the box into your own AI assistant (any chat assistant will do). Then paste your machine's details and this page's text where the box says `[PASTE: ...]`.

```text
You are my setup assistant for a Parallax EMU server (an EverQuest emulator server built
on EQEmu). Walk me through the guide "Home lab" on my own machine, one step at a time.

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

What I want: an always-on server at home that friends can reach from their own homes.

Go through these steps with me, checking each one before the next:
1. Read my machine details and tell me whether the machine fits the guide. Say what doesn't fit.
2. Help me confirm the server's fixed home address.
3. Help me check for CGNAT: compare my router's WAN address with what a "what is my IP" site shows. If I'm behind CGNAT, stop and explain the VPS option, which is "Coming soon".
4. List exactly the port forwards from the guide's table for my router. I set them up myself; ask me to confirm each one is UDP and points at the server.
5. If the server runs a firewall, show me the commands to allow only the guide's UDP ports, one at a time.
6. Walk me through the Dais settings: Public Address, Local Address and, for chat, the UCS Host.
7. Help me test from outside in the guide's order: login, server list, character select, entering the world, zoning, a chat channel. Tell me which port or setting to check at the first failure.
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
