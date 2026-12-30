# Architecture and next steps

## Planned components

1. **Blender add-on** — installed locally in Blender 5.2.
2. **Web dashboard** — hosted from GitHub Pages.
3. **Relay service** — pairs the dashboard with the user's Blender add-on without exposing the computer to inbound internet traffic.
4. **AI generation** — later integration; credentials must remain server-side and must never be committed to GitHub.

## Safety model

- Incoming code is staged for review.
- No code is executed automatically.
- The user must inspect any script and explicitly run it inside Blender.
- Pairing tokens and API credentials must not be stored in source files or public repository content.

## Current limitation

The first add-on is a local staging prototype. It does not yet communicate with the website or a relay service.
