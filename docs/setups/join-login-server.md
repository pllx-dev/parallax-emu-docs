# Join a public login server

A login server shows players a list of servers to choose from. Your server keeps its own login server. You can **also** list it on a public one, so players who use that login server see your server in their list.

Before you start, the login server's owner gives you:

- the login server's **address**, for example `login.example.com`;
- the **port** for world servers, usually `5998`;
- an **account name** and **password** (or key) for your server, if their login server requires one.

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
