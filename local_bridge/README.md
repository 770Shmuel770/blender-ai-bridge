# Local Bridge (private, no Supabase)

This first local bridge sends a text request from the GitHub Pages dashboard to a Python process on your own computer. It binds only to 127.0.0.1 and does not expose a public server.

## Start
1. Install Python 3 if needed.
2. Open Command Prompt in this repository folder.
3. Run: `python local_bridge/bridge_server.py`
4. Keep the terminal window open.
5. Open https://770shmuel770.github.io/blender-ai-bridge/ and click **בדיקת חיבור**.

## Current limitation
This stage queues text requests locally. It does not generate Blender Python or execute anything in Blender yet. The next stage connects the Blender add-on to this local queue. Never run unknown scripts automatically.
