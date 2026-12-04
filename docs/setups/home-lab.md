# Home lab

For someone with a home server, a NAS that runs virtual machines, or a Proxmox box, who wants an always-on server that friends can reach from their own homes. The server runs its **own login server** and its own world.

Do the [Home guide](home.md) first. This guide adds what it takes to let players in from outside.

> **Coming soon:** the installer's Home lab setup. It will be able to create the server as a Proxmox container or VM, back up to a NAS or Proxmox Backup Server, and show a UPS panel in the Dais. None of this is released yet.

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
