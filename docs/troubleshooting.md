# Troubleshooting

Each problem shows up at a particular step of logging in, so start by noting how far the player gets.

| The player gets to... | Then look at |
|---|---|
| Nothing: the login screen can't connect | [Can't reach the login server](#cant-reach-the-login-server) |
| The server list, but your server isn't in it | [My server isn't in the list](#my-server-isnt-in-the-list) |
| Picks your server, then it hangs or drops back | [Stuck after picking the server](#stuck-after-picking-the-server) |
| Character select, then stuck loading | [Stuck at loading](#stuck-at-loading) |
| In game at home, but not from outside | [Can't connect from outside](#cant-connect-from-outside) |
| In game, but chat channels or mail don't work | [Chat channels or mail don't work](#chat-channels-or-mail-dont-work) |

The server's logs are in the Dais. Most answers are in the **world** log.

## Can't reach the login server

- Check `eqhost.txt` in the player's EverQuest folder. It must have a `[LoginServer]` line, then exactly one `Host=address:port` line, with no spaces at the end.
- The port depends on the client: **5999** for RoF2, **15900** for ToB.
- The address must be one the player can reach: the home address inside your home, the public address from outside.
- If the login server is yours, it must be running, and its UDP port must be open (and forwarded, for players outside your home).

## My server isn't in the list

1. **Is the world server running?** Check the process status in the Dais.
2. **Did it connect to the login server?** The world log should show `Connected to Loginserver [address:port]` for each login server under **Server Config → World Server → Loginserver #...**. If it keeps retrying instead:
    - For your own login server, Loginserver #1 is normally `127.0.0.1`, port `5998`, and the login server must be running.
    - For a public login server, check the address, port, account and password its owner gave you. Your server must be allowed to make outgoing connections to that port.
3. **Is the player on the right login server?** The server list comes from whichever login server `eqhost.txt` points at.
4. **Refresh the list.** Go back to the login screen and log in again.
5. **If you run the login server and several new servers registered at once:** a known EQEmu issue can mix up servers that register for the first time. Restart the login server once.

## Stuck after picking the server

The login worked, but the world server can't be reached.

- **Public Address** (**Server Config → World Server → Networking**) must be the address players use: the public address for outside players, and the home address in **Local Address** for players inside your home. Save and restart after changing it.
- UDP **9000** must be open on the server's firewall and forwarded on your router, or allowed in your VPS provider's firewall.

## Stuck at loading

Character select works, but entering the world or zoning hangs on the loading screen.

- The **zone ports** aren't reachable. UDP **7000-7400** must be forwarded or allowed, and the range must match **Zone Port Range Start/End** (**Server Config → Zone Server**).
- **Public Address** is wrong. Zones send players the same address as the world.
- If it fails for one zone only, check that zone in the world log.
- Missing or wrong zone files on the player's computer can also stop loading. *(Coming soon: the Parallax EMU Launch Control installs the client files players need.)*

## Can't connect from outside

It works at home, but not for friends elsewhere.

- **Test properly.** Test from a different network, such as a phone hotspot. Online port checkers test TCP, but the game uses UDP.
- **Port forwards:** each one is UDP, goes to the server's current home address, and uses the same port number on both sides. See the [port table](setups/home-lab.md#2-forward-the-game-ports).
- **The server's own firewall** must allow the same UDP ports.
- **On a VPS:** the provider's cloud firewall must allow the ports **and** be attached to the VPS.
- **CGNAT:** if your router's WAN address isn't the address a "what is my IP" site shows, port forwards can't work. See [Home lab, step 3](setups/home-lab.md#3-tell-the-server-its-public-address).
- **Your public address changed:** update **Public Address**, restart, and send players the new address.
- **Players inside your home** should use the home address in `eqhost.txt`, not the public one.

## Chat channels or mail don't work

- The chat service uses UDP **7778**. It must be open or forwarded.
- **Server Config → UCS → Host** must be an address players can reach, normally the same as **Public Address**.

## Asking for help

Say which setup you use, what the player sees, how far they get in the table at the top, and the relevant lines of the world log. **Never** include passwords, keys, tokens or the login server account details. Hide them in logs and screenshots too.
