# Inventario de sprites para upscaling

> Gerado por `python3 tools/upscale_progress.py --write-inventory`. Nao edite a mao.
> Status: **pendente** = igual ao original (`baseline.json`); **feito** = PNG modificado (ou marcado com `--mark`); **removido** = nao existe mais.
> Coluna Uso: analise estatica de cenas/scripts (`Tipo@Cena scale=... frames=...`); vazio = carregado por script/pasta ou sem uso estatico.

## Resumo

Progresso total: **33/3669 (0.9%)**

| Fase | Arquivos | Feitos | Progresso |
|------|---------:|-------:|-----------|
| 1 — HUD | 196 | 30 | 15.3% |
| 2 — Cenário (tiles e fundos) | 43 | 0 | 0.0% |
| 3 — Objetos | 60 | 1 | 1.7% |
| 4 — Inimigos | 105 | 1 | 1.0% |
| 5 — Personagens e Familiares | 257 | 0 | 0.0% |
| 6 — Armas, Efeitos e Magias | 131 | 1 | 0.8% |
| 7 — Itens e Ícones | 2875 | 0 | 0.0% |
| 8 — Extras | 2 | 0 | 0.0% |

Arquivos novos fora do baseline: **4** (ver `python3 tools/upscale_progress.py --list-novos`).

## Fase 1 — HUD

### HUD/InGameHUD — 19/39 (48.7%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| HUD/InGameHUD | 22 | 2 | 9.1% |
| HUD/InGameHUD/MPBars | 4 | 4 | 100.0% |
| HUD/InGameHUD/New | 3 | 3 | 100.0% |
| HUD/InGameHUD/New/Numbers | 10 | 10 | 100.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/InGameHUD/Body.png` | 115x32 |  |
| pendente | `assets/sprites/HUD/InGameHUD/BossBar1.png` | 5x6 | TextureProgressBar@NewHUD.tscn |
| pendente | `assets/sprites/HUD/InGameHUD/BossBar2.png` | 5x6 | TextureProgressBar@NewHUD.tscn |
| pendente | `assets/sprites/HUD/InGameHUD/BossBodyBar.png` | 195x3 | TextureRect@NewHUD.tscn scale=2.8x2.8 |
| pendente | `assets/sprites/HUD/InGameHUD/BossDamage-alt.png` | 5x6 |  |
| pendente | `assets/sprites/HUD/InGameHUD/BossDamage.png` | 5x6 | TextureProgressBar@NewHUD.tscn |
| pendente | `assets/sprites/HUD/InGameHUD/FocusEmpty.png` | 20x12 |  |
| pendente | `assets/sprites/HUD/InGameHUD/FocusFull.png` | 20x12 |  |
| pendente | `assets/sprites/HUD/InGameHUD/Fog.png` | 1024x28 | TextureRect@NewHUD.tscn scale=0.5x0.5 AtlasTexture |
| pendente | `assets/sprites/HUD/InGameHUD/GuardHealth.png` | 8x8 |  |
| pendente | `assets/sprites/HUD/InGameHUD/GuardLabel.png` | 21x7 | TextureRect@NewHUD.tscn scale=0.44x0.44 |
| feito | `assets/sprites/HUD/InGameHUD/Health.png` | 133x80 | TextureProgressBar@inventory_menu.tscn scale=44x3 ; TextureProgressBar@NewHUD.tscn |
| pendente | `assets/sprites/HUD/InGameHUD/Heart.png` | 7x7 | TextureRect@NewHUD.tscn scale=0.25x0.25 |
| pendente | `assets/sprites/HUD/InGameHUD/Hearts.png` | 5x3 | TextureProgressBar@inventory_menu.tscn ; TextureProgressBar@NewHUD.tscn |
| pendente | `assets/sprites/HUD/InGameHUD/IDBodyBar.png` | 93x21 |  |
| pendente | `assets/sprites/HUD/InGameHUD/RoD_marker_quill_white.png` | 22x39 | Sprite2D@Game.tscn scale=2x2 |
| feito | `assets/sprites/HUD/InGameHUD/RoD_minimap_border.png` | 512x512 | TextureRect@Game.tscn scale=2x2 |
| pendente | `assets/sprites/HUD/InGameHUD/boss_HUD_body-no_orb.png` | 346x34 |  |
| pendente | `assets/sprites/HUD/InGameHUD/boss_HUD_body.png` | 346x34 | TextureRect@NewHUD.tscn scale=1.8x1.8 |
| pendente | `assets/sprites/HUD/InGameHUD/boss_HUD_divisions.png` | 346x34 | TextureRect@NewHUD.tscn |
| pendente | `assets/sprites/HUD/InGameHUD/miniboss_HUD_body.png` | 358x38 |  |
| pendente | `assets/sprites/HUD/InGameHUD/miniboss_HUD_divisions.png` | 358x38 |  |
| feito | `assets/sprites/HUD/InGameHUD/MPBars/Mana.png` | 133x80 | TextureProgressBar@inventory_menu.tscn scale=44x3 ; TextureProgressBar@NewHUD.tscn |
| feito | `assets/sprites/HUD/InGameHUD/MPBars/ManaFire.png` | 133x80 |  |
| feito | `assets/sprites/HUD/InGameHUD/MPBars/ManaUnequipped.png` | 133x80 |  |
| feito | `assets/sprites/HUD/InGameHUD/MPBars/ManaWater.png` | 133x80 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Body.png` | 512x215 | PanelContainer@NewHUD.tscn scale=0.651x0.651 9-slice |
| feito | `assets/sprites/HUD/InGameHUD/New/GuardHealth.png` | 128x147 | TextureRect@NewHUD.tscn |
| feito | `assets/sprites/HUD/InGameHUD/New/IDBody.png` | 256x55 | PanelContainer@NewHUD.tscn scale=0.945x0.945 9-slice |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/0.png` | 39x64 | TextureRect@NewHUD.tscn |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/1.png` | 24x64 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/2.png` | 37x64 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/3.png` | 36x64 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/4.png` | 39x64 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/5.png` | 35x64 | TextureRect@NewHUD.tscn |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/6.png` | 36x64 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/7.png` | 35x64 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/8.png` | 35x64 |  |
| feito | `assets/sprites/HUD/InGameHUD/New/Numbers/9.png` | 36x64 |  |

### HUD/Numbers — 10/11 (90.9%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| feito | `assets/sprites/HUD/Numbers/0.png` | 111x184 | TextureRect@NewHUD.tscn |
| feito | `assets/sprites/HUD/Numbers/1.png` | 68x184 |  |
| feito | `assets/sprites/HUD/Numbers/2.png` | 105x184 |  |
| feito | `assets/sprites/HUD/Numbers/3.png` | 104x184 |  |
| feito | `assets/sprites/HUD/Numbers/4.png` | 113x184 |  |
| feito | `assets/sprites/HUD/Numbers/5.png` | 101x184 | TextureRect@NewHUD.tscn |
| feito | `assets/sprites/HUD/Numbers/6.png` | 103x184 |  |
| feito | `assets/sprites/HUD/Numbers/7.png` | 102x184 |  |
| feito | `assets/sprites/HUD/Numbers/8.png` | 100x184 |  |
| feito | `assets/sprites/HUD/Numbers/9.png` | 103x184 |  |
| pendente | `assets/sprites/HUD/Numbers/Of.png` | 8x8 | TextureRect@NewHUD.tscn |

### HUD/Gold — 0/8 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Gold/GoldHigh.png` | 14x14 |  |
| pendente | `assets/sprites/HUD/Gold/GoldLow.png` | 6x6 |  |
| pendente | `assets/sprites/HUD/Gold/GoldLowMedium.png` | 10x13 | TextureRect@NewHUD.tscn scale=2x2 |
| pendente | `assets/sprites/HUD/Gold/GoldMax.png` | 19x17 |  |
| pendente | `assets/sprites/HUD/Gold/GoldMedium.png` | 10x13 |  |
| pendente | `assets/sprites/HUD/Gold/GoldMediumHigh.png` | 10x13 |  |
| pendente | `assets/sprites/HUD/Gold/GoldSuperHigh.png` | 19x17 |  |
| pendente | `assets/sprites/HUD/Gold/GoldVeryHigh.png` | 14x14 |  |

### HUD/Elements — 0/12 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Elements/Curse.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Dark.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Earth.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Fire.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Hit.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Ice.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Light.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Poison.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Slash.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Stone.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Thunder.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Elements/Wind.png` | 16x16 |  |

### HUD/Faces — 0/4 (0.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| HUD/Faces/Carmilla | 1 | 0 | 0.0% |
| HUD/Faces/Hector | 1 | 0 | 0.0% |
| HUD/Faces/Julia | 1 | 0 | 0.0% |
| HUD/Faces/Trevor | 1 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Faces/Carmilla/HalfBody.png` | 2400x480 | script:dialogue_entry.gd |
| pendente | `assets/sprites/HUD/Faces/Hector/HalfBody.png` | 2400x480 | Control@loading_screen.tscn ; TextureRect@loading_screen.tscn scale=2x2 AtlasTexture ; Control@in_game_menu.tscn (+2) |
| pendente | `assets/sprites/HUD/Faces/Julia/HalfBody.png` | 2400x480 | Sprite2D@shop_screen.tscn scale=0.5x0.5 frames=5x1 ; script:dialogue_entry.gd |
| pendente | `assets/sprites/HUD/Faces/Trevor/HalfBody.png` | 2400x480 | script:dialogue_entry.gd |

### HUD/Containers — 0/14 (0.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| HUD/Containers/DialogueBox | 4 | 0 | 0.0% |
| HUD/Containers/NameBox | 5 | 0 | 0.0% |
| HUD/Containers/NameBox/opaque | 5 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Containers/DialogueBox/Crop.png` | 40x40 | PanelContainer@inventory_menu.tscn 9-slice ; PanelContainer@inventory_menu.tscn scale=0x0 9-slice ; PanelContainer@inventory_menu.tscn scale=1x0 9-slice (+5) |
| pendente | `assets/sprites/HUD/Containers/DialogueBox/Crop2.png` | 40x40 |  |
| pendente | `assets/sprites/HUD/Containers/DialogueBox/Crop3.png` | 40x40 | PanelContainer@dialogue.tscn 9-slice ; PanelContainer@inventory_menu.tscn 9-slice ; PanelContainer@loading_screen.tscn 9-slice (+5) |
| pendente | `assets/sprites/HUD/Containers/DialogueBox/DialogueCursor.png` | 40x24 | Sprite2D@dialogue.tscn |
| pendente | `assets/sprites/HUD/Containers/NameBox/ArtifactBox.png` | 58x23 |  |
| pendente | `assets/sprites/HUD/Containers/NameBox/EnemyBox.png` | 58x23 | PanelContainer@enemy_box.tscn 9-slice |
| pendente | `assets/sprites/HUD/Containers/NameBox/ItemBox.png` | 58x23 | PanelContainer@full_item_box.tscn 9-slice ; PanelContainer@item_box.tscn 9-slice |
| pendente | `assets/sprites/HUD/Containers/NameBox/RelicBox.png` | 58x23 |  |
| pendente | `assets/sprites/HUD/Containers/NameBox/SkillBox.png` | 58x23 |  |
| pendente | `assets/sprites/HUD/Containers/NameBox/opaque/ArtifactBox_opaque.png` | 58x23 |  |
| pendente | `assets/sprites/HUD/Containers/NameBox/opaque/EnemyBox_opaque.png` | 58x23 |  |
| pendente | `assets/sprites/HUD/Containers/NameBox/opaque/ItemBox_opaque.png` | 58x23 |  |
| pendente | `assets/sprites/HUD/Containers/NameBox/opaque/RelicBox_opaque.png` | 58x23 |  |
| pendente | `assets/sprites/HUD/Containers/NameBox/opaque/SkillBox_opaque.png` | 58x23 |  |

### HUD/Buttons — 0/36 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Buttons/A.png` | 22x16 |  |
| pendente | `assets/sprites/HUD/Buttons/B.png` | 22x16 |  |
| pendente | `assets/sprites/HUD/Buttons/Back.png` | 16x16 | Sprite2D@inventory_menu.tscn ; TextureRect@inventory_menu.tscn ; Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/BackDown.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Buttons/BackUp.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Buttons/Circle.png` | 22x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Cross.png` | 22x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Down.png` | 16x16 | Sprite2D@inventory_menu.tscn ; Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Forward.png` | 16x16 | Sprite2D@inventory_menu.tscn ; TextureRect@inventory_menu.tscn ; Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/ForwardDown.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Buttons/ForwardUp.png` | 16x16 |  |
| pendente | `assets/sprites/HUD/Buttons/L.png` | 22x16 |  |
| pendente | `assets/sprites/HUD/Buttons/L1.png` | 32x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/L2.png` | 32x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/L3.png` | 32x16 |  |
| pendente | `assets/sprites/HUD/Buttons/LB.png` | 32x16 |  |
| pendente | `assets/sprites/HUD/Buttons/LT.png` | 32x16 |  |
| pendente | `assets/sprites/HUD/Buttons/LeftStick.png` | 22x14 |  |
| pendente | `assets/sprites/HUD/Buttons/Minus.png` | 14x14 |  |
| pendente | `assets/sprites/HUD/Buttons/Options.png` | 22x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Plus.png` | 14x14 |  |
| pendente | `assets/sprites/HUD/Buttons/R.png` | 22x16 |  |
| pendente | `assets/sprites/HUD/Buttons/R1.png` | 32x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/R2.png` | 32x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/R3.png` | 32x16 |  |
| pendente | `assets/sprites/HUD/Buttons/RB.png` | 32x16 |  |
| pendente | `assets/sprites/HUD/Buttons/RT.png` | 32x16 |  |
| pendente | `assets/sprites/HUD/Buttons/RightStick.png` | 22x14 | Sprite2D@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Select.png` | 22x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Square.png` | 22x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Triangle.png` | 22x16 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/Up.png` | 16x16 | Sprite2D@inventory_menu.tscn ; Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Buttons/X.png` | 22x16 |  |
| pendente | `assets/sprites/HUD/Buttons/Y.png` | 22x16 |  |
| pendente | `assets/sprites/HUD/Buttons/ZL.png` | 32x16 |  |
| pendente | `assets/sprites/HUD/Buttons/ZR.png` | 32x16 |  |

### HUD/Menu — 0/3 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Menu/EquipSlot.png` | 48x32 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Menu/MenuButton.png` | 158x24 | Button@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/Menu/New.png` | 32x16 | TextureRect@inventory_menu.tscn |

### HUD/Wheels — 0/3 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Wheels/RelicWheel.png` | 176x168 |  |
| pendente | `assets/sprites/HUD/Wheels/WeaponSelected.png` | 64x64 | Sprite2D@weapon_wheel.tscn |
| pendente | `assets/sprites/HUD/Wheels/WeaponWheel.png` | 176x168 | Sprite2D@weapon_wheel.tscn |

### HUD/WeaponLevels — 0/5 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/WeaponLevels/Axe.png` | 76x91 | TextureRect@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/WeaponLevels/Greatsword.png` | 76x91 | TextureRect@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/WeaponLevels/Knuckles.png` | 76x91 | TextureRect@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/WeaponLevels/Spear.png` | 76x91 | TextureRect@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/WeaponLevels/Sword.png` | 76x91 | TextureRect@inventory_menu.tscn |

### HUD/WeaponTypeIcons — 0/5 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/WeaponTypeIcons/AxeIcon.png` | 15x14 |  |
| pendente | `assets/sprites/HUD/WeaponTypeIcons/GreatswordIcon.png` | 12x12 |  |
| pendente | `assets/sprites/HUD/WeaponTypeIcons/KnuckleIcon.png` | 13x14 |  |
| pendente | `assets/sprites/HUD/WeaponTypeIcons/SpearIcon.png` | 12x12 |  |
| pendente | `assets/sprites/HUD/WeaponTypeIcons/SwordIcon.png` | 12x12 |  |

### HUD/Popups — 0/2 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Popups/BoostLabels.png` | 99x96 | Sprite2D@NewHUD.tscn scale=0.7x0.7 frames=1x4 ; Sprite2D@boost_message.tscn scale=3x0 frames=1x4 |
| pendente | `assets/sprites/HUD/Popups/DamageNumbers.png` | 80x44 |  |

### HUD/IDIcons — 0/4 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/IDIcons/Heal.png` | 64x64 |  |
| pendente | `assets/sprites/HUD/IDIcons/Heal1.png` | 32x32 | TextureRect@NewHUD.tscn scale=0.45x0.45 |
| pendente | `assets/sprites/HUD/IDIcons/RefreshingAir.png` | 32x32 | TextureRect@inventory_menu.tscn |
| pendente | `assets/sprites/HUD/IDIcons/fb1080.png` | 32x32 |  |

### HUD/Tap — 0/1 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Tap/TapUp.png` | 64x32 | Sprite2D@press_up.tscn frames=2x1 |

### HUD/Loading — 0/2 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Loading/AnimatedBackground.png` | 128x128 | TextureRect@loading_screen.tscn |
| pendente | `assets/sprites/HUD/Loading/Background.png` | 512x448 | TextureRect@loading_screen.tscn |

### HUD/Title — 1/4 (25.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/Title/Logo.png` | 1161x434 |  |
| pendente | `assets/sprites/HUD/Title/NewLogo.png` | 1427x511 | TextureRect@title_screen.tscn scale=0.5x0.5 |
| pendente | `assets/sprites/HUD/Title/PressStart.png` | 279x10 | TextureRect@title_screen.tscn scale=1.5x2 |
| feito | `assets/sprites/HUD/Title/sky.png` | 1192x670 | TextureRect@title_screen.tscn |

### HUD/NameEntry — 0/43 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/HUD/NameEntry/!.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/&.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/-.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/690882b6433a8d8e-8010e504dd25b176-r32x32-00002654.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/@.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/A.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Apostrophe.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/B.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Back.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/C.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Comma.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Cursor.png` | 48x48 | TextureRect@loading_screen.tscn scale=2x2 |
| pendente | `assets/sprites/HUD/NameEntry/D.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Dot.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/E.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/F.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/G.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/H.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/I.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/J.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/K.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/L.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/LetterBox.png` | 190x184 | PanelContainer@loading_screen.tscn 9-slice |
| pendente | `assets/sprites/HUD/NameEntry/M.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/N.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/NameBox.png` | 294x56 | PanelContainer@loading_screen.tscn 9-slice |
| pendente | `assets/sprites/HUD/NameEntry/O.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Ok.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/P.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Q.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/R.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/S.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Semicolon.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Slash.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/T.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/U.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Underscore.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/V.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/W.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/X.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Y.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/Z.png` | 32x32 |  |
| pendente | `assets/sprites/HUD/NameEntry/_.png` | 32x32 |  |

## Fase 2 — Cenário (tiles e fundos)

### Cenário/Tiles (mapas) — 0/22 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/Tiles/BossBackground.png` | 512x1536 | TileMapLayer@boss_room.tscn scale=1.6x1.6 ; TileMapLayer@boss_room.tscn |
| pendente | `assets/sprites/Tiles/Debug.png` | 288x64 | TileMapLayer@debug_1.tscn ; TileMapLayer@debug_2.tscn |
| pendente | `assets/sprites/Tiles/Entrance.png` | 512x1024 |  |
| pendente | `assets/sprites/Tiles/FagarasCave.png` | 512x1536 | TileMapLayer@after_carmilla.tscn ; TileMapLayer@artifact_room.tscn ; TileMapLayer@before_left_save_room.tscn (+12) |
| pendente | `assets/sprites/Tiles/InnocentDevilRoom.png` | 512x2048 | TileMapLayer@fairy_room.tscn scale=0.75x0.75 ; TileMapLayer@bird_room.tscn scale=0.75x0.75 |
| pendente | `assets/sprites/Tiles/OoEMonastery1.png` | 512x1024 | resource:OoE.tres |
| pendente | `assets/sprites/Tiles/OoEMonastery3.png` | 1024x2560 | TileMapLayer@ItemRoom1.tscn ; TileMapLayer@TallRoom.tscn ; TileMapLayer@after_boss.tscn (+17) |
| pendente | `assets/sprites/Tiles/OoEMonastery4.png` | 512x1408 | TileMapLayer@bone_corridor.tscn ; TileMapLayer@bone_corridor.tscn scale=1.4x1.4 ; TileMapLayer@lab_room.tscn (+3) |
| pendente | `assets/sprites/Tiles/OoEMonastery5.png` | 512x512 | TileMapLayer@boss_room.tscn ; TileMapLayer@combat_room.tscn |
| pendente | `assets/sprites/Tiles/SaveRoom.png` | 512x1024 |  |
| pendente | `assets/sprites/Tiles/ShopTiles.png` | 512x2048 | TileMapLayer@shop_room.tscn ; TileMapLayer@julia.tscn scale=0.5x0.5 |
| pendente | `assets/sprites/Tiles/TrainingRoom.png` | 512x463 | Sprite2D@training_room.tscn scale=2x2 ; Sprite2D@frame.tscn scale=2x2 AtlasTexture |
| pendente | `assets/sprites/Tiles/TrainingTiles.png` | 512x2048 | TileMapLayer@training_room.tscn |
| pendente | `assets/sprites/Tiles/WaterTemple1.png` | 512x1536 | TileMapLayer@blue_fast_water_room.tscn ; TileMapLayer@blue_first_room.tscn ; TileMapLayer@blue_icewolf_lizardman_room.tscn (+5) |
| pendente | `assets/sprites/Tiles/WaterTemple2.png` | 512x1536 | TileMapLayer@bird_room.tscn ; TileMapLayer@blue_after_rising_water.tscn ; TileMapLayer@blue_fast_water_room.tscn (+20) |
| pendente | `assets/sprites/Tiles/WaterTemple3.png` | 512x1536 | TileMapLayer@blue_after_rising_water.tscn ; TileMapLayer@blue_final_room.tscn ; TileMapLayer@blue_icewolf_lizardman_room.tscn (+13) |
| pendente | `assets/sprites/Tiles/Waterway.png` | 512x1536 | TileMapLayer@after_big_room.tscn ; TileMapLayer@after_corridor.tscn ; TileMapLayer@after_entrance.tscn (+12) |
| pendente | `assets/sprites/Tiles/WaterwayHerb.png` | 512x2048 | TileMapLayer@after_save_room.tscn ; TileMapLayer@ancient_text_room.tscn ; TileMapLayer@before_save_room.tscn (+5) |
| pendente | `assets/sprites/Tiles/iceTiles.png` | 512x2048 | TileMapLayer@relic_room.tscn |
| pendente | `assets/sprites/Tiles/mountain.png` | 512x2048 | TileMapLayer@big_room.tscn ; TileMapLayer@central_room.tscn ; TileMapLayer@fagaras_end.tscn (+10) |
| pendente | `assets/sprites/Tiles/outsideMonastery.png` | 512x1024 | TileMapLayer@big_room.tscn ; TileMapLayer@central_room.tscn ; TileMapLayer@fagaras_end.tscn (+23) |
| pendente | `assets/sprites/Tiles/sotnRoom.png` | 1600x448 | TileMapLayer@left_cave_save.tscn ; TileMapLayer@right_cave_save.tscn ; TileMapLayer@save_before_boss.tscn (+6) |

### Cenário/Tiles globais (SampleProject) — 0/12 (0.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| SampleProject/Resources | 1 | 0 | 0.0% |
| SampleProject/Sprites | 11 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `SampleProject/Resources/OoEMonastery2.png` | 1024x2048 |  |
| pendente | `SampleProject/Sprites/Button.png` | 24x24 | Sprite2D@Button.tscn |
| pendente | `SampleProject/Sprites/Collectible.png` | 32x32 | TextureRect@Game.tscn ; Sprite2D@Collectible.tscn |
| pendente | `SampleProject/Sprites/DarkTiles.png` | 512x512 | resource:Tileset.tres |
| pendente | `SampleProject/Sprites/ElevatorSprite.png` | 64x32 | Sprite2D@Elevator.tscn |
| pendente | `SampleProject/Sprites/Lava.png` | 102x34 | Sprite2D@LavaCorridor.tscn scale=2x2 frames=3x1 |
| pendente | `SampleProject/Sprites/MapItem.png` | 32x32 | Sprite2D@MapItem.tscn |
| pendente | `SampleProject/Sprites/MirageTiles.png` | 512x512 | resource:Tileset.tres |
| pendente | `SampleProject/Sprites/Pipe.png` | 32x32 | Line2D@Pipe.tscn |
| pendente | `SampleProject/Sprites/PipeWater.png` | 32x32 | Line2D@Pipe.tscn |
| pendente | `SampleProject/Sprites/Portal.png` | 240x240 | Sprite2D@MiniPortal.tscn scale=0.25x0.25 ; Sprite2D@Portal.tscn |
| pendente | `SampleProject/Sprites/Tiles.png` | 512x512 | resource:Tileset.tres |

### Cenário/Fundos (parallax) — 0/9 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/Objects/Background/BloodWaterfallSmall.png` | 2x96 | @trap_room.tscn |
| pendente | `assets/sprites/Objects/Background/FountainSideWater.png` | 330x8 | Sprite2D@fountain.tscn scale=2x2 frames=6x1 |
| pendente | `assets/sprites/Objects/Background/FountainSideWaterfall.png` | 126x49 | Sprite2D@fountain.tscn scale=2x2 frames=6x1 |
| pendente | `assets/sprites/Objects/Background/FountainWater.png` | 330x85 | Sprite2D@fountain.tscn scale=2x2 frames=6x1 |
| pendente | `assets/sprites/Objects/Background/IndigoLionHead.png` | 64x80 | Sprite2D@lion_indigo.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Background/StatueFountain.png` | 240x208 | Sprite2D@fountain.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Background/Waterfall.png` | 14x96 | Sprite2D@waterfall.tscn region |
| pendente | `assets/sprites/Objects/Background/WaterfallMedium.png` | 17x96 | Sprite2D@waterfall_medium.tscn region |
| pendente | `assets/sprites/Objects/Background/WaterfallSmall.png` | 2x96 | Sprite2D@waterfall_less_thin.tscn region ; Sprite2D@waterfall_less_thin_short.tscn region ; Sprite2D@waterfall_thin.tscn region |

## Fase 3 — Objetos

### Objetos — 1/60 (1.7%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| Objetos/BreakableWalls | 4 | 0 | 0.0% |
| Objetos/Candles | 13 | 0 | 0.0% |
| Objetos/Canisters | 1 | 0 | 0.0% |
| Objetos/Chairs | 2 | 0 | 0.0% |
| Objetos/Doors | 10 | 0 | 0.0% |
| Objetos/Elevator | 2 | 0 | 0.0% |
| Objetos/Hazards | 10 | 1 | 10.0% |
| Objetos/Other | 8 | 0 | 0.0% |
| Objetos/Platforms | 3 | 0 | 0.0% |
| Objetos/Tombstones | 4 | 0 | 0.0% |
| Objetos/cannon | 3 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/Objects/BreakableWalls/Fagaras.png` | 32x96 | Sprite2D@destructible_wall.tscn ; Sprite2D@wall.tscn |
| pendente | `assets/sprites/Objects/BreakableWalls/IndigoBluePath.png` | 36x96 | Sprite2D@blue_indigo_path_wall.tscn |
| pendente | `assets/sprites/Objects/BreakableWalls/IndigoYellowPath.png` | 68x128 | Sprite2D@yellow_path_indigo_wall.tscn |
| pendente | `assets/sprites/Objects/BreakableWalls/Waterway.png` | 32x128 | Sprite2D@waterway_wall.tscn |
| pendente | `assets/sprites/Objects/Candles/AguniCandle/AguniAirCandle.png` | 80x22 | Sprite2D@aguni_air_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Candles/AguniCandle/AguniAirCandleFire.png` | 80x22 | Sprite2D@aguni_air_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Candles/AguniCandle/JuliaCandle.png` | 80x22 | Sprite2D@julia_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Candles/AguniCandle/JuliaCandleFire.png` | 80x22 | Sprite2D@julia_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Candles/GroundBlue/MonasteryCandle.png` | 155x104 | Sprite2D@broken_candle.tscn scale=2x2 frames=5x2 ; Sprite2D@grounded_candle.tscn scale=2x2 frames=5x2 |
| pendente | `assets/sprites/Objects/Candles/GroundPurple/BrokenPurpleCandles.png` | 64x48 | Sprite2D@broken_purple_candle.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/Objects/Candles/GroundPurple/PurpleCandles.png` | 64x48 | Sprite2D@purple_candle.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/Objects/Candles/Midair/BlueCandle.png` | 14x16 | Sprite2D@candle.tscn scale=2x2 frames=2x1 |
| pendente | `assets/sprites/Objects/Candles/MidairIndigo/MidairIndigoBgOnly.png` | 80x40 | Sprite2D@indigo_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Candles/Save/SaveAirCandle.png` | 80x22 | Sprite2D@save_air_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Candles/Save/SaveAirCandleFire.png` | 80x22 | Sprite2D@save_air_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Candles/Save/SaveCandle.png` | 18x38 | Sprite2D@save_candle.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Candles/Save/SaveCandleFire.png` | 80x22 | Sprite2D@save_candle.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Canisters/Canister.png` | 18x48 | Sprite2D@canister.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Chairs/SaveChair.png` | 25x57 | Sprite2D@save_chair.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Chairs/SaveChairAura.png` | 27x59 | Sprite2D@save_chair.tscn |
| pendente | `assets/sprites/Objects/Doors/Combat/BossDoor.png` | 16x64 | StaticBody2D@combat_door.tscn ; Sprite2D@combat_door.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Doors/Combat/BossDoor2.png` | 16x64 |  |
| pendente | `assets/sprites/Objects/Doors/Combat/BossSeal.png` | 22x22 | TextureRect@NewHUD.tscn ; Sprite2D@combat_door.tscn scale=0.4x0.4 |
| pendente | `assets/sprites/Objects/Doors/Other/Gate.png` | 48x216 | Sprite2D@blue_rising_water_room.tscn scale=2x2 ; Sprite2D@indigo_gate.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Doors/SpecialRooms/DevilDoor.png` | 444x134 | @gatekeep_medusa.tscn ; @before_devil.tscn ; @fairy_room.tscn (+5) |
| pendente | `assets/sprites/Objects/Doors/SpecialRooms/DevilDoorAura.png` | 444x134 |  |
| pendente | `assets/sprites/Objects/Doors/SpecialRooms/DoorAura.png` | 444x132 | Sprite2D@animated_door.tscn scale=2.486x1.958 frames=12x2 ; Sprite2D@door.tscn scale=2.486x1.958 frames=12x2 |
| pendente | `assets/sprites/Objects/Doors/SpecialRooms/GoldenDoor.png` | 444x132 |  |
| pendente | `assets/sprites/Objects/Doors/SpecialRooms/RedDoor.png` | 740x132 | Sprite2D@animated_door.tscn scale=1.9x1.9 frames=20x2 |
| pendente | `assets/sprites/Objects/Doors/SpecialRooms/SaveDoor.png` | 444x132 | Sprite2D@door.tscn scale=1.9x1.9 frames=12x2 |
| pendente | `assets/sprites/Objects/Elevator/Chain.png` | 5x128 | Sprite2D@elevator.tscn scale=2x2 region |
| pendente | `assets/sprites/Objects/Elevator/Elevator.png` | 32x72 | Sprite2D@elevator.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Hazards/AxeHazardLong.png` | 96x120 |  |
| pendente | `assets/sprites/Objects/Hazards/AxeHazardShort.png` | 96x120 |  |
| pendente | `assets/sprites/Objects/Hazards/FlameHazard.png` | 870x174 | Sprite2D@flame_hazard.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Objects/Hazards/Guillotine/AxeHazard.png` | 64x448 | Sprite2D@axe_hazard.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Hazards/Guillotine/GuillotineChain.png` | 64x448 | Sprite2D@axe_hazard.tscn scale=2x2 region ; Sprite2D@guillotine.tscn scale=2x2 region ; Sprite2D@guillotine.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Hazards/Guillotine/GuillotineHazard.png` | 64x448 | Sprite2D@guillotine.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Hazards/Guillotine/GuillotineStart.png` | 64x448 |  |
| pendente | `assets/sprites/Objects/Hazards/Guillotine/Indigo_Temple_guillotine-alt.png` | 128x128 |  |
| pendente | `assets/sprites/Objects/Hazards/Guillotine/Indigo_Temple_guillotine.png` | 128x128 |  |
| feito | `assets/sprites/Objects/Hazards/WaterJet.png` | 611x308 | Sprite2D@blue_splash.tscn frames=1x14 |
| pendente | `assets/sprites/Objects/Other/BreakableStatue.png` | 34x101 | Sprite2D@breakable_statue.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Other/Frame.png` | 96x112 | Sprite2D@frame.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Other/IceBlock.png` | 154x160 | Sprite2D@ice_block.tscn scale=2x2 |
| pendente | `assets/sprites/Objects/Other/ShopDesk.png` | 28x21 |  |
| pendente | `assets/sprites/Objects/Other/ShopDeskBooks.png` | 22x8 | Sprite2D@julia.tscn |
| pendente | `assets/sprites/Objects/Other/Switch.png` | 128x16 | Sprite2D@switch.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/Objects/Other/WaterSurface.png` | 252x48 | Sprite2D@resizable_water.tscn frames=1x3 region ; Sprite2D@water.tscn frames=1x3 |
| pendente | `assets/sprites/Objects/Other/monasteryEntrance.png` | 69x160 | Sprite2D@monastery_entrance.tscn scale=2.3x2.3 |
| pendente | `assets/sprites/Objects/Platforms/FlippingPlatform.png` | 432x48 | Sprite2D@flipping_platform.tscn scale=2x2 frames=9x1 |
| pendente | `assets/sprites/Objects/Platforms/MonasteryPlatform.png` | 160x8 | Sprite2D@monastery_platform.tscn |
| pendente | `assets/sprites/Objects/Platforms/TemplePlatform.png` | 144x16 | Sprite2D@blue_rising_water_room.tscn scale=2x2 frames=3x1 ; Sprite2D@moving_platform_temple.tscn scale=2x2 frames=3x1 |
| pendente | `assets/sprites/Objects/Tombstones/Axe_face.png` | 7x8 | @seal_room.tscn |
| pendente | `assets/sprites/Objects/Tombstones/Bat_face.png` | 7x8 | @seal_room.tscn |
| pendente | `assets/sprites/Objects/Tombstones/Skeleton_face.png` | 7x8 | @seal_room.tscn |
| pendente | `assets/sprites/Objects/Tombstones/TombNumber.png` | 24x44 | Sprite2D@tomb_number.tscn scale=2.3x2.3 |
| pendente | `assets/sprites/Objects/cannon/cannon_body.png` | 64x39 | Sprite2D@cannon.tscn scale=2.3x2.3 |
| pendente | `assets/sprites/Objects/cannon/cannon_mouth.png` | 55x27 | Sprite2D@cannon.tscn scale=2.3x2.3 |
| pendente | `assets/sprites/Objects/cannon/lever.png` | 8x47 | Sprite2D@cannon.tscn scale=2.3x2.3 |

## Fase 4 — Inimigos

### Inimigos — 1/105 (1.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| Inimigos/(avulsos) | 28 | 0 | 0.0% |
| Inimigos/ArmorLord | 3 | 0 | 0.0% |
| Inimigos/BalloonPod | 2 | 0 | 0.0% |
| Inimigos/CaveTroll | 4 | 0 | 0.0% |
| Inimigos/Ctulhu | 3 | 0 | 0.0% |
| Inimigos/DarkOctopus | 2 | 0 | 0.0% |
| Inimigos/DeadPirate | 3 | 0 | 0.0% |
| Inimigos/Decarabia | 3 | 0 | 0.0% |
| Inimigos/DragonZombie | 4 | 1 | 25.0% |
| Inimigos/Dullahan | 5 | 0 | 0.0% |
| Inimigos/Ectoplasm | 4 | 0 | 0.0% |
| Inimigos/Frog | 1 | 0 | 0.0% |
| Inimigos/FrozenShade | 4 | 0 | 0.0% |
| Inimigos/IceWolf | 2 | 0 | 0.0% |
| Inimigos/Lizardman | 1 | 0 | 0.0% |
| Inimigos/Medusa | 6 | 0 | 0.0% |
| Inimigos/Merman | 6 | 0 | 0.0% |
| Inimigos/Procel | 4 | 0 | 0.0% |
| Inimigos/Rahab | 1 | 0 | 0.0% |
| Inimigos/RockKnight | 4 | 0 | 0.0% |
| Inimigos/SkeletonArcher | 3 | 0 | 0.0% |
| Inimigos/Slaughterer | 2 | 0 | 0.0% |
| Inimigos/Slinger | 2 | 0 | 0.0% |
| Inimigos/SpittleBone | 2 | 0 | 0.0% |
| Inimigos/Toad | 1 | 0 | 0.0% |
| Inimigos/Ukoback | 3 | 0 | 0.0% |
| Inimigos/Warg | 2 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/Enemies/ArmorKnight.png` | 1120x1140 | Sprite2D@armor_knight.tscn scale=2x2 frames=10x5 ; Sprite2D@armor_knight_statue.tscn scale=2x2 AtlasTexture |
| pendente | `assets/sprites/Enemies/AxeArmor.png` | 1275x490 | Sprite2D@axe.tscn scale=2x2 frames=17x7 ; Sprite2D@axe_armor.tscn scale=2x2 frames=17x7 |
| pendente | `assets/sprites/Enemies/Banshee.png` | 2280x480 | Sprite2D@banshee.tscn frames=30x6 ; Sprite2D@banshee.tscn scale=0.64x0.64 frames=30x6 ; Sprite2D@banshee_statue.tscn scale=2x2 AtlasTexture |
| pendente | `assets/sprites/Enemies/Bat.png` | 170x98 | Sprite2D@bat.tscn scale=2x2 frames=10x2 |
| pendente | `assets/sprites/Enemies/BlackCrow.png` | 465x558 | Sprite2D@black_crow.tscn frames=3x3 |
| pendente | `assets/sprites/Enemies/BlackPanther.png` | 825x40 | Sprite2D@black_panther.tscn frames=11x1 |
| pendente | `assets/sprites/Enemies/BlueBird.png` | 620x372 |  |
| pendente | `assets/sprites/Enemies/FloatingSkull.png` | 384x101 | Sprite2D@floating_skull.tscn frames=3x1 |
| pendente | `assets/sprites/Enemies/Ghost.png` | 192x26 | Sprite2D@ghost.tscn scale=2x2 frames=8x1 |
| pendente | `assets/sprites/Enemies/KamikazeBird.png` | 620x372 | Sprite2D@kamikaze_raven.tscn frames=4x2 |
| pendente | `assets/sprites/Enemies/MedusaHead.png` | 96x24 | Sprite2D@medusa_head.tscn frames=4x1 |
| pendente | `assets/sprites/Enemies/Skeleton.png` | 240x224 | Sprite2D@bone.tscn scale=2x2 frames=6x4 ; Sprite2D@skeleton.tscn frames=6x4 ; Sprite2D@skeleton_shatter.tscn scale=2x2 frames=6x4 |
| pendente | `assets/sprites/Enemies/SkeletonApe.png` | 648x438 |  |
| pendente | `assets/sprites/Enemies/Specter.png` | 264x128 |  |
| pendente | `assets/sprites/Enemies/SpecterLantern.png` | 44x64 |  |
| pendente | `assets/sprites/Enemies/Une.png` | 288x264 | Sprite2D@Une.tscn frames=4x2 |
| pendente | `assets/sprites/Enemies/Wave.png` | 76x80 | Sprite2D@banshee.tscn scale=1.417x1.417 ; Sprite2D@banshee.tscn scale=1.917x1.917 |
| pendente | `assets/sprites/Enemies/Zombie.png` | 800x53 | Sprite2D@zombie.tscn frames=20x1 |
| pendente | `assets/sprites/Enemies/ZombieDeadArm.png` | 14x15 | Sprite2D@zombie_shatter.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/ZombieDeadBody.png` | 14x30 | Sprite2D@zombie_shatter.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/ZombieDeadChest.png` | 20x20 | Sprite2D@zombie_shatter.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/ZombieDeadCloth.png` | 8x19 | Sprite2D@zombie_shatter.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/ZombieDeadHand.png` | 8x15 | Sprite2D@zombie_shatter.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/ZombieDeadHand2.png` | 7x13 | Sprite2D@zombie_shatter.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/ZombieDeadHead.png` | 11x11 | Sprite2D@zombie_shatter.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/bonePillar.png` | 540x160 | Sprite2D@bone_pillar.tscn scale=2x2 frames=6x4 ; Sprite2D@fireball.tscn scale=2x2 frames=6x4 |
| pendente | `assets/sprites/Enemies/bonePillarBroken.png` | 270x40 | Sprite2D@bone_pillar_dead.tscn scale=2x2 frames=3x1 |
| pendente | `assets/sprites/Enemies/boneScimitar.png` | 630x268 | Sprite2D@bone_scimitar.tscn frames=10x4 ; Sprite2D@scimitar_shatter.tscn scale=2x2 frames=10x4 |
| pendente | `assets/sprites/Enemies/ArmorLord/ArmorLord.png` | 2200x762 | Sprite2D@armor_lord.tscn frames=11x6 ; Sprite2D@armor_lord_statue.tscn scale=2x2 AtlasTexture |
| pendente | `assets/sprites/Enemies/ArmorLord/ArmorLordFireTrail.png` | 81x45 | Sprite2D@armor_lord.tscn scale=1.79x2.041 |
| pendente | `assets/sprites/Enemies/ArmorLord/ArmorLordSwing.png` | 71x62 | Sprite2D@armor_lord.tscn scale=1.685x1.859 |
| pendente | `assets/sprites/Enemies/BalloonPod/BalloonPod.png` | 304x152 | Sprite2D@balloon.tscn frames=8x4 |
| pendente | `assets/sprites/Enemies/BalloonPod/Seed.png` | 38x38 | Sprite2D@seed.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/CaveTroll/CaveTroll.png` | 474x515 | Sprite2D@cave_troll.tscn frames=6x5 |
| pendente | `assets/sprites/Enemies/CaveTroll/CaveTrollAura.png` | 632x206 | Sprite2D@cave_troll.tscn frames=8x2 |
| pendente | `assets/sprites/Enemies/CaveTroll/CaveTrollAuraWhite.png` | 632x206 | CPUParticles2D@cave_troll.tscn AtlasTexture |
| pendente | `assets/sprites/Enemies/CaveTroll/CaveTrollTongue.png` | 158x103 | TextureRect@cave_troll.tscn AtlasTexture |
| pendente | `assets/sprites/Enemies/Ctulhu/Ctulhu.png` | 2961x1080 | Sprite2D@ctulhu.tscn frames=21x9 |
| pendente | `assets/sprites/Enemies/Ctulhu/Fireball.png` | 705x120 | Sprite2D@ctulhu_fireball.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Enemies/Ctulhu/IceWave.png` | 141x120 | Sprite2D@ctulhu_ice_wave.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/DarkOctopus/DarkOctopus.png` | 704x153 | Sprite2D@dark_octopus.tscn frames=8x3 |
| pendente | `assets/sprites/Enemies/DarkOctopus/Ink.png` | 88x51 | Sprite2D@ink.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/DeadPirate/DeadPirate.png` | 654x360 | Sprite2D@dead_pirate.tscn frames=6x5 |
| pendente | `assets/sprites/Enemies/DeadPirate/DeadPiratePieces.png` | 1417x72 | Sprite2D@pirate_shatter.tscn scale=2x2 frames=13x1 |
| pendente | `assets/sprites/Enemies/DeadPirate/DeadPirateTrail.png` | 109x72 | Sprite2D@dead_pirate.tscn |
| pendente | `assets/sprites/Enemies/Decarabia/Bubbles.png` | 330x96 | CPUParticles2D@decarabia.tscn |
| pendente | `assets/sprites/Enemies/Decarabia/Dash.png` | 264x96 | Sprite2D@decarabia.tscn scale=-1x1 frames=4x1 |
| pendente | `assets/sprites/Enemies/Decarabia/Decarabia.png` | 264x288 | Sprite2D@decarabia.tscn frames=4x3 |
| removido | `assets/sprites/Enemies/DragonZombie/DragonZombie.png` | 16704x2800 |  |
| feito | `assets/sprites/Enemies/DragonZombie/DragonZombieLaser.png` | 3712x700 | Sprite2D@dragon_zombie.tscn frames=8x2 |
| pendente | `assets/sprites/Enemies/DragonZombie/DragonZombieProfile.png` | 225x153 |  |
| pendente | `assets/sprites/Enemies/DragonZombie/DragonZombieTail.png` | 464x350 | Sprite2D@dragon_zombie.tscn |
| pendente | `assets/sprites/Enemies/Dullahan/Dullahan.png` | 1500x750 | Sprite2D@Dullahan.tscn scale=2x2 frames=10x5 ; Sprite2D@Dullahan.tscn frames=10x5 |
| pendente | `assets/sprites/Enemies/Dullahan/Head.png` | 119x36 | Sprite2D@Dullahan.tscn frames=7x2 |
| pendente | `assets/sprites/Enemies/Dullahan/Projectile.png` | 752x276 | Sprite2D@dullahan_projectile.tscn scale=2x2 frames=8x1 |
| pendente | `assets/sprites/Enemies/Dullahan/Spike.png` | 288x80 | Sprite2D@dullahan_spike.tscn scale=2x2 frames=9x1 |
| pendente | `assets/sprites/Enemies/Dullahan/Sword_4.png` | 15x80 | Sprite2D@Dullahan.tscn frames=10x5 |
| pendente | `assets/sprites/Enemies/Ectoplasm/Ectoplasm.png` | 308x150 | Sprite2D@ectoplasm.tscn frames=4x2 |
| pendente | `assets/sprites/Enemies/Ectoplasm/EctoplasmParticles.png` | 924x150 |  |
| pendente | `assets/sprites/Enemies/Ectoplasm/EctoplasmParticlesGreen.png` | 924x75 | CharacterBody2D@ectoplasm.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/Ectoplasm/EctoplasmParticlesPink.png` | 924x74 | CPUParticles2D@ectoplasm.tscn |
| pendente | `assets/sprites/Enemies/Frog/Frog.png` | 532x126 | Sprite2D@frog.tscn frames=7x3 |
| pendente | `assets/sprites/Enemies/FrozenShade/Charge.png` | 61x71 | Sprite2D@frozen_shade.tscn |
| pendente | `assets/sprites/Enemies/FrozenShade/FrozenShade.png` | 549x355 | Sprite2D@frozen_shade.tscn frames=9x5 |
| pendente | `assets/sprites/Enemies/FrozenShade/Icicle.png` | 183x71 | Sprite2D@icicle.tscn scale=2x2 frames=3x1 |
| pendente | `assets/sprites/Enemies/FrozenShade/Particle.png` | 488x71 | CPUParticles2D@frozen_shade.tscn |
| pendente | `assets/sprites/Enemies/IceWolf/IceWolf.png` | 1530x1050 | Sprite2D@ice_wolf.tscn frames=15x10 ; Sprite2D@ice_wolf_corpse.tscn scale=2x2 AtlasTexture ; Sprite2D@ice_wolf_dead.tscn scale=2x2 AtlasTexture |
| pendente | `assets/sprites/Enemies/IceWolf/IceWolfProjectile.png` | 510x105 | Sprite2D@ice_wolf_projectile.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/Enemies/Lizardman/Lizardman.png` | 2448x910 | Sprite2D@lizardman.tscn frames=18x10 |
| pendente | `assets/sprites/Enemies/Medusa/Medusa.png` | 600x320 | Sprite2D@medusa.tscn frames=5x4 ; Sprite2D@medusa_statue.tscn scale=2x2 AtlasTexture |
| pendente | `assets/sprites/Enemies/Medusa/Serpent.png` | 140x18 | Sprite2D@medusa_serpent.tscn frames=7x1 |
| pendente | `assets/sprites/Enemies/Medusa/StoneCircle1.png` | 64x64 | Sprite2D@stone_circle.tscn |
| pendente | `assets/sprites/Enemies/Medusa/StoneCircle2.png` | 64x64 | Sprite2D@stone_circle.tscn |
| pendente | `assets/sprites/Enemies/Medusa/StoneCircle3.png` | 64x64 | Sprite2D@stone_circle.tscn |
| pendente | `assets/sprites/Enemies/Medusa/StoneCircle4.png` | 64x64 | Sprite2D@stone_circle.tscn |
| pendente | `assets/sprites/Enemies/Merman/Merman.png` | 368x288 | Sprite2D@merman.tscn frames=8x4 |
| pendente | `assets/sprites/Enemies/Merman/MermanBlue.png` | 368x288 |  |
| pendente | `assets/sprites/Enemies/Merman/MermanGreen.png` | 368x288 | CharacterBody2D@merman.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/Merman/MermanPurple.png` | 368x288 |  |
| pendente | `assets/sprites/Enemies/Merman/Projectile.png` | 184x72 | Sprite2D@merman_fireball.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/Enemies/Merman/ProjectileIce.png` | 184x72 | Sprite2D@merman_fireball_ice.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/Enemies/Procel/ProcelBestiary.png` | 80x55 |  |
| pendente | `assets/sprites/Enemies/Procel/ProcelBody.png` | 80x55 | TextureRect@procel.tscn AtlasTexture |
| pendente | `assets/sprites/Enemies/Procel/ProcelBubble.png` | 320x55 | CPUParticles2D@aquarius_necklace_trap.tscn ; CPUParticles2D@trident.tscn ; CPUParticles2D@procel.tscn |
| pendente | `assets/sprites/Enemies/Procel/ProcelFace.png` | 320x55 | Sprite2D@procel.tscn frames=4x1 |
| pendente | `assets/sprites/Enemies/Rahab/Rahab.png` | 2590x846 | Sprite2D@rahab.tscn scale=1x1 frames=10x1 AtlasTexture ; Sprite2D@rahab.tscn frames=10x1 AtlasTexture |
| pendente | `assets/sprites/Enemies/RockKnight/Rock.png` | 248x99 | Sprite2D@rock.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/Enemies/RockKnight/RockKnight.png` | 868x297 | Sprite2D@rock_knight.tscn frames=14x3 |
| pendente | `assets/sprites/Enemies/RockKnight/RockKnightDead.png` | 520x97 | Sprite2D@rock_knight_shatter.tscn scale=2x2 frames=8x1 |
| pendente | `assets/sprites/Enemies/RockKnight/RockShatter.png` | 448x99 | Sprite2D@rock_shatter.tscn scale=2x2 frames=8x1 |
| pendente | `assets/sprites/Enemies/SkeletonArcher/ArcherShatter.png` | 440x64 | Sprite2D@archer_shatter.tscn scale=2x2 frames=8x1 |
| pendente | `assets/sprites/Enemies/SkeletonArcher/Arrow.png` | 165x64 | Sprite2D@skeleton_arrow.tscn scale=2x2 frames=3x1 ; Sprite2D@skeleton_arrow.tscn frames=3x1 |
| pendente | `assets/sprites/Enemies/SkeletonArcher/SkeletonArcher.png` | 550x320 | Sprite2D@skeleton_archer.tscn frames=10x5 |
| pendente | `assets/sprites/Enemies/Slaughterer/Fireball.png` | 816x98 | Sprite2D@slaughterer_fireball.tscn scale=2x2 frames=6x1 |
| pendente | `assets/sprites/Enemies/Slaughterer/Slaughterer.png` | 1088x588 | Sprite2D@slaughterer.tscn frames=8x6 |
| pendente | `assets/sprites/Enemies/Slinger/Projectile.png` | 6x14 | Sprite2D@slinger_projectile.tscn scale=2x2 |
| pendente | `assets/sprites/Enemies/Slinger/Slinger.png` | 440x159 | Sprite2D@slinger.tscn frames=11x3 ; Sprite2D@slinger_shatter.tscn scale=2x2 frames=11x3 |
| pendente | `assets/sprites/Enemies/SpittleBone/SpittleBone.png` | 390x88 | Sprite2D@spittle_bone.tscn frames=6x1 |
| pendente | `assets/sprites/Enemies/SpittleBone/Venom.png` | 195x88 |  |
| pendente | `assets/sprites/Enemies/Toad/Toad.png` | 684x84 | Sprite2D@toad.tscn frames=9x2 |
| pendente | `assets/sprites/Enemies/Ukoback/Ukoback.png` | 448x64 | Sprite2D@ukoback.tscn frames=7x1 |
| pendente | `assets/sprites/Enemies/Ukoback/UkobackFlame.png` | 640x64 | Sprite2D@ukoback.tscn frames=10x1 |
| pendente | `assets/sprites/Enemies/Ukoback/UkobackProjectile.png` | 448x64 | Sprite2D@ukoback_fireball.tscn frames=7x1 |
| pendente | `assets/sprites/Enemies/Warg/Warg.png` | 1210x756 | Sprite2D@warg.tscn frames=10x7 ; Sprite2D@warg_statue.tscn scale=2x2 AtlasTexture |
| pendente | `assets/sprites/Enemies/Warg/WargExplosion.png` | 38x46 | Sprite2D@fire_pillars.tscn scale=1x3 ; Sprite2D@offensive_fire_pillars.tscn scale=1x2 |

## Fase 5 — Personagens e Familiares

### Personagens — 0/10 (0.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| Personagens/(avulsos) | 3 | 0 | 0.0% |
| Personagens/Carmilla | 1 | 0 | 0.0% |
| Personagens/Hector | 6 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/Characters/Julia.png` | 16x46 |  |
| pendente | `assets/sprites/Characters/Julia2.png` | 96x48 | Sprite2D@julia.tscn frames=3x1 |
| pendente | `assets/sprites/Characters/Trevor.png` | 320x80 | Sprite2D@trevor_npc.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/Characters/Carmilla/Carmilla.png` | 84x188 | Sprite2D@carmilla_npc.tscn scale=0.5x0.5 |
| pendente | `assets/sprites/Characters/Hector/HectorOverheadHands.png` | 990x210 |  |
| pendente | `assets/sprites/Characters/Hector/HectorSpearHands.png` | 1530x70 | Sprite2D@player.tscn frames=17x1 ; Sprite2D@whirlwind.tscn frames=18x1 |
| pendente | `assets/sprites/Characters/Hector/HectorSprite2D.png` | 1800x2730 | Sprite2D@player.tscn frames=20x39 region ; Sprite2D@whirlwind.tscn scale=2x2 frames=20x24 region ; Sprite2D@backdash_trail.tscn frames=20x39 (+4) |
| pendente | `assets/sprites/Characters/Hector/HectorSprite2DAura.png` | 1800x2730 | Sprite2D@player.tscn frames=20x39 ; Sprite2D@whirlwind.tscn frames=20x20 |
| pendente | `assets/sprites/Characters/Hector/HectorSprite2DOutline.png` | 1800x2730 | Sprite2D@outline.tscn scale=0x0 frames=20x39 |
| pendente | `assets/sprites/Characters/Hector/HectorWhirlwindHands.png` | 450x70 | Sprite2D@player.tscn scale=2x2 frames=5x1 ; Sprite2D@whirlwind.tscn scale=2x2 frames=5x1 |

### Familiares (Innocent Devils) — 0/247 (0.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| Familiares/(raiz) | 4 | 0 | 0.0% |
| Familiares/Fairy | 198 | 0 | 0.0% |
| Familiares/Flying | 38 | 0 | 0.0% |
| Familiares/Skills | 7 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/InnocentDevils/InfantFairyBody.png` | 384x144 | Sprite2D@fairy_room.tscn scale=2x2 AtlasTexture ; Sprite2D@faerie.tscn frames=12x3 |
| pendente | `assets/sprites/InnocentDevils/InfantFairyCrystal.png` | 384x144 | Sprite2D@faerie.tscn frames=12x3 |
| pendente | `assets/sprites/InnocentDevils/InfantFairySmear.png` | 96x48 | Sprite2D@faerie.tscn frames=3x1 |
| pendente | `assets/sprites/InnocentDevils/InfantFairyWings.png` | 384x240 | Sprite2D@faerie.tscn frames=12x5 |
| pendente | `assets/sprites/InnocentDevils/Fairy/FairyImage.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/FairySealed.png` | 17x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/HornetBody.png` | 384x144 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/HornetSmear.png` | 96x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/HornetWings.png` | 384x240 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly down/Hornet_down_body.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly down/Hornet_down_crystal.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly down/Hornet_down_wings-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly down/Hornet_down_wings-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly down/Hornet_down_wings-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly forward/Hornet_fwd_body.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly forward/Hornet_fwd_crystal.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly forward/Hornet_fwd_wings-0.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly forward/Hornet_fwd_wings-1.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly forward/Hornet_fwd_wings-2.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_body-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_body-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_body-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_body-3.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_crystal-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_crystal-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_crystal-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_crystal-3.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_wings-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_wings-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_wings-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly fwd end/Hornet_fwd-end_wings-3.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly up/Hornet_up_body.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly up/Hornet_up_crystal.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly up/Hornet_up_wings-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly up/Hornet_up_wings-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/fly up/Hornet_up_wings-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_body-0.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_body-1.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_body-2.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_body-3.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_body-4.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_body-5.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_crystal-0.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_crystal-1.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_crystal-2.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_crystal-3.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_crystal-4.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_crystal-5.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-0.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-1.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-10.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-11.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-2.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-3.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-4.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-5.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-6.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-7.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-8.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/idle/Hornet_idle_wings-9.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-0.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-10.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-11.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-2.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-3.1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-3.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-4.1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-4.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-5.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-6.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-7.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-8.1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-8.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_body-9.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-0.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-10.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-11.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-2.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-3.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-4.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-5.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-6.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-7.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-8.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_crystal-9.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-0.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-10.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-11.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-2.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-3.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-4.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-5.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-6.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-7.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-8.1_.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-8.2_.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-8.3_.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-8.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Hornet/individual frames/skill use/Hornet_skill_wings-9.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/LeaffleBody.png` | 384x144 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/LeaffleSmear.png` | 96x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/LeaffleWings.png` | 384x240 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/PoisonPowderBubbles.png` | 192x48 | CPUParticles2D@enemy_poison.tscn ; CPUParticles2D@poison_powder.tscn |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly down/Leaffle_down_body.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly down/Leaffle_down_crystal.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly down/Leaffle_down_wings-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly down/Leaffle_down_wings-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly down/Leaffle_down_wings-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly forward/Leaffle_fwd_body.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly forward/Leaffle_fwd_crystal.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly forward/Leaffle_fwd_wings-0.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly forward/Leaffle_fwd_wings-1.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly forward/Leaffle_fwd_wings-2.png` | 24x24 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_body-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_body-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_body-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_body-3.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_crystal-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_crystal-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_crystal-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_crystal-3.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_wings-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_wings-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_wings-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly fwd end/Leaffle_fwd-end_wings-3.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly up/Leaffle_up_body.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly up/Leaffle_up_crystal.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly up/Leaffle_up_wings-0.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly up/Leaffle_up_wings-1.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/fly up/Leaffle_up_wings-2.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_body-0.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_body-1.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_body-2.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_body-3.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_body-4.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_body-5.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_crystal-0.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_crystal-1.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_crystal-2.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_crystal-3.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_crystal-4.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_crystal-5.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-0.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-1.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-10.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-11.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-2.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-3.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-4.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-5.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-6.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-7.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-8.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/idle/Leaffle_idle_wings-9.png` | 32x40 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-0.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-10.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-11.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-2.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-3.1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-3.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-4.1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-4.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-5.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-6.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-7.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-8.1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-8.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_body-9.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-0.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-10.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-11.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-2.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-3.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-4.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-5.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-6.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-7.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-8.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_crystal-9.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-0.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-1.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-10.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-11.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-2.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-3.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-4.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-5.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-6.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-7.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-8.1_.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-8.2_.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-8.3_.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-8.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/Leaffle/individual frames/skill use/Leaffle_skill_wings-9.png` | 32x48 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/fairy.png` | 256x640 | Sprite2D@inventory_menu.tscn scale=3x3 frames=4x10 |
| pendente | `assets/sprites/InnocentDevils/Fairy/fairyblue.png` | 256x384 |  |
| pendente | `assets/sprites/InnocentDevils/Fairy/fairywings.png` | 256x384 | Sprite2D@inventory_menu.tscn frames=4x10 |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/CrowGlide.png` | 38x9 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/CrowID.png` | 430x235 | Sprite2D@crow.tscn frames=10x5 |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-00.png` | 33x28 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-01.png` | 24x28 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-02.png` | 22x31 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-03.png` | 29x32 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-04.png` | 33x27 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-05.png` | 29x17 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-06.png` | 25x24 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-07_fall_loop.png` | 43x26 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-08_fall_loop.png` | 33x26 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-09_fall_loop.png` | 9x27 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-10_fall_loop.png` | 31x28 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-11_fall_loop.png` | 43x28 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-12.png` | 40x14 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-13.png` | 21x23 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-14.png` | 26x25 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-15.png` | 33x22 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-16.png` | 37x15 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-17.png` | 37x8 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/Crow_dead_anim/Crow_dead-18.png` | 35x9 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/DashEffect.png` | 105x57 | Sprite2D@crow_dash_vfx.tscn scale=2x2 frames=5x1 |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/RoD_Crow_glide_skill.png` | 27x31 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/dash VFX/dash_glide_VFX-0.png` | 21x57 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/dash VFX/dash_glide_VFX-1.png` | 21x57 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/dash VFX/dash_glide_VFX-2.png` | 21x57 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/dash VFX/dash_glide_VFX-3.png` | 21x57 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/dash VFX/dash_glide_VFX-4.png` | 21x57 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-0.png` | 39x47 | Sprite2D@bird_room.tscn scale=2x2 |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-1.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-2.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-3.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-4.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-5.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-6.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-7.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-8.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Flying/Crow/idle/RoD_Crow_idle-9.png` | 39x47 |  |
| pendente | `assets/sprites/InnocentDevils/Skills/ID_Skill_RefreshingAir.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Skills/ID_skill_Glide.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Skills/ID_skill_Heal.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Skills/ID_skill_LuckyShot.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Skills/ID_skill_PoisonPowder.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Skills/ID_skill_ResistFireIce.png` | 32x32 |  |
| pendente | `assets/sprites/InnocentDevils/Skills/ID_skill_TimeHeal.png` | 32x32 |  |

## Fase 6 — Armas, Efeitos e Magias

### Armas — 1/103 (1.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| Armas/(avulsos) | 1 | 0 | 0.0% |
| Armas/Axes | 8 | 0 | 0.0% |
| Armas/Greatswords | 14 | 0 | 0.0% |
| Armas/Knuckles | 3 | 0 | 0.0% |
| Armas/Spears | 22 | 0 | 0.0% |
| Armas/Swords | 55 | 1 | 1.8% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/Weapons/BigWeaponTrail.png` | 55x130 | Sprite2D@bhuj.tscn scale=0.7x1 frames=1x2 ; Sprite2D@durandal.tscn scale=0.727x1 frames=1x2 ; Sprite2D@falchion.tscn scale=0.727x1 frames=1x2 (+2) |
| pendente | `assets/sprites/Weapons/Axes/Bhuj.png` | 1500x200 | Sprite2D@bhuj.tscn frames=10x2 |
| pendente | `assets/sprites/Weapons/Axes/Bullova.png` | 1500x200 |  |
| pendente | `assets/sprites/Weapons/Axes/BullovaNew.png` | 318x53 | Sprite2D@axe_throw.tscn scale=2x2 frames=6x1 ; Sprite2D@bullova.tscn frames=6x1 |
| pendente | `assets/sprites/Weapons/Axes/BullovaTrail.png` | 171x57 | Sprite2D@bullova.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Axes/GreatAxe.png` | 1500x200 | Sprite2D@great_axe.tscn frames=10x2 |
| pendente | `assets/sprites/Weapons/Axes/Mace.png` | 1500x200 |  |
| pendente | `assets/sprites/Weapons/Axes/MaceNew.png` | 258x42 | Sprite2D@mace.tscn frames=6x1 |
| pendente | `assets/sprites/Weapons/Axes/MaceTrail.png` | 147x45 | Sprite2D@mace.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Greatswords/BambooSword.png` | 1296x128 | Sprite2D@bamboo_sword.tscn frames=9x1 |
| pendente | `assets/sprites/Weapons/Greatswords/BambooSwordTrail.png` | 432x128 | Sprite2D@bamboo_sword.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Greatswords/Claymore.png` | 1296x128 | Sprite2D@claymore.tscn frames=9x1 |
| pendente | `assets/sprites/Weapons/Greatswords/ClaymoreTrail.png` | 432x128 | Sprite2D@player.tscn scale=-3.971x-1.538 frames=5x1 ; Sprite2D@claymore.tscn frames=3x1 ; Sprite2D@royal_claymore.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Greatswords/DragonKiller.png` | 1296x128 | Sprite2D@dragon_killer.tscn frames=9x1 |
| pendente | `assets/sprites/Weapons/Greatswords/DragonKillerTrail.png` | 432x128 | Sprite2D@dragon_killer.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Greatswords/Durandal.png` | 1122x164 | Sprite2D@durandal.tscn frames=11x2 |
| pendente | `assets/sprites/Weapons/Greatswords/Falchion.png` | 1122x164 | Sprite2D@falchion.tscn frames=11x2 |
| pendente | `assets/sprites/Weapons/Greatswords/GreatSword.png` | 1122x164 | Sprite2D@great_sword.tscn frames=11x2 |
| pendente | `assets/sprites/Weapons/Greatswords/NewClaymore.png` | 1122x164 | Sprite2D@royal_claymore.tscn frames=11x2 |
| pendente | `assets/sprites/Weapons/Greatswords/Nodachi.png` | 1296x128 | Sprite2D@nodachi.tscn frames=9x1 |
| pendente | `assets/sprites/Weapons/Greatswords/NodachiTrail.png` | 432x128 | Sprite2D@nodachi.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Greatswords/Zweihander.png` | 1296x128 | Sprite2D@shredder.tscn scale=-2x2 frames=9x1 ; Sprite2D@zweihander.tscn frames=9x1 |
| pendente | `assets/sprites/Weapons/Greatswords/ZweihanderTrail.png` | 432x128 | Sprite2D@zweihander.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Knuckles/BahgNahk.png` | 24x9 | Sprite2D@bahg_nahk.tscn |
| pendente | `assets/sprites/Weapons/Knuckles/BrassKnuckles.png` | 400x200 | Sprite2D@brass_knuckles.tscn ; Sprite2D@animation_parser.tscn frames=10x5 |
| pendente | `assets/sprites/Weapons/Knuckles/Cestus.png` | 16x9 | Sprite2D@cestus.tscn |
| pendente | `assets/sprites/Weapons/Spears/BambooLance.png` | 640x70 | Sprite2D@bamboo_lance.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/BambooLanceSmear.png` | 69x6 | Sprite2D@bamboo_lance.tscn |
| pendente | `assets/sprites/Weapons/Spears/BronzeSpear.png` | 640x70 | Sprite2D@bronze_spear.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/DeckBrush.png` | 640x70 | Sprite2D@deck_brush.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/DeckBrushSmear.png` | 61x11 | Sprite2D@deck_brush.tscn |
| pendente | `assets/sprites/Weapons/Spears/Dung.png` | 640x70 | Sprite2D@dung.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/Halberd.png` | 640x70 |  |
| pendente | `assets/sprites/Weapons/Spears/Lance.png` | 640x70 |  |
| pendente | `assets/sprites/Weapons/Spears/LanceSmear.png` | 66x7 | Sprite2D@dung.tscn ; Sprite2D@long_spear.tscn ; Sprite2D@naginata.tscn (+4) |
| pendente | `assets/sprites/Weapons/Spears/LongSpear.png` | 640x70 | Sprite2D@long_spear.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/Naginata.png` | 640x70 | Sprite2D@naginata.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/NewLance.png` | 640x70 | Sprite2D@new_lance.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/Partisan.png` | 640x70 |  |
| pendente | `assets/sprites/Weapons/Spears/Sarissa.png` | 640x70 |  |
| pendente | `assets/sprites/Weapons/Spears/Sasumata.png` | 640x70 | Sprite2D@whirlwind.tscn scale=6x9 frames=5x1 ; Sprite2D@whirlwind.tscn scale=2x2 frames=5x1 ; Sprite2D@sasumata.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/SasumataSmear.png` | 66x12 |  |
| pendente | `assets/sprites/Weapons/Spears/Smear.png` | 112x32 | Sprite2D@bronze_spear.tscn |
| pendente | `assets/sprites/Weapons/Spears/StretchedCircle.png` | 896x896 | Sprite2D@player.tscn scale=0.04x0.02 ; Sprite2D@whirlwind.tscn scale=0.04x0.02 |
| pendente | `assets/sprites/Weapons/Spears/Trident.png` | 640x70 | Sprite2D@trident.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/VersatileSpear.png` | 640x70 | Sprite2D@player.tscn scale=6x9 frames=5x1 ; Sprite2D@player.tscn scale=1x2 frames=5x1 ; Sprite2D@versatile_spear.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Spears/WhirlwindTrail1.png` | 369x76 |  |
| pendente | `assets/sprites/Weapons/Spears/WhirlwindTrail2.png` | 127x48 |  |
| pendente | `assets/sprites/Weapons/Swords/AdaBoomerangSwing.png` | 70x20 | @player.tscn ; Sprite2D@ada.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Swords/AdaSwing.png` | 375x34 | Sprite2D@ada.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Swords/AdaTrail.png` | 225x34 | Sprite2D@ada.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_boomerang.png` | 9x22 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing-0.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing-1.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing-2.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing-3.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing-4.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing_trail-0.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing_trail-1.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/Broadsword_swing_trail-2.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/merged/Broadsword_swing_merged-0.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/merged/Broadsword_swing_merged-1.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/merged/Broadsword_swing_merged-2.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/merged/Broadsword_swing_merged-3.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/.individual frames/merged/Broadsword_swing_merged-4.png` | 80x37 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/BroadswordBoomerangSwing.png` | 95x22 | Sprite2D@broadsword.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/BroadswordRoundTrip.png` | 13x29 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/BroadswordRoundTripTrail.png` | 20x18 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/BroadswordSheathe.png` | 1392x48 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/BroadswordSheatheTrail.png` | 858x84 |  |
| pendente | `assets/sprites/Weapons/Swords/Broadsword/Broadsword_icon_new.png` | 16x16 |  |
| pendente | `assets/sprites/Weapons/Swords/BroadswordSwing.png` | 400x37 | Sprite2D@broadsword.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Swords/BroadswordTrail.png` | 246x37 | Sprite2D@broadsword.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Swords/Broadsword_boomerang.png` | 9x22 |  |
| pendente | `assets/sprites/Weapons/Swords/Circle.png` | 512x512 | Sprite2D@shredder.tscn scale=0.12x0.12 ; Sprite2D@sword_spin.tscn scale=0.04x0.04 ; Sprite2D@faerie.tscn scale=0.01x0.01 |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_boomerang.png` | 9x20 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing-0.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing-1.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing-2.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing-3.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing-4.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing_trail-0.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing_trail-1.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/Short_Sword_swing_trail-2.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/merged/Short_Sword_swing_merged-0.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/merged/Short_Sword_swing_merged-1.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/merged/Short_Sword_swing_merged-2.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/merged/Short_Sword_swing_merged-3.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/.individual frames/merged/Short_Sword_swing_merged-4.png` | 74x31 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/BoomerangTrail.png` | 276x36 | Sprite2D@short_sword.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/ShortSwordBoomerangSwing.png` | 95x20 | Sprite2D@sword_spin.tscn scale=15x15 frames=5x1 ; Sprite2D@short_sword.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/ShortSwordRoundTrip.png` | 11x24 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/ShortSwordRoundTripTrail.png` | 16x13 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/ShortSwordSheathe.png` | 504x24 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/ShortSwordSheatheTrail.png` | 363x42 |  |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/Short_Sword_boomerang.png` | 9x20 |  |
| feito | `assets/sprites/Weapons/Swords/Short Sword/Short_Sword_icon_new.png` | 256x256 | TextureRect@inventory_menu.tscn |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/UpdatedShortSwordSheathe.png` | 1392x48 | Sprite2D@short_sword.tscn frames=29x1 ; Sprite2D@animation_parser.tscn frames=29x1 |
| pendente | `assets/sprites/Weapons/Swords/Short Sword/UpdatedShortSwordSheatheTrail.png` | 858x84 | Sprite2D@short_sword.tscn frames=13x1 ; Sprite2D@animation_parser.tscn frames=13x1 |
| pendente | `assets/sprites/Weapons/Swords/ShortSwordSwing.png` | 370x31 | Sprite2D@short_sword.tscn frames=5x1 |
| pendente | `assets/sprites/Weapons/Swords/ShortSwordTrail.png` | 222x31 | Sprite2D@short_sword.tscn frames=3x1 |
| pendente | `assets/sprites/Weapons/Swords/SwordSpinBody.png` | 9x24 |  |
| pendente | `assets/sprites/Weapons/Swords/SwordTrail.png` | 356x68 |  |

### Efeitos — 0/28 (0.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| Efeitos/(raiz) | 21 | 0 | 0.0% |
| Efeitos/Sparks | 2 | 0 | 0.0% |
| Efeitos/SpecialAttackVFX | 1 | 0 | 0.0% |
| Magias | 1 | 0 | 0.0% |
| PowerUps | 3 | 0 | 0.0% |

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/Effects/Agony.png` | 40x128 | Sprite2D@ice_wolf.tscn region ; Sprite2D@lizardman.tscn region ; Sprite2D@agony_effect.tscn region |
| pendente | `assets/sprites/Effects/BigExplosion.png` | 1848x160 | CPUParticles2D@ctulhu.tscn ; Sprite2D@rock_knight_shatter.tscn frames=12x1 ; Sprite2D@big_explosion.tscn scale=2x2 frames=12x1 |
| pendente | `assets/sprites/Effects/BlueFire.png` | 62x16 | CPUParticles2D@Dullahan.tscn |
| pendente | `assets/sprites/Effects/Charge.png` | 550x116 | Sprite2D@player.tscn frames=5x1 |
| pendente | `assets/sprites/Effects/ChargeParticles.png` | 880x116 | CPUParticles2D@player.tscn ; CPUParticles2D@crow.tscn ; CPUParticles2D@faerie.tscn |
| pendente | `assets/sprites/Effects/ChargeParticlesDecolored.png` | 880x116 | GPUParticles2D@faerie.tscn |
| pendente | `assets/sprites/Effects/Debris.png` | 160x17 | Sprite2D@debris.tscn scale=2.3x2.3 frames=10x1 ; CPUParticles2D@breakable_wall.tscn ; CPUParticles2D@indigo_blue_path_breakable_wall.tscn (+2) |
| pendente | `assets/sprites/Effects/Debris2.png` | 924x160 | CPUParticles2D@player.tscn ; CPUParticles2D@earthquake.tscn ; CPUParticles2D@armor_knight_statue_break.tscn (+11) |
| pendente | `assets/sprites/Effects/Fire.png` | 48x16 | Sprite2D@small_explosion.tscn scale=2.3x2.3 frames=4x1 |
| pendente | `assets/sprites/Effects/Fire2.png` | 62x16 | CPUParticles2D@canister.tscn ; CPUParticles2D@armor_knight.tscn ; CPUParticles2D@armor_lord.tscn (+5) |
| pendente | `assets/sprites/Effects/HitCollision.png` | 384x66 | Sprite2D@hit_particle.tscn scale=1.5x1.5 frames=6x1 |
| pendente | `assets/sprites/Effects/IceCollision.png` | 1848x160 | CPUParticles2D@player.tscn ; Sprite2D@ice_particle.tscn scale=2x2 frames=12x1 ; CPUParticles2D@crow.tscn |
| pendente | `assets/sprites/Effects/LowDebris.png` | 924x160 | Sprite2D@rock_shatter.tscn frames=6x1 |
| pendente | `assets/sprites/Effects/PerfectGuardFlash.png` | 129x51 | Sprite2D@perfect_guard.tscn |
| pendente | `assets/sprites/Effects/SmallFire.png` | 352x33 | Sprite2D@archer_shatter.tscn frames=11x1 ; Sprite2D@zombie_shatter.tscn frames=11x1 ; Sprite2D@candle_explosion.tscn scale=2x2 frames=11x1 |
| pendente | `assets/sprites/Effects/SmallFireBlue.png` | 352x33 | Sprite2D@pirate_shatter.tscn frames=11x1 |
| pendente | `assets/sprites/Effects/Smoke.png` | 924x160 | CPUParticles2D@dark_octopus.tscn |
| pendente | `assets/sprites/Effects/StoneDebris.png` | 1078x160 | CPUParticles2D@player.tscn ; Sprite2D@stone_circle.tscn frames=7x1 ; CPUParticles2D@medusa.tscn |
| pendente | `assets/sprites/Effects/WaterSplash.png` | 30x30 | Sprite2D@small_water_splash.tscn scale=2x2 ; Sprite2D@water_splash.tscn scale=2x2 |
| pendente | `assets/sprites/Effects/Wind.png` | 192x76 | GPUParticles2D@player.tscn ; GPUParticles2D@windstorm.tscn ; GPUParticles2D@whirlwind.tscn |
| pendente | `assets/sprites/Effects/floaty_64.png` | 448x448 | GPUParticles2D@player.tscn ; CPUParticles2D@player.tscn scale=0.7x0.7 ; GPUParticles2D@carmilla_npc.tscn (+25) |
| pendente | `assets/sprites/Effects/Sparks/Spark1.png` | 192x32 | CPUParticles2D@player.tscn |
| pendente | `assets/sprites/Effects/Sparks/Spark2.png` | 240x32 | CPUParticles2D@player.tscn |
| pendente | `assets/sprites/Effects/SpecialAttackVFX/Sparkles.png` | 154x160 | Sprite2D@player.tscn |
| pendente | `assets/sprites/Spells/IceFang.png` | 192x76 | Sprite2D@dullahan_fang.tscn scale=2x2 frames=6x1 |
| pendente | `assets/sprites/PowerUps/FrostShield.png` | 17x112 | Sprite2D@arctic_shield.tscn frames=1x4 |
| pendente | `assets/sprites/PowerUps/HealOrb.png` | 96x24 | Sprite2D@heal_orb.tscn scale=2x2 frames=4x1 |
| pendente | `assets/sprites/PowerUps/Icicle.png` | 1035x90 | Sprite2D@icicle.tscn scale=2x2 frames=15x3 |

## Fase 7 — Itens e Ícones

### Itens e Ícones — 0/2875 (0.0%)

| Subcategoria | Arquivos | Feitos | % |
|--------------|---------:|-------:|---|
| Itens/InventoryIcons | 578 | 0 | 0.0% |
| Itens/InventoryIcons/Materials | 51 | 0 | 0.0% |
| Itens/OtherIcons/16x16 | 2195 | 0 | 0.0% |
| Itens/Pickups/Boosters | 5 | 0 | 0.0% |
| Itens/Pickups/Coins | 1 | 0 | 0.0% |
| Itens/Pickups/EvoCrystals | 5 | 0 | 0.0% |
| Itens/Pickups/Hearts | 4 | 0 | 0.0% |
| Itens/Pickups/Orbs | 8 | 0 | 0.0% |
| assets/images/(raiz) | 22 | 0 | 0.0% |
| assets/images/WarpPreviews | 5 | 0 | 0.0% |
| assets/images/icons | 1 | 0 | 0.0% |

_Lista arquivo a arquivo desta categoria no `inventory.csv` (packs grandes; trabalhe em lotes)._

## Fase 8 — Extras

### Extras — 0/2 (0.0%)

| Status | Arquivo | Dimensoes | Uso atual |
|--------|---------|-----------|-----------|
| pendente | `assets/sprites/RoD_executable_icon-indexed.png` | 256x256 |  |
| pendente | `assets/sprites/tiled_L_64.png` | 4096x64 |  |

