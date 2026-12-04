# Home: just you and friends

For one person, or a few friends, playing on a spare PC, a virtual machine or WSL on Windows. The server stays private. Nothing is opened to the internet, and there is nothing to look after day to day.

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
