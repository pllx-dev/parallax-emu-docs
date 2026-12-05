# Prompted runbooks

Each setup guide ends with a **prompted runbook**: a ready-made prompt you can paste into your own AI assistant, so it walks you through that guide on your machine, one checked step at a time.

They're optional. Every step is also written out in the guide itself.

## How to use one

1. Open the guide for your setup and scroll to **Prompted runbook** at the end.
2. Copy the whole box into your AI assistant.
3. Replace `[PASTE: detection report]` with your machine's details. Until the installer is released, that means the output of the short read-only commands listed under each prompt.
4. Replace `[PASTE: guide text]` with the guide's text, so the assistant follows this guide and not something it half-remembers.
5. Go one step at a time. Say yes only to commands you understand.

## The safety rules in every prompt

Each prompt tells the assistant to:

- show every command, say what it does and how to undo it, and **wait for your yes**;
- start with read-only checks;
- **never ask for passwords, keys or tokens**, and tell you to change any you paste by mistake;
- **stop and explain** when something fails, instead of improvising;
- **open no port** the guide doesn't list, and never SSH, the Dais or the database;
- not invent commands for steps marked **Coming soon**;
- say so when something isn't in the guide.

Keep those rules in the prompt even if you edit the rest. An assistant can still be wrong. You are the one who says yes.

## In the Dais

> **Coming soon:** the Dais's optional AI helper. You'll add your own AI key, and the Dais will fill in the same prompts for you: the installer's detection report in place of `[PASTE: detection report]`, and the guide in place of `[PASTE: guide text]`. The helper acts only through the Dais's own buttons, with a preview and a confirm step, never a raw shell. Without a key, every step is still a button.

## Your keys and your data

Your AI assistant is a service you choose. Whatever you paste goes to that service. Don't paste passwords, keys, account details or anything else you wouldn't post publicly. The prompts never need them.
