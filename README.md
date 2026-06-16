<div align="center">
 
```
██████╗ ██╗     ███████╗███╗   ██╗██████╗ ███████╗██╗███╗   ██╗██╗████████╗██╗   ██╗
██╔══██╗██║     ██╔════╝████╗  ██║██╔══██╗██╔════╝██║████╗  ██║██║╚══██╔══╝╚██╗ ██╔╝
██████╔╝██║     █████╗  ██╔██╗ ██║██║  ██║█████╗  ██║██╔██╗ ██║██║   ██║    ╚████╔╝ 
██╔══██╗██║     ██╔══╝  ██║╚██╗██║██║  ██║██╔══╝  ██║██║╚██╗██║██║   ██║     ╚██╔╝  
██████╔╝███████╗███████╗██║ ╚████║██████╔╝██║     ██║██║ ╚████║██║   ██║      ██║   
╚═════╝ ╚══════╝╚══════╝╚═╝  ╚═══╝╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝   ╚═╝      ╚═╝   
                    ███████╗████████╗ ██████╗ ███╗   ██╗███████╗███████╗
                    ██╔════╝╚══██╔══╝██╔═══██╗████╗  ██║██╔════╝██╔════╝
                    ███████╗   ██║   ██║   ██║██╔██╗ ██║█████╗  ███████╗
                    ╚════██║   ██║   ██║   ██║██║╚██╗██║██╔══╝  ╚════██║
                    ███████║   ██║   ╚██████╔╝██║ ╚████║███████╗███████║
                    ╚══════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚══════╝
```

### *"Fine. I'll do it myself."*

[![Blender](https://img.shields.io/badge/Blender-4.0%2B-orange?style=for-the-badge&logo=blender&logoColor=white)](https://blender.org)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-gold?style=for-the-badge)](LICENSE)
[![Git LFS](https://img.shields.io/badge/Git-LFS%20Enabled-red?style=for-the-badge&logo=git&logoColor=white)](https://git-lfs.github.com)

</div>

---

<div align="center">

## 🎬 See the Stones in Action

> *"With the Blendfinity Stones, I can finally do what needs to be done."*

[![Watch Blendfinity Stones Demo on YouTube](blendfinity_stones/assets/images/thumbnail.png)](https://youtu.be/TfgmgaLwpZk?si=-Q6GD-tHjRzvk5RA)

*▶ Click to watch the full demo on YouTube*

</div>

---

## ⚡ What Is This?

**Blendfinity Stones** is a Blender add-on that puts the power of all six **Infinity Stones** directly into your 3D Viewport sidebar. Each stone triggers a unique, cinematic Blender operation — from reversing time on animations to snapping your objects out of existence.

> Built for artists who want superpowers in their workflow. 🦾

---

## 💎 The Stones

<table>
  <tr>
    <th>Stone</th>
    <th>Power</th>
    <th>What It Does in Blender</th>
  </tr>
  <tr>
    <td>⏰ <b>Time Stone</b></td>
    <td>Control Time</td>
    <td>Reverses the selected object's animation and appends it — creating a seamless forward→backward loop</td>
  </tr>
  <tr>
    <td>🔴 <b>Reality Stone</b></td>
    <td>Alter Reality</td>
    <td>Shatters the mesh using Cell Fracture + Rigid Body physics. Watch it crumble.</td>
  </tr>
  <tr>
    <td>🌀 <b>Space Stone</b></td>
    <td>Bend Space</td>
    <td>Opens a space portal — links an external Portal collection directly into your scene</td>
  </tr>
  <tr>
    <td>⚡ <b>Power Stone</b></td>
    <td>Unleash Power</td>
    <td>Connects two selected objects with a lightning-bolt Bezier curve from an external asset</td>
  </tr>
  <tr>
    <td>🌅 <b>Soul Stone</b></td>
    <td>Command Souls</td>
    <td>Transports your viewport to the Soul World — swaps the world HDRI and enables Rendered shading</td>
  </tr>
  <tr>
    <td>🧠 <b>Mind Stone</b></td>
    <td>Control Minds</td>
    <td><i>"This will influence your mind to hire me."</i> — <code>not yet implemented</code> 👀</td>
  </tr>
  <tr>
    <td>🌟 <b>Thanos Snap</b></td>
    <td>Erase Half</td>
    <td>Dusts the object — Subdivision + Particle System + Explode + Wind + Turbulence = 💨</td>
  </tr>
</table>

---

## 📁 Project Structure

```
endGameCoPilotTrial/
│
├── 📄 .gitignore                          ← Ignores caches, temp files
├── 📄 .gitattributes                      ← Git LFS tracking for binary assets
├── 📄 README.md                           ← This file!
├── 🐍 main.py                             ← Original monolithic prototype (for reference)
│
└── 📦 blendfinity_stones/                 ← The installable Blender add-on
    ├── 📄 __init__.py                     ← bl_info + register/unregister entry point
    │
    ├── 🗂️ assets/
    │   ├── 🖼️ images/                     ← Stone thumbnail images (Git LFS)
    │   │   ├── time.jpg  reality.jpg  space.jpg
    │   │   ├── power.jpg  soul.jpg  mind.jpg  snap.jpg
    │   │   └── thumbnail.png              ← README / YouTube thumbnail
    │   └── 🎨 blends/                     ← External .blend / .hdr files (Git LFS)
    │       ├── Thunder.blend
    │       ├── spacePortalExportable.blend
    │       └── SoulWorld.hdr
    │
    └── 🐍 src/
        ├── main.py                        ← Registration logic
        ├── config/
        │   ├── widget_registry.py         ← @widget_register decorator
        │   └── widget_manager.py          ← Stone definitions + asset path resolver
        ├── types/
        │   └── widget_item.py             ← Blender PropertyGroup per stone
        ├── operators/
        │   ├── widget_action.py           ← "Activate" button operator
        │   ├── reload_image.py            ← Thumbnail reload operator
        │   ├── show_info_message.py       ← Info "ℹ" button operator
        │   └── stone_actions.py           ← Handler function for each stone
        ├── panels/
        │   └── widget_list_panel.py       ← 3D Viewport N-panel sidebar UI
        └── utils/
            ├── animation_utils.py         ← ⏰ Time Stone logic
            ├── fracture_utils.py          ← 🔴 Reality Stone logic
            ├── space_utils.py             ← 🌀 Space Stone logic
            ├── curve_utils.py             ← ⚡ Power Stone logic
            ├── hdri_utils.py              ← 🌅 Soul Stone logic
            ├── mind_utils.py              ← 🧠 Mind Stone logic (stub 👀)
            ├── snap_utils.py              ← 🌟 Snap logic
            └── image_loader.py            ← Thumbnail loader
```

---

## 🚀 Installation

### Step 1 — Clone with Git LFS

```bash
# Make sure Git LFS is installed first
git lfs install

# Clone the repo (LFS auto-downloads binary assets)
git clone <your-repo-url>
cd endGameCoPilotTrial
git lfs pull
```

> **Don't have Git LFS?** See [git-lfs.github.com](https://git-lfs.github.com) — it takes 30 seconds to install.

---

### Step 2 — Enable Cell Fracture *(for Reality Stone)*

In Blender: **Edit → Preferences → Add-ons** → search **"Cell Fracture"** → ✅ enable it.

---

### Step 3 — Install the Add-on

In Blender: **Edit → Preferences → Add-ons → Install…**  
Select the **`blendfinity_stones/`** folder → enable **"Blendfinity Stones"**

---

## 🎮 Usage

1. Open the **3D Viewport** and press **`N`** to open the N-panel sidebar
2. Click the **"Blendfinity Stones"** tab
3. Select your object(s) in the viewport
4. Hit **`▶ Activate`** on any stone to unleash its power
5. Press **`ℹ`** to read a description of what each stone does

### Stone Requirements at a Glance

| Stone | You Need |
|---|---|
| ⏰ Time Stone | An **animated** object (with keyframes) selected |
| 🔴 Reality Stone | Exactly **one mesh** selected + Cell Fracture enabled |
| 🌀 Space Stone | `spacePortalExportable.blend` in `assets/blends/` |
| ⚡ Power Stone | Exactly **two objects** selected + `Thunder.blend` in `assets/blends/` |
| 🌅 Soul Stone | `SoulWorld.hdr` in `assets/blends/` |
| 🧠 Mind Stone | *Just activate it and see what happens 👀* |
| 🌟 Thanos Snap | One **mesh object** selected |

---

## 🤝 Contributing

Pull requests are welcome, hero. If you have ideas for new stone powers, open an issue and let's talk.

> *"We're in the endgame now."* — but there's always room for more stones. 🙂

---

## 📄 License

MIT License — see `LICENSE` for details.

---

<div align="center">

*Made with 🧡 and a healthy fear of Thanos.*

</div>
