# Which setup should I pick?

Answer three questions.

1. **Who will play?**
    - Just you, or friends you trust, at your home or on a private VPN: start with [Home](home.md).
    - Anyone on the internet: you want [Public server on a VPS](public-vps.md).
2. **Will the server run all the time?** If it lives on a home server or a Proxmox box that stays on, and friends should reach it from their own homes, use [Home lab](home-lab.md).
3. **Does someone else already run a login server you want to join?** Then your server only needs to sign in to theirs: [Join a public login server](join-login-server.md). You still pick one of the setups above for the server itself.

You can move later. A Home server can become a Home lab server by adding the router steps. Before you make any server public, read the [VPS guide](public-vps.md).

## What the setups change

| | Home | Home lab | Public (VPS) |
|---|---|---|---|
| Who can connect | Your network and your private VPN | Friends from outside, through your router or a VPS relay | Anyone |
| Ports opened to the internet | None | The game's UDP ports, forwarded to the server | The game's UDP ports only |
| Login server | The server's own | The server's own | The server's own, or a shared one |
| Backups | A local folder or disk | A NAS or backup server | Off-site |

> **Coming soon:** the installer will ask which setup you want and apply these defaults for you.
