# Public server on a VPS

For running a Parallax EMU server that anyone on the internet can play on. This page has two parts: the **security plan** (what faces the internet and why) and the **operator runbook** (the steps, and what to do when something breaks).

In this guide the VPS's public address is `203.0.113.50`. Use your own.

> **Coming soon:** the installer's Public setup, which will apply this plan for you (firewall, Docker publish rules and checks), and a **Public server** page in the Dais that shows each layer below as a live green or red check, with guided "Go public" and "Go private" buttons. Until they are released, this page is the plan to follow by hand.

## What you need and why

| Piece | Why you need it | Without it |
|---|---|---|
| **A Linux VPS** (Ubuntu 24.04 or Debian 13) | A rented server with a public address, always on, outside your home. | No public server, unless you run a Home lab and open your home to the internet. |
| **Docker or native** | The installer will set up either. Docker keeps the game, database and Dais apart, and its profile publishes only the game ports. | With native, the server's firewall alone guards the ports. |
| **Your provider's cloud firewall** | It drops everything except the game ports before it reaches the server. | Every mistake on the server is exposed to the internet. |
| **The server's own firewall** (`ufw`) | A second copy of the same rules, on the server. | One layer less. |
| **The game's UDP ports** (9000, 7000-7400; 5999 and 15900 for your own login; optionally 7778) | The only things players need to reach. | Players can't connect. |
| **A private VPN** (such as Tailscale) | Your way in for SSH and the admin pages, without opening those ports. | You'd have to open SSH to the internet. Don't. |
| **A web tunnel with access control** (such as Cloudflare Tunnel and Access) | Puts the Dais and any player website online without opening a web port. | The Dais stays reachable only over the VPN, which is fine. |
| **A login server** | Your own, or a shared one ([join a public login server](join-login-server.md)). | Nobody can log in. |
| **The Dais** | Settings, restarts, logs and, later, the Public server page with live checks. | You'd edit config files by hand. |
| **Off-site backups** | A VPS can be lost. Backups somewhere else let you rebuild. | One failure can lose every character. |
| **Launch Control and the patch** *(coming soon)* | Sets players' clients up for your server. | Players set `eqhost.txt` by hand. |
| **MacroQuest and RGMercs** *(optional, for players)* | Extra automation for players who want it. | Nothing is lost. |

## The security plan

### The rule in one line

Only the game's UDP ports face the internet. Everything web goes through a proxy such as Cloudflare. Everything admin goes through a private VPN such as Tailscale.

### The layers, from the outside in

| Layer | What it does |
|---|---|
| Your provider's DDoS protection | Filters network floods before they reach you. Most VPS providers include a basic level. |
| Your provider's cloud firewall | Allows only the game ports and drops everything else before it reaches the server. |
| The server's own firewall (for example `ufw`) | The same allow-list again, on the server. SSH is allowed only on the private VPN. |
| Docker publish rules (if you use Docker) | Game ports are published only on the address you choose. The Dais is never published to the internet. |
| Game server limits | EQEmu's per-address connection limits and login attempt limits. Add fail2ban on the login log. |
| A web tunnel with access control (for example Cloudflare Tunnel and Access) | Carries the Dais, the player website and any other web page. No web port is opened on the server. |
| A private VPN (for example Tailscale) | Carries SSH, the admin side of the Dais, backups, and any link to a shared login server. |

### What faces the internet (UDP only)

- Login server, if this server runs its own public login: UDP **5999** (RoF2) and **15900** (ToB).
- World: UDP **9000**.
- Zones: UDP **7000-7400** (match **Zone Port Range** in the Dais).
- Chat channels and mail, if you offer them: UDP **7778**.

Nothing else, and **no TCP ports at all**. That includes SSH (22), the Dais (3000) and the database (3306).

### What won't help, and why

- **Web tunnels** (Cloudflare Tunnel, Tailscale Funnel and similar) carry web and TCP traffic. EverQuest uses UDP, so the game itself can't go through them. Use them for the web pages.
- **Private mesh networks** (Cloudflare's or Tailscale's private networking) need every player to install a client, so they can't front a public game. They're good for your own admin access.
- **UDP proxy services** that can front game ports exist, but at prices beyond most hobby servers.

### Known limit

A large DDoS aimed at the game ports can still take the game down while the attack lasts. Only paid UDP protection stops that. The web side and the admin side stay up through it.

## The operator runbook

### 1. Before going public

1. Install the server and check it while it is reachable **only over your private VPN**. *(Coming soon: the installer and its `verify` check.)*
2. Set up backups and prove that one restores. *(Coming soon: the backup module and its restore test.)*
3. Create an admin account in the Dais. The Dais stays on the server's loopback address and is reached only through the private VPN or the web tunnel's access control.
4. Check that SSH works over the private VPN, **and** that you can log in through your provider's web console. The console is your way back in if a firewall change locks you out.

### 2. Going public

1. **Provider cloud firewall:** allow inbound UDP 9000 and 7000-7400, plus 5999 and 15900 if this server runs a public login, and 7778 for chat. Keep a final "drop everything else" rule. Check that the firewall is **attached** to your VPS. An unattached firewall filters nothing.
2. **Server firewall:** allow the same UDP ports, and SSH on the VPN interface only. With `ufw` and Tailscale, for example:

    ```sh
    sudo ufw default deny incoming
    sudo ufw default allow outgoing
    sudo ufw allow in on tailscale0 to any port 22 proto tcp
    sudo ufw allow 9000/udp
    sudo ufw allow 7000:7400/udp
    sudo ufw allow 5999/udp      # only with your own public login server
    sudo ufw allow 15900/udp     # only with your own public login server
    sudo ufw allow 7778/udp      # only if you offer chat channels and mail
    sudo ufw enable
    ```

    Run this from the provider's console, not over SSH, in case a mistake cuts you off.
3. **Docker:** ports that Docker publishes go **around** `ufw`, so `ufw` alone does not protect them. Publish only the game ports, and only on the public address. *(Coming soon: the Parallax Docker profile does this, and checks every published port before it starts.)*
4. **Addresses:** in the Dais, under **Server Config → World Server → Networking**, set **Public Address** to `203.0.113.50`. Set **Server Config → UCS → Host** to the same address. Save and restart.
5. **Web pages:** publish the Dais and any player website through the web tunnel, and put the admin pages behind its access control. Open no web port on the server.
6. **Check from outside the VPN** (for example from a phone hotspot):
    - A game client logs in, picks the server and zones once. That proves the game ports.
    - TCP 22, 3000 and 3306 on `203.0.113.50` are refused or time out. From another machine: `nmap -Pn -p 22,3000,3306 203.0.113.50` should show none of them as `open`.
    - The provider's firewall page shows the firewall attached to the VPS.

### 3. Daily and weekly

- **Daily:** check that the game, the Dais, the disk and the last backup look healthy. Look at the login log for floods of attempts.
- **Weekly:** test that a backup restores. Install OS updates: security updates automatically, the rest in a planned reboot window. Read your provider's firewall log.

> **Coming soon:** the Parallax Host Agent, a small service with its own rescue page and command line. It works even when Docker or the Dais is down, and shows the daily status in one place.

### 4. When something goes wrong

| Problem | First step |
|---|---|
| The game is down | Restart it from the Dais. If the Dais is down too, use SSH over the VPN. *(Coming soon: the Host Agent rescue page.)* Then read the logs. |
| The Dais is down | Restart the Dais. The game keeps running without it. |
| A flood or DDoS on the game ports | Note the time and check your provider's DDoS dashboard. Floods on the game ports end when the attack stops. If it keeps happening, consider a paid UDP protection service. |
| Locked out of SSH | Use your provider's web console, or detach the cloud firewall from the provider's control panel. SSH over the VPN does not depend on the public firewall. |
| A bad update | Restore the last backup. *(Coming soon: one-click roll back in the Host Agent.)* |
| A port is open that shouldn't be | Stop the server's containers or services at once (your data is kept). Check what is listening (`sudo ss -tulpn`) and the provider firewall before starting again. |

### 5. Never

- Never open SSH, the Dais (3000) or the database (3306) to the internet.
- Never publish a game port by hand with Docker or iptables, bypassing the checks above.
- Never put a password, key or token in a support request, log, chat message or screenshot.

## Next

- Want your server listed on a shared login server as well? See [Join a public login server](join-login-server.md).
- Problems: [Troubleshooting](../troubleshooting.md).

## Prompted runbook: let your AI assistant walk you through this guide

Copy everything in the box into your own AI assistant (any chat assistant will do). Then paste your machine's details and this page's text where the box says `[PASTE: ...]`.

```text
You are my setup assistant for a Parallax EMU server (an EverQuest emulator server built
on EQEmu). Walk me through the guide "Public server on a VPS" on my own machine, one step at a time.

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

What I want: a public server on my VPS that follows the guide's security plan.

Go through these steps with me, checking each one before the next:
1. Read my machine details and tell me whether the VPS fits the guide.
2. Go through "Before going public" with me. Don't go on until each item is done, including logging in through my provider's web console.
3. Tell me exactly which inbound UDP rules to add in my provider's cloud firewall. I do it in the provider's panel. Remind me to check that the firewall is attached to the VPS.
4. Show me the guide's ufw commands one at a time, and remind me to run them from the provider's console. Include only the optional ports I say I need.
5. If I use Docker, explain the guide's Docker warning. The Parallax Docker profile is "Coming soon": don't publish ports by hand.
6. Walk me through Public Address and the UCS Host in the Dais.
7. Help me check from outside: a client logs in and zones, and TCP 22, 3000 and 3306 are not open (the guide's nmap command, run from another machine).
8. Finish with the guide's daily and weekly checks, as a short list I can keep.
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
