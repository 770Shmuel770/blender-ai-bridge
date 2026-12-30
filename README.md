# Blender AI Bridge

A staged, review-first connection workflow for ChatGPT and Blender 5.2.

## Current status

This repository contains the first safe local prototype:
- A Blender 5.2 add-on panel under **View3D → Sidebar → AI Bridge**.
- Paste a Python script into the panel and choose **Create Review Text**.
- The add-on creates or replaces the Blender text datablock `AI_Bridge_Review.py`.
- **The script is not executed automatically.** Inspect it before choosing to run anything.

## Install the Blender add-on

1. Download `blender_addon/blender_ai_bridge.py` from this repository.
2. In Blender 5.2, open **Edit → Preferences → Add-ons**.
3. Choose **Install from Disk…** and select the downloaded `.py` file.
4. Enable **Blender AI Bridge**.
5. In the 3D View, press `N` to open the sidebar, then select **AI Bridge**.

## Important

This is only the first local prototype. The hosted dashboard and secure relay are not connected yet. Do not put API keys, passwords, or private tokens in this repository. Never run a script you have not inspected.

<!-- Trigger a fresh GitHub Pages deployment. -->
