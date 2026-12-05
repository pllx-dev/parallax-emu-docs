# Join a public login server

A login server shows players a list of servers to choose from. Your server keeps its own login server. You can **also** list it on a public one, so players who use that login server see your server in their list.

Before you start, the login server's owner gives you:

- the login server's **address**, for example `login.example.com`;
- the **port** for world servers, usually `5998`;
- an **account name** and **password** (or key) for your server, if their login server requires one.

## What you need and why

| Piece | Why you need it | Without it |
|---|---|---|
| **A working Parallax EMU server** (from the Home, Home lab or VPS guide) | Joining a login server only adds your server to its list. The server itself must already run. | Nothing to list. |
| **Network and ports** | After players pick your server from the list, they connect straight to your world and zones. Those ports must be reachable from wherever the players are. | Your server shows in the list, but players can't get in. |
| **The login server's details** (address, port, and an account and password or key) | Its owner gives you these. They let your server sign in to their list. | The login server refuses your server. |
| **Outgoing access** to the login server's port (usually TCP 5998) | Your world server connects out to the login server. Nothing is opened inward for this. | The world log keeps retrying the connection. |
| **The Dais** | You enter the details on its Server Config page. | You'd edit the config file by hand. |
| **Launch Control and the patch** *(coming soon)* | Points players' clients at the public login server. | Players set `eqhost.txt` by hand. |

## Where to enter it

In the Dais, open **Server Config → World Server**. There is one tab per login server, **Loginserver #1**, **Loginserver #2** and so on. Loginserver #1 is normally your server's own login server, so leave it as it is.

Use the next empty tab and fill in:

| Field | What to enter |
|---|---|
| Loginserver Host | The address the login server's owner gave you |
| Loginserver Port | The port they gave you (usually `5998`) |
| Legacy Network Connection | `0`, unless they tell you otherwise |
| Loginserver Account | The account name they gave you (leave empty if none) |
| Loginserver Password | The password or key they gave you (leave empty if none) |

Click **Save**, then restart the server from the Dais.

> **Coming soon:** a simpler "Public login server" setting in the Dais, with only these fields and a connection check.

## Check that it worked

1. **The connection.** In the Dais logs, the **world** log should show `Connected to Loginserver [login.example.com:5998]` a few seconds after the restart. If it keeps trying instead, check the address, the port and the account details. Your server must also be allowed to make outgoing connections to that port.
2. **The list.** On a game client, set `eqhost.txt` to the public login server, using the client address its owner publishes (for example `Host=login.example.com:5999`). Log in and look for your server's name, the **Server Long Name** from **Server Config → World Server → Server Naming**.

Players still connect **directly to your server** after they pick it from the list. Your world and zone ports must be reachable from wherever they are, and **Public Address** must be set. See the [Home lab](home-lab.md) or [VPS](public-vps.md) guide.

If your server doesn't appear, see [Troubleshooting](../troubleshooting.md#my-server-isnt-in-the-list).

## Prompted runbook: let your AI assistant walk you through this guide

Copy everything in the box into your own AI assistant (any chat assistant will do). Then paste your machine's details and this page's text where the box says `[PASTE: ...]`.

```text
You are my setup assistant for a Parallax EMU server (an EverQuest emulator server built
on EQEmu). Walk me through the guide "Join a public login server" on my own machine, one step at a time.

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

What I want: my server listed on a public login server, in addition to my own.

Go through these steps with me, checking each one before the next:
1. Confirm with me that my server already works for players (the guide's first condition), and that its world and zone ports are reachable for the players I expect.
2. Walk me through the Dais: Server Config, World Server, the next empty Loginserver tab. I type the account and password into the Dais myself. Never ask me for them.
3. After I save and restart, tell me what to look for in the world log (the "Connected to Loginserver" line), and what a repeated retry means.
4. Help me check the server list from a game client pointed at the public login server.
5. If my server is missing, go through the guide's Troubleshooting section with me.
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
