# Upscaling de sprites — pixel art high-resolution

Plano de trabalho para levar o jogo de 0% a 100% em "pixel art high-res", sprite por sprite,
sem quebrar cenas nem colisões. **Ordem:** HUD → Cenário → Objetos → Inimigos → o resto.

## Arquivos desta pasta

| Arquivo | Para que serve |
|---|---|
| `index.html` | **Painel visual** (abre no navegador): miniaturas de todos os sprites, pastas por fase/categoria, busca, filtro de status e zoom ao clicar. Regerado pelo script. |
| `README.md` | Este guia (método, ordem, armadilhas). |
| `INVENTORY.md` | Lista completa por fase/categoria, com tamanho, status e uso atual de cada PNG (gerada). |
| `inventory.csv` | A mesma lista em CSV (inclui os ~2.800 ícones de itens). |
| `baseline.json` | "Fotografia" (dimensões + sha1) dos PNGs originais. É a régua do progresso: **não edite**. |
| `manual.json` | Criado sob demanda por `--mark` (ver abaixo). |

Ferramenta: **`tools/upscale_progress.py`** (Python 3.8+ puro, sem dependências).

```bash
python3 tools/upscale_progress.py                  # resumo por fase + próximos passos
python3 tools/upscale_progress.py --detail         # resumo com subcategorias
python3 tools/upscale_progress.py --list HUD       # lista arquivos (filtro por trecho do caminho)
python3 tools/upscale_progress.py --next 20        # próximos 20 sprites pendentes, na ordem das fases
python3 tools/upscale_progress.py --write-inventory # regenera INVENTORY.md, inventory.csv e index.html
python3 tools/upscale_progress.py --write-html      # regenera só o painel index.html
python3 tools/upscale_progress.py --mark <arquivo>  # marca como feito manualmente (ex.: trocado por arquivo na pasta New/)
python3 tools/upscale_progress.py --unmark <arquivo>
python3 tools/upscale_progress.py --json           # saída para scripts
```

Para ver tudo visualmente, abra **`docs/upscale/index.html`** no navegador (funciona direto do
disco, sem servidor): miniaturas em pixel art, diretório de cada grupo, busca por nome/pasta, filtro
por status, botão "Copiar caminho" e zoom ao clicar. Ele é regerado junto com o inventário
(`--write-inventory` / `--write-html`).

O status é automático: **qualquer PNG cujo conteúdo (sha1) mude em relação ao `baseline.json`
conta como "feito"**. Basta substituir o arquivo no mesmo caminho. Arquivos apagados aparecem
como `removido` (não contam como feitos, a menos que você use `--mark`). Arquivos novos (fora do
baseline, ex. pasta `New/`) aparecem em `--list-novos`.

---

## 1. Diagnóstico atual do projeto (levantamento feito)

- **Resolução lógica:** 864x480 (`project.godot`), `stretch/mode = canvas_items`, `scale_mode = keep`.
  PNGs importados sem mipmaps (`mipmaps/generate=false`). Fontes `.ttf`/`.otf` em `HUD/Font` **não** entram no upscale.
- **Cenário:** tiles de **32x32**, 16 colunas por folha (PNGs de 512 px de largura) em
  `assets/sprites/Tiles/*.png` (22 folhas). `SampleProject/Resources/Tileset.tres` e os TileSets das
  salas usam `texture_region_size = Vector2i(32, 32)`; ~117 cenas de sala referenciam tilesets.
  - Já desenhadas nativamente em 32 px (1 px de arte = 1 px do viewport): `Entrance`, `OoEMonastery1`,
    `TrainingRoom`, `iceTiles`, `outsideMonastery`.
  - Ainda são **arte de 16 px ampliada 2x** (blocos 2x2 idênticos, pixels "gordos"): `BossBackground`,
    `Debug`, `FagarasCave`, `InnocentDevilRoom`, `OoEMonastery3/4/5`, `SaveRoom`, `ShopTiles`,
    `TrainingTiles`, `WaterTemple1/2/3`, `Waterway`, `WaterwayHerb`, `mountain`, `sotnRoom` (17 folhas).
    São o alvo mais óbvio da Fase 2: redesenhar nativo em 32 px não exige mexer em nenhuma cena.
  - Tiles globais avulsos em `SampleProject/Sprites/` (`Tiles.png`, `DarkTiles.png`, `MirageTiles.png`,
    `Lava.png`, `Portal.png`, etc.) e 1 em `SampleProject/Resources/`.
- **Personagens e inimigos:** spritesheets com `hframes`/`vframes`. A escala no nó `Sprite2D` é irregular:
  - a maioria dos inimigos usa `scale = Vector2(2, 2)` (ex.: `armor_knight.tscn` — folha 1120x1140 em
    grade 10x5 → frame 112x228, exibido a 2x; `bat.tscn`; `axe_armor.tscn`; `dullahan.tscn`…);
  - alguns já estão em 1x (`skeleton.tscn` — frame 40x56; Hector em `player.tscn` — frame 90x70);
  - escala quebrada: `armor_lord.tscn` (~1.68x1.86), `banshee.tscn` (0.64);
  - folhas muito grandes: `DragonZombie.png` (16704x2800), `Ctulhu.png` (2961x1080).
  Ou seja: hoje os personagens/inimigos têm pixels **2x mais grossos** que os tiles. O upscale 2x
  (dimensões ×2 + escala do nó ÷2) iguala todo mundo à grade fina dos tiles.
- **HUD:** o HUD em uso é `SampleProject/extra_scenes/HUD/NewHUD.tscn` (instanciado em `Game.tscn`).
  Ele já mistura arte nova com antiga:
  - **Já em `HUD/InGameHUD/New/`:** `Body.png` (167x70, `PanelContainer` 9-slice, scale 2), `IDBody.png`
    (107x24, 9-slice, scale 2), `GuardHealth.png` (14x13), `Numbers/0..9.png` (5x8).
  - **Ainda antigas no `NewHUD.tscn`:** `InGameHUD/BossBar1.png` e `BossBar2.png` (5x6, fill de
    `TextureProgressBar`), `BossDamage.png` (5x6), `BossBodyBar.png` (195x3, scale 2.8), `Fog.png`
    (1024x28, `AtlasTexture`, scale 0.5), `GuardLabel.png` (21x7, scale 0.44), `Health.png`/`Hearts.png`
    e `MPBars/Mana*.png` (5x3, fills), `Heart.png` (7x7, scale 0.25), `boss_HUD_body.png` (346x34, scale 1.8),
    `boss_HUD_divisions.png` (346x34), `Numbers/0,5,Of.png` (6x8/8x8), `Gold/GoldLowMedium.png` (10x13,
    scale 2), `Popups/BoostLabels.png` (99x96, 4 frames), `IDIcons/Heal1.png` (32x32, scale 0.45),
    `Objects/Doors/Combat/BossSeal.png` (22x22), fontes TTF.
  - **Carregados por código/pasta:** `ImageNumber.gd` monta os dígitos a partir de
    `res://assets/sprites/HUD/InGameHUD/New/Numbers/` com `custom_minimum_size = Vector2(5, 8)`;
    `LetterBox.gd` monta as letras de `HUD/NameEntry/` em botões de 64x64 (`BUTTON_SIZE`).
  - **Pixels "na mão" no código que precisam acompanhar o sprite:** `damage_numbers.gd`
    (`NUMBER_WIDTH = 8`, `NUMBER_HEIGHT = 11` para `Popups/DamageNumbers.png` 80x44);
    `ImageNumber.gd` (+ `custom_minimum_size` dos nós no `NewHUD.tscn`); `LetterBox.gd`;
    `Faces/*/HalfBody.png` (atlas 2400x480 cortado por `AtlasTexture region = Rect2(100, 0, 360, 280)`
    etc. em `loading_screen.tscn`, `in_game_menu.tscn`, `shop_screen.tscn`, `dialogue_entry.gd`);
    `gold_value_hud.gd` (array de 8 ícones de ouro).

---

## 2. Regra de ouro do upscale 2x

> **Novo PNG = 2x largura × 2x altura, mesma quantidade de frames/colunas/linhas; escala do nó ÷ 2.**

Assim o sprite continua **do mesmo tamanho na tela**, com o dobro de detalhe, e **nada de física,
colisão, posição ou tile muda**.

1. **Dimensões ×2** e mantenha a grade: folhas com `hframes`/`vframes` continuam com os mesmos
   `hframes`/`vframes` (o frame dobra sozinho: `textura / hframes`). Não mude a posição/âncora do
   personagem dentro do frame.
2. **Escala do nó ÷2** (olhe o uso atual no `INVENTORY.md` ou em `--list`):
   - `Sprite2D`/`AnimatedSprite2D` com `scale = (2, 2)` → `(1, 1)`; com escala 1 → `(0.5, 0.5)`;
     escala quebrada (ex. `1.68, 1.86`) → metade (ideal: redesenhe para caber em escala limpa).
   - `TextureRect`/`Control`: metade em `scale` (ou dimensões/offsets ×2 quando for o caso).
   - **9-slice** (`StyleBoxTexture`/`NinePatchRect`): dobre os `texture_margin_*` (ex.: `New/Body.png`
     usa margens 70/22).
   - **`AtlasTexture`/`region_rect`**: multiplique `region`/`region_rect` por 2 (é o caso das `Faces`,
     do `Fog` e de vários ícones).
   - **`TextureProgressBar`** (barras `5x3`, `5x6`): são texturas de preenchimento esticadas; se dobrar
     a textura, ajuste a escala do nó ou o tamanho do controle para a barra não crescer.
3. **TileSet:** se a folha de tiles for redesenhada **nativa em 32 px** (mesmas 512 px de largura,
  mesma grade 16 colunas), **não precisa mexer em nada**: mesmos ids de atlas, `texture_region_size`
  e `tile_size` continuam 32. Só se um dia você for para tiles de 64 px é que `texture_region_size`
  passa a 64 (e `tile_size` continua 32 para o mundo não mudar).
4. **Salve no mesmo caminho/nome.** Os `.import` e `.uid` continuam válidos; o Godot reimporta ao
   focar a janela. Não edite `.import`/`.uid`.
5. **Se precisar de tamanho maior na tela**, isso é uma decisão à parte (não é upscale): muda layout,
   UI e sensação de jogo. O padrão é manter o tamanho.
6. **Fontes e sons ficam fora.** Só PNGs entram no baseline.

---

## 3. Ordem de trabalho (0% → 100%)

Números do baseline inicial (hoje: **0/3669**). Para o progresso atual, rode o script.

### Fase 1 — HUD (196 arquivos)
1. `HUD/InGameHUD` (39) — **comece por aqui**: terminar as texturas antigas que o `NewHUD.tscn`
   ainda usa (lista no item 1 do diagnóstico) + `MPBars` + `New/`. Muitas são minúsculas (5x3, 5x6,
   6x8): redesenhe em 10x6, 10x12, 12x16 exatos. **9-slice**: dobre as margens; `AtlasTexture`/`Fog`:
   dobre a `region`.
2. `HUD/Numbers` (11) e `HUD/InGameHUD/New/Numbers` (10) — dígitos 6x8/5x8 → 12x16/10x16.
   Atualize `ImageNumber.gd` (`custom_minimum_size`) e os `custom_minimum_size = Vector2(5, 8)`
   dos nós no `NewHUD.tscn`; `Numbers/Of.png` idem.
3. `HUD/Gold` (8), `HUD/Elements` (12), `HUD/WeaponTypeIcons` (5), `HUD/IDIcons` (4), `HUD/Popups` (2).
   `DamageNumbers.png` (80x44 = 10x4 células): dobre `NUMBER_WIDTH`/`NUMBER_HEIGHT` em `damage_numbers.gd`.
4. `HUD/Containers` (14 — `NameBox` 58x23 e `opaque/`, `DialogueBox` 40x40/40x24) → `HUD/Buttons` (36,
   uniformes 16x16/22x16/32x16) → `HUD/Menu` (3), `HUD/Wheels` (3), `HUD/WeaponLevels` (5).
5. `HUD/Faces` (4 — `HalfBody.png` 2400x480): são atlas cortados por `Rect2` em cenas; dobre cada
   `region`/`region_rect` junto (procure `HalfBody` nos `.tscn`).
6. `HUD/Loading` (2), `HUD/Title` (4 — `NewLogo.png`, `PressStart.png`, `sky.png`), `HUD/Tap` (1),
   `HUD/NameEntry` (43 — lote uniforme 32x32; `LetterBox.gd` usa `BUTTON_SIZE = 64x64`, então
   continue exibindo em 64x64).

### Fase 2 — Cenário (43)
- `Cenário/Tiles (mapas)` (22): prioridade para as 17 folhas que ainda são arte 16px ampliada 2x;
  redesenhe nativo em 32 px mantendo a grade e o lugar de cada tile (os ids de atlas das salas são
  coordenadas — não mude o layout). As 5 nativas são o padrão de qualidade/estilo.
- `Cenário/Tiles globais (SampleProject)` (12): `SampleProject/Sprites/*.png` + `Resources/OoEMonastery2.png`.
- `Cenário/Fundos (parallax)` (9): `Objects/Background/*` (cachoeiras, fontes) — confira se são
  tileáveis/esticados (`repeat`, `Parallax2D`) ao dobrar.

### Fase 3 — Objetos (60)
`BreakableWalls` (4), `Candles` (13), `Canisters` (1), `Chairs` (2), `Doors` (10), `Elevator` (2),
`Hazards` (10), `Other` (8), `Platforms` (3), `Tombstones` (4), `cannon` (3).
Cada PNG tem cena própria: ajuste só a escala do `Sprite2D` (e `hframes`/`vframes` iguais).
Cuidado com `AnimationPlayer` que anima `position`/`frame` e com plataformas/portas
(`Platforms`, `Doors` — `444x132` etc.), que costumam ter hitbox/posição amarradas ao desenho.

### Fase 4 — Inimigos (105)
28 folhas avulsas em `Enemies/*.png` + 38 pastas (`ArmorKnight` é avulso; `ArmorLord` (3), `BalloonPod` (2),
`CaveTroll` (4), `Ctulhu` (3), `DarkOctopus` (2), `DeadPirate` (3), `Decarabia` (3), `DragonZombie` (4),
`Dullahan` (5), `Ectoplasm` (4), `Frog` (1), `FrozenShade` (4), `IceWolf` (2), `Lizardman` (1), `Medusa` (6),
`Merman` (6), `Procel` (4), `Rahab` (1), `RockKnight` (4), `SkeletonArcher` (3), `Slaughterer` (2),
`Slinger` (2), `SpittleBone` (2), `Toad` (1), `Ukoback` (3), `Warg` (2)).
Comece pelos inimigos comuns (Skeleton, Bat, Zombie…) e deixe por último os chefes/folhas gigantes
(`DragonZombie.png` 16704x2800 — redesenhe por partes/frames; folhas muito grandes podem nem abrir
confortavelmente em tool única). Projéteis/efeitos de inimigo (`Fireball`, `Ink`, `Bubble`, `Arrow`…)
entram junto. Procure no script do inimigo números em pixels do frame (offsets de spawn, `Rect2`,
`region_rect`) antes de dobrar a folha.

### Fase 5 — Personagens e Familiares (257)
`Personagens` (10 — `Hector/HectorSprite2D.png` 1800x2730 grade 20x39, `HectorSprite2DAura`, `HectorSprite2DOutline`,
mãos, `Carmilla`, `Julia`, `Trevor`) e `Familiares/Innocent Devils` (247 — `Fairy` 198 arquivos em
frames individuais 32x48/32x40/32x32, `Flying` 38, `Skills` 7). Aqui o Hector já está em 1x (escala 1):
o "upscale 2x" significa frames 180x140 e `scale = 0.5` no `Sprite2D` (ou manter como está e tratar
como referência de densidade final — decida o estilo antes).

### Fase 6 — Armas, Efeitos e Magias (131)
`Armas` (103: `Swords` 55, `Spears` 22, `Greatswords` 14, `Axes` 8, `Knuckles` 3, 1 avulso), `Efeitos`
(28: `Effects/*` 24 + `Spells` 1 + `PowerUps` 3). Armas são folhas de animação de ataque: mesma
regra (folha ×2, `hframes`/`vframes` iguais, escala ÷2). Efeitos/partículas costumam ser esticados
ou modulados — teste visual.

### Fase 7 — Itens e Ícones (2875)
`Items/OtherIcons/16x16` (2195), `Items/InventoryIcons` (578 + `Materials` 51), `Items/Pickups` (23),
e `assets/images` (30: telas de técnicas, `WarpPreviews` 950x950, logo, ícone). Packs enormes de 16x16:
trabalhe em lotes (por tipo/pasta) e considere gerar atlas/folhas para performance. `inventory.csv`
lista arquivo a arquivo.

### Fase 8 — Extras (2)
`RoD_executable_icon-indexed.png` (256x256), `tiled_L_64.png`.

---

## 4. Fluxo prático por sprite (passo a passo)

1. **Escolha o próximo:** `python3 tools/upscale_progress.py --next 10` (ou `--list HUD/InGameHUD`).
2. **Veja onde o sprite é usado e em que escala:** `python3 tools/upscale_progress.py --list <trecho>`
   mostra `Tipo@Cena scale=... frames=...` (quando o uso é estático em cena; carregado por script/pasta
   aparece vazio — procure com `grep` no `SampleProject/`).
3. **Produza o PNG 2x:**
   - Abra o original no Aseprite (ou ferramenta de pixel art). Duplique em 2x **nearest/sem suavização**
     apenas como guia de posicionamento e redesenhe por cima com mais detalhe (mais cores,
     sombreamento/contorno coerentes com os tiles em 32 px e com a HUD nova `New/Body.png`).
   - Se usar IA/gerador de imagem, trate o resultado como rascunho: volte para a grade de pixels real
     (nearest, quantizar paleta, sem pixels "meio-termo" fora do grid) — ver skill `create-game-assets`.
   - Exporte PNG com transparência real (sem fundo xadrez embutido), dimensões exatas 2x, mesmo
     nome de arquivo, mesma grade de frames.
4. **Substitua o arquivo no mesmo caminho.** Não mexa em `.import`/`.uid` (Godot reimporta).
5. **Ajuste o nó na cena:** escala ÷2 (Sprite2D/AnimatedSprite2D/Control), margens 9-slice ×2,
   `region`/`region_rect` ×2, constantes em pixels de scripts (ex.: `ImageNumber.gd`,
   `damage_numbers.gd`, `LetterBox.gd`) quando for o caso.
6. **Teste:** rode a cena/sala no Godot e compare visualmente (antes/depois) e o comportamento
   (colisão, hitbox, animação). Veja o console por erros.
7. **Meça:** `python3 tools/upscale_progress.py` — o arquivo vira `feito` e o % sobe. Para atualizar
   o painel visual/inventário: `python3 tools/upscale_progress.py --write-inventory` e recarregue o
   `index.html` no navegador.
8. **Commit pequeno e temático** (ex.: `HUD: números 2x (12x16)`), para poder revisar/reverter por lote.

> Se você preferir salvar a arte nova em pasta separada (estilo `InGameHUD/New/`) em vez de
> substituir o original: o PNG novo aparece em `--list-novos`, e o antigo continua `pendente`.
> Quando a cena passar a usar o novo (e o antigo for removido), rode
> `python3 tools/upscale_progress.py --mark <caminho-antigo>` para contabilizar. O caminho
> recomendado é substituir no mesmo caminho (progresso 100% automático).

---

## 5. Armadilhas (resumo)

- **Não mude o layout de folhas:** `hframes`/`vframes` e a posição de cada frame devem ser mantidos,
  só multiplicados por 2 em pixels. O `AnimationPlayer` referencia `Sprite2D:frame` — continua igual.
- **Escala não inteira** (ex.: `armor_lord` 1.68x1.86): ao dividir por 2 fica 0.84x0.93; o ideal é
  redesenhar num frame limpo e deixar escala 1 (ou 0.5).
- **9-slice e AtlasTexture:** sempre multiplique margens e regiões por 2 — é o erro mais comum ao
  trocar um PNG mantendo o mesmo caminho (a arte aparece cortada/esticada).
- **Texturas 5x3 / 5x6**: são preenchimentos de barra esticados, não sprites "quadrados"; ajuste o
  controle/`scale`, não só o PNG.
- **Código com pixels fixos:** `ImageNumber.gd`, `damage_numbers.gd`, `LetterBox.gd`,
  `Region` das `Faces`, `gold_value_hud.gd`. Faça `grep` do nome do PNG no `SampleProject/`.
- **Tiles:** mesma grade e mesmos ids de atlas; nunca recorte/desloque a grade (senão todas as salas
  trocam de tile). Folhas com 512 px de largura = 16 colunas.
- **Parallax/fundos:** mantenha dimensões compatíveis com `repeat`/tiling ao dobrar.
- **Filtro/importação:** mantenha nearest, sem mipmaps (o projeto já está assim). Não deixe o
  Aseprite exportar com blur/dithering automático.
- **Sem "pseudo pixel art":** cada pixel do PNG deve ser um pixel real da arte (sem cores
  intermediárias de redimensionamento). Verifique abrindo em zoom 800% no Aseprite.
- **Identidade:** a silhueta, paleta, contorno e proporções devem continuar reconhecíveis — é a
  mesma personagem/objeto, só com mais resolução.

---

## 6. Decisões de estilo (para alinhar antes de acelerar)

1. **Fator:** 2x (recomendado: alinha os personagens/inimigos de escala 2 à grade fina dos tiles de
   32 px) ou 4x?
2. **Abordagem:** redesenho "hi-bit" (mais cores/sombreamento, como `New/Body.png`) ou upscale + retoque
   preservando ao máximo o original?
3. **Substituir no mesmo caminho** (recomendado) ou continuar usando pastas `New/`?
4. **Sprite-piloto:** começar por um grupo pequeno da HUD (ex.: `Numbers` 6x8 + `New/Numbers` 5x8 →
   12x16/10x16) para fixar o estilo antes de seguir.

> Referência de direção de arte e QA de raster: skill `create-game-assets` (`references/art-direction.md`,
> `references/raster-pipeline.md`, `scripts/asset_report.py`).
