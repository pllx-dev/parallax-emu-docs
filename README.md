# Parallax EMU server guides

**Classic EverQuest zones, with eras you switch yourself, on the modern Tears of Blood client.** Parallax EMU is a semi-custom EverQuest emulator server built on EQEmu. It adds quality-of-life touches, an admin panel in your browser (the Dais), and a web page for each player (the Player Portal). This repository holds its free guides, and nothing else.

Start at [docs/index.md](docs/index.md):

- [Which setup?](docs/setups/index.md)
- [Home: just you and friends](docs/setups/home.md)
- [Home lab](docs/setups/home-lab.md): router and firewall ports, your own login server, the VPS relay option
- [Join a public login server](docs/setups/join-login-server.md)
- [Public server on a VPS](docs/setups/public-vps.md): the security plan and the operator runbook
- Players: [For players](docs/players/index.md), [Launch Control and patches](docs/players/launch-control-and-patches.md), [MacroQuest and RGMercs](docs/players/macroquest-rgmercs.md)
- [Prompted runbooks](docs/prompted-runbooks.md): let your own AI assistant walk you through a guide
- [Troubleshooting](docs/troubleshooting.md)

Parallax EMU isn't released yet. Steps marked **Coming soon** describe parts that aren't built yet.

## Building the site

The site is plain Markdown in `docs/`, built with [MkDocs](https://www.mkdocs.org/) and its built-in theme. The same pages will also appear as help inside the Dais.

```sh
pip install -r requirements.txt
python3 scripts/check_public.py           # addresses, emails, key shapes; private words via PARALLAX_PUBLIC_DENYLIST
python3 -m unittest discover -s tests
mkdocs build --strict                     # or: mkdocs serve
```

A push to `main` runs the same checks and publishes to GitHub Pages (Settings → Pages → Source: GitHub Actions).

## Built on EQEmu

Parallax EMU is an EverQuest emulator server. It is built on [EQEmu](https://github.com/EQEmu/EQEmu) and its community: the server, [Spire](https://github.com/EQEmu/spire), and the ProjectEQ database. Players use [MacroQuest](https://github.com/macroquest/macroquest) with the launcher. Without that upstream work none of this would exist. See [Credits](docs/credits.md).

EverQuest is a registered trademark of Daybreak Game Company LLC. Parallax EMU is a fan project, not affiliated with or endorsed by Daybreak.
