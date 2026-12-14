# Welcome to the GitHub page of Castlevania: Remnants of Darkness!
<img alt="NewLogo" src="https://github.com/user-attachments/assets/036cd887-6b0e-4b5a-adde-5c9eaecccebd" />

## About this project
This is a fangame I'm developing in ***Godot Engine 4.8***, and my goal is to create a full game (while also learning how to make games, since this is the first one I'm making) based on the Metroidvania genre.

I am sharing the source code because this project is open source, as I am not __*monetizing this game in any way*__, and I am more than glad to help people figure out or toy with the code that makes my game run.
If you would like to help me in any way, please consider contacting me on Discord (tag is .shuan).

## About the game
This game is a fan sequel to ***Castlevania: Curse of Darkness***, a 3D Castlevania released in 2005 for the PS2, which tells about the tale of Hector, a forgemaster who can summon demons that fight for him, seeking revenge while facing hordes of creatures of the night.
This game aims to take the distinctive elements of ***Castlevania: Curse of Darkness*** and reproduce them in a 2D Metroidvania context, while also taking inspiration from other games in the franchise such as ***Symphony of the Night***, ***Lament of Innocence*** and the DS Castlevania titles.

## What you can find here
- If you want to play the game, you can get the ```.exe``` or ```.apk``` in the [Releases](https://github.com/GianImpr/Castlevania-Remnants-of-Darkness/releases) page.
- If you instead want to open the project in Godot, you can download the source code and then open ```project.godot``` in Godot Engine 4.8.

> [!TIP]
> If you are playing this on Windows, Windows SmartScreen will surely complain. Ignore it, this project is safe. (and if you're not trusting me, just look at the source code)

> [!WARNING]
> When opening this project, **please use Godot Engine 4.8**, as the project is not compatible with older versions of the engine (```config/features``` requires 4.8).

> [!NOTE]
> Currently, the Release page **only contains executables for Windows and Android**, but you *can open the project in Godot on your device and compile it there*, so even if you're on Linux or Mac, you still have a way to play the game.

## What does each directory contain?

The root of the repository holds the Godot project files (```project.godot```, ```export_presets.cfg```, ```default_bus_layout.tres```), the localization source/compiled files (```translation.csv``` and ```translation.<locale>.translation```) and the documentation (```README.md```, ```AGENTS.md```).

### Game content: ```SampleProject/```
Most of the game lives here:

- ```Game.tscn``` — the main game scene (loads the current map and its systems).
- ```player.tscn``` — the player scene (attached to ```Scripts/Player/player.gd```, class ```HectorPlayer```).
- ```Maps/``` — playable rooms grouped by area: ```Fagaras/```, ```FirstLevel/```, ```Waterway/```, ```Hideout/```, ```Debug/```, ```SaveRoom/```, ```ShopRoom/```, ```TrainingRoom/```. The Metroidvania System map layout and room list live in ```Maps/MapData.txt```. Top-level scenes such as ```Corridor.tscn```, ```DiceRoom.tscn```, ```InitialRoom.tscn```, etc. are Metroidvania System template/demo leftovers, not part of the game's room graph.
- ```enemies/``` — one folder per enemy, with its scene, state scripts and local assets.
- ```familiars/``` — Innocent Devils (currently ```Crow/``` and ```Faerie/```).
- ```Powers/``` — weapon and ability scenes/scripts grouped by category (```Axes/```, ```Greatswords/```, ```Spears/```, ```Swords/```).
- ```items/```, ```Objects/```, ```Weapons/```, ```NPC/``` — pickups, world objects, weapon definitions and NPCs.
- ```extra_scenes/``` — HUD and menus (```HUD/```), title/loading/intro screens, inventory, effects (```effects/```, ```on_hit/```), shared stage elements (```stage_elements/```), enemy spawn helpers (```enemies/```) and editor helpers (```editor/```).
- ```Resources/``` — shared ```.tres``` resources, including the Metroidvania System settings (```Settings.tres```), tilesets and item/enemy data.
- ```Shaders/``` — project shaders (```.gdshader```).
- ```Sprites/``` — template sprites referenced by the legacy template objects/tileset and by the Metroidvania System settings icons.
- ```CustomRunnerIntegration/``` — scene-runner integration helpers.
- ```Scripts/``` — all GDScript code, organized by domain:
  - ```Audio/``` — ```AudioLibrary```, ```SoundEffect```, ```PolyphonicAudio```.
  - ```Combat/``` — ```Enemy```, ```EnemyStats```, ```HectorStats```, ```AttackLogic``` (```PlayerHitbox```) and ```Projectile```.
  - ```Effects/``` — damage numbers/popups, backdash trail, guard sparkle.
  - ```Event/``` — scripted events, dialogue triggers and combat events.
  - ```Player/``` — the player controller and player-side helpers.
  - ```HectorAnims/``` — player animation/state scripts.
  - ```InnocentDevils/``` — Innocent Devil logic (including ```Faerie/```).
  - ```Powers/``` — ability effect scripts.
  - ```Spawners/``` — enemy spawners.
  - ```Stage_elements/``` — world interactables (doors, candles, breakables, hazards, save points, portals, pickups, NPCs, etc.).
  - ```System/``` — core systems and UI scripts (the ```Global``` autoload, ```Game```, ```State```, HUD, menus, save/options screens); menu screens live in ```System/Menu/```.
  - ```Editor/``` — editor-only tools.

### Supporting directories
- ```addons/``` — Godot addons: G.U.I.D.E, Metroidvania System, Input Helper, Input Buffer, AsepriteWizard, kanban_tasks, levelshot, GDTerminal, godot-rapier2d. Third-party code; avoid editing unless necessary.
- ```assets/``` — images, spritesheets, tiles, sounds, music, icons and other raw assets (```assets/sprites/```, ```assets/sounds/```, ```assets/images/```, ```assets/music/```).
- ```rooms/``` — old/legacy room builds and an older ```MapData.txt```; low value.
- ```script_templates/``` — Godot script templates for new enemies/states.
- ```Extensions/``` — optional ModernMap extension; ignored by the project via ```.gdignore```.
- ```guide_examples/``` — G.U.I.D.E addon examples; not part of the game.

> [!NOTE]
> Future updates will focus on reorganizing and removing unnecessary resources. Expect things to be clearer as time goes by.
> The same goes for the code in the scripts: it will be refactored continuously to become more readable and possibly more efficient.

## Development notes & conventions
- **Engine version:** the project targets **Godot 4.8** (```config/features=PackedStringArray("4.8")```). Main scene: ```SampleProject/extra_scenes/title_screen.tscn```.
- **Autoloads:** ```MetSys```, ```Global``` (```SampleProject/Scripts/System/Global.gd```), ```InputBuffer``` and ```InputHelper```.
- **Maps:** the game's room graph is read from ```SampleProject/Maps/MapData.txt```; Metroidvania System settings are in ```SampleProject/Resources/Settings.tres```.
- **UIDs and moving files:** scenes and resources usually reference scripts/scenes by UID. When moving or renaming a file, always move its ```.uid``` / ```.import``` sidecar together. Path strings (```res://...```) in scenes/resources should be kept in sync as well.
- **Global script class cache:** after moving scripts that declare a ```class_name```, refresh Godot's cache by reopening the editor or running a headless import (```godot --headless --path <project> --import```); otherwise ```class_name``` lookups can still point to the old location.
- **Line endings:** committed text files use LF. On Windows checkouts the working tree may show CRLF; avoid rewriting unrelated files just to change line endings.
- **Generated/ignored files:** ```.godot/``` and ```android/**``` are gitignored, and ```*.tmp``` (editor crash/backup artifacts) is ignored as well. Do not commit them.
- **No automated test suite:** verify changes by opening/running the project in Godot. Useful headless checks:
  - ```godot --headless --path <project> --import``` — reimports assets and validates resources.
  - ```godot --headless --path <project> --quit``` — boots the main scene once and exits (catches startup/script errors).

## Copyright information
Since this project does not contain monetization in any form, it's compliant to the Copyright rules of Konami, which state the following:
> Generally, Konami Digital Entertainment BV allows the use of copyrighted material for non-commercial use by fans. However, the use must be done in a way that does not spoil or reveal the story of the game itself to other players.

> [!IMPORTANT]
> Castlevania is developed, owned and distributed by Konami, and all rights are reserved to them.
> No spoilers for ***Castlevania: Curse of Darkness***, or any other games, will be encountered during your playthrough of ***Castlevania: Remnants of Darkness***.

## Credits
### Sprites
- Masked Dedede: [YouTube](https://youtube.com/@masked_dedede_?si=8iUp6s7aaM2Wm-NS)
- Donoffrio
- ShockPixels: [X](https://x.com/ShockPixels)
- Darren Zcon: [YouTube](https://www.youtube.com/channel/UCeB4QINOUHNhy9zR6sh-2sA)
- Konami

### Portraits
- Matheus Caleb: [Cara](https://cara.app/matheuscaleb)

### Music
- BELMONT LEGACY: [YouTube](https://www.youtube.com/@belmontlegacy9959)
- qwertyGUY: [YouTube](https://www.youtube.com/@QwertyGuy499)
- Kassil: [YouTube](https://www.youtube.com/@Kassil)
- Konami

### Testing
- Masked Dedede: [YouTube](https://youtube.com/@masked_dedede_?si=8iUp6s7aaM2Wm-NS)
- Distopia: [YouTube](https://www.youtube.com/@_distopia)
- MazenK3: [YouTube](https://www.youtube.com/@mazenk3863)

### Localization
- Me: Italian, English
- Masked Dedede: Spanish
- Distopia: Portuguese (Brazil)
- A2LAN: French [Carrd](https://a2lan.carrd.co/)
- Toby_Dog7: Dutch [GameJolt](https://gamejolt.com/games/UnderTinge/450333)
- Slukig: Russian

### Godot Addons
- KoBeWi: [Metroidvania System](https://github.com/KoBeWi/Metroidvania-System)
- nathanhoad: [Godot Input Helper](https://github.com/nathanhoad/godot_input_helper)
- godotneers: [G.U.I.D.E](https://github.com/godotneers/G.U.I.D.E)
- johnnyneverwalked: [Godot Input Buffer](https://github.com/johnnyneverwalked/godot-input-buffer)

### Godot resources
- RPicster: [Godot Particle and VFX Textures](https://github.com/RPicster/Godot-particle-and-vfx-textures/)
