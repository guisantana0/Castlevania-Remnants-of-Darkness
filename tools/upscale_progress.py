#!/usr/bin/env python3
"""Progresso do upscaling de sprites (pixel art high-resolution).

Compara os PNGs atuais do projeto com a "fotografia" original em
docs/upscale/baseline.json (dimensoes + sha1). Qualquer PNG modificado
(substituido pela versao 2x) conta como "feito" automaticamente.

Uso:
    python3 tools/upscale_progress.py                # resumo + proximos passos
    python3 tools/upscale_progress.py --detail       # inclui subcategorias
    python3 tools/upscale_progress.py --list HUD/Numbers
    python3 tools/upscale_progress.py --next 20
    python3 tools/upscale_progress.py --write-inventory   # INVENTORY.md + inventory.csv + index.html
    python3 tools/upscale_progress.py --write-html        # somente o painel docs/upscale/index.html
    python3 tools/upscale_progress.py --mark assets/sprites/HUD/Numbers/0.png
    python3 tools/upscale_progress.py --json

Somente stdlib do Python 3.8+. Ver docs/upscale/README.md.
"""
import argparse
import csv
import hashlib
import html as html_lib
import json
import os
import re
import struct
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "upscale"
BASELINE_PATH = DOCS / "baseline.json"
MANUAL_PATH = DOCS / "manual.json"
INVENTORY_MD = DOCS / "INVENTORY.md"
INVENTORY_CSV = DOCS / "inventory.csv"

SCAN_DIRS = (
    "assets/sprites",
    "assets/images",
    "SampleProject/Sprites",
    "SampleProject/Resources",
)
SKIP_PARTS = {".godot", ".git", "addons", "docs", ".opencode", "tools"}

PHASES = [
    ("1", "HUD"),
    ("2", "Cenario (tiles e fundos)"),
    ("3", "Objetos"),
    ("4", "Inimigos"),
    ("5", "Personagens e Familiares"),
    ("6", "Armas, Efeitos e Magias"),
    ("7", "Itens e Icones"),
    ("8", "Extras"),
]

CATEGORY_ORDER = {
    "1": [
        "HUD/InGameHUD",
        "HUD/Numbers",
        "HUD/Gold",
        "HUD/Elements",
        "HUD/Faces",
        "HUD/Containers",
        "HUD/Buttons",
        "HUD/Menu",
        "HUD/Wheels",
        "HUD/WeaponLevels",
        "HUD/WeaponTypeIcons",
        "HUD/Popups",
        "HUD/IDIcons",
        "HUD/Tap",
        "HUD/Loading",
        "HUD/Title",
        "HUD/NameEntry",
    ],
    "2": [
        "Cenario/Tiles (mapas)",
        "Cenario/Tiles globais (SampleProject)",
        "Cenario/Fundos (parallax)",
    ],
    "3": ["Objetos"],
    "4": ["Inimigos"],
    "5": ["Personagens", "Familiares (Innocent Devils)"],
    "6": ["Armas", "Efeitos"],
    "7": ["Itens e Icones", "Imagens (UI/arte)"],
    "8": ["Extras"],
}

# Acentos so na apresentacao (chaves internas ficam ASCII para o CSV).
PRETTY = {
    "Cenario/Tiles (mapas)": "Cenário/Tiles (mapas)",
    "Cenario/Tiles globais (SampleProject)": "Cenário/Tiles globais (SampleProject)",
    "Cenario/Fundos (parallax)": "Cenário/Fundos (parallax)",
    "Itens e Icones": "Itens e Ícones",
}

PHASE_TITLES = {
    "1": "HUD",
    "2": "Cenário (tiles e fundos)",
    "3": "Objetos",
    "4": "Inimigos",
    "5": "Personagens e Familiares",
    "6": "Armas, Efeitos e Magias",
    "7": "Itens e Ícones",
    "8": "Extras",
}


# --------------------------------------------------------------------------
# Leitura dos arquivos
# --------------------------------------------------------------------------

def png_size(path):
    with open(str(path), "rb") as f:
        head = f.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def write_lf(path, text):
    with open(str(path), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def sha1_file(path):
    digest = hashlib.sha1()
    with open(str(path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scan_files(cached=None):
    """Le os PNGs do projeto. Se `cached` (baseline) tiver mtime+tamanho iguais,
    reaproveita o sha1 sem reler o arquivo (deixa a execucao rapida em WSL)."""
    cached = cached or {}
    files = {}
    for rel_dir in SCAN_DIRS:
        base = ROOT / rel_dir
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*.png")):
            rel = p.relative_to(ROOT).as_posix()
            st = p.stat()
            mtime = st.st_mtime_ns
            old = cached.get(rel)
            if old and old.get("m") == mtime and old.get("b") == st.st_size:
                files[rel] = {
                    "w": old["w"],
                    "h": old["h"],
                    "sha1": old["sha1"],
                    "m": mtime,
                    "b": st.st_size,
                }
                continue
            size = png_size(p)
            if size is None:
                continue
            files[rel] = {
                "w": size[0],
                "h": size[1],
                "sha1": sha1_file(p),
                "m": mtime,
                "b": st.st_size,
            }
    return files


def load_baseline():
    if not BASELINE_PATH.exists():
        sys.exit(
            "Baseline ausente: %s\nRode: python3 tools/upscale_progress.py --init-baseline"
            % BASELINE_PATH
        )
    return json.loads(BASELINE_PATH.read_text(encoding="utf-8"))


def save_baseline(files):
    DOCS.mkdir(parents=True, exist_ok=True)
    write_lf(
        BASELINE_PATH,
        json.dumps(files, indent=0, sort_keys=True, ensure_ascii=False) + "\n",
    )


def load_manual():
    if MANUAL_PATH.exists():
        try:
            return json.loads(MANUAL_PATH.read_text(encoding="utf-8"))
        except ValueError:
            return {}
    return {}


def save_manual(manual):
    DOCS.mkdir(parents=True, exist_ok=True)
    write_lf(MANUAL_PATH, json.dumps(manual, indent=2, sort_keys=True, ensure_ascii=False) + "\n")


# --------------------------------------------------------------------------
# Classificacao (fase / categoria / subcategoria)
# --------------------------------------------------------------------------

def classify(rel):
    parts = rel.split("/")

    if rel.startswith("assets/sprites/HUD/"):
        rest = parts[3:]
        if len(rest) > 1:
            cat = "HUD/" + rest[0]
            sub = "HUD/" + "/".join(rest[:-1])
        else:
            cat = "HUD/(raiz)"
            sub = "HUD/(raiz)"
        return "1", cat, sub

    if rel.startswith("assets/sprites/Tiles/"):
        return "2", "Cenario/Tiles (mapas)", "Tiles"

    if rel.startswith("SampleProject/Sprites/") or rel.startswith("SampleProject/Resources/"):
        return "2", "Cenario/Tiles globais (SampleProject)", "/".join(parts[:2])

    if rel.startswith("assets/sprites/Objects/Background/"):
        return "2", "Cenario/Fundos (parallax)", "Objects/Background"

    if rel.startswith("assets/sprites/Objects/"):
        rest = parts[3:]
        folder = rest[0] if len(rest) > 1 else "(raiz)"
        return "3", "Objetos", "Objetos/" + folder

    if rel.startswith("assets/sprites/Enemies/"):
        rest = parts[3:]
        name = rest[0] if len(rest) > 1 else "(avulsos)"
        return "4", "Inimigos", "Inimigos/" + name

    if rel.startswith("assets/sprites/Characters/"):
        rest = parts[3:]
        name = rest[0] if len(rest) > 1 else "(avulsos)"
        return "5", "Personagens", "Personagens/" + name

    if rel.startswith("assets/sprites/InnocentDevils/"):
        rest = parts[3:]
        name = rest[0] if len(rest) > 1 else "(raiz)"
        return "5", "Familiares (Innocent Devils)", "Familiares/" + name

    if rel.startswith("assets/sprites/Weapons/"):
        rest = parts[3:]
        name = rest[0] if len(rest) > 1 else "(avulsos)"
        return "6", "Armas", "Armas/" + name

    if rel.startswith("assets/sprites/Effects/"):
        rest = parts[3:]
        name = rest[0] if len(rest) > 1 else "(raiz)"
        return "6", "Efeitos", "Efeitos/" + name

    if rel.startswith("assets/sprites/Spells/"):
        return "6", "Efeitos", "Magias"

    if rel.startswith("assets/sprites/PowerUps/"):
        return "6", "Efeitos", "PowerUps"

    if rel.startswith("assets/sprites/Items/"):
        rest = parts[3:]
        folder = "/".join(rest[:-1]) if len(rest) > 1 else "(raiz)"
        return "7", "Itens e Icones", "Itens/" + folder

    if rel.startswith("assets/images/"):
        rest = parts[2:]
        folder = "/".join(rest[:-1]) if len(rest) > 1 else "(raiz)"
        return "7", "Itens e Icones", "assets/images/" + folder

    folder = "/".join(parts[:-1])
    return "8", "Extras", "Extras/" + folder if folder else "Extras"


def pretty_category(cat):
    return PRETTY.get(cat, cat)


def category_sort_key(phase, category):
    order = CATEGORY_ORDER.get(phase) or []
    if category in order:
        return (order.index(category), category)
    return (len(order), category)


def phase_title(phase):
    return PHASE_TITLES.get(phase, phase)


# --------------------------------------------------------------------------
# Uso dos sprites em cenas / scripts (analise estatica simples)
# --------------------------------------------------------------------------

ATTR_RE = re.compile(r'([A-Za-z0-9_]+)="([^"]*)"')
RES_REF_RE = re.compile(r'=\s*(ExtResource|SubResource)\("([^"]+)"\)')
SCALE_RE = re.compile(r'^scale\s*=\s*Vector2\(([^)]+)\)')
PNG_RE = re.compile(r'res://[^"\'\s)]+\.png')


def iter_project_text_files(exts):
    """Percorre apenas pastas que guardam cenas/scripts/resources (com poda)."""
    roots = [ROOT]
    if (ROOT / "SampleProject").is_dir():
        roots.append(ROOT / "SampleProject")
    seen = set()
    for base in roots:
        for dirpath, dirnames, filenames in os.walk(str(base)):
            dirnames[:] = sorted(
                d
                for d in dirnames
                if d not in SKIP_PARTS and not d.startswith(".")
            )
            # assets/ so guarda imagens/audio; nao tem cenas/scripts
            if Path(dirpath) == ROOT:
                dirnames[:] = [d for d in dirnames if d not in ("assets", "rooms", "guide_examples")]
            for name in sorted(filenames):
                p = Path(dirpath) / name
                if p.suffix not in exts:
                    continue
                if p in seen:
                    continue
                seen.add(p)
                yield p


def fmt_num(value):
    value = round(value, 3)
    if value == int(value):
        return str(int(value))
    return ("%g" % value)


def scan_usages():
    """Retorna {rel_png: [string de uso, ...]}."""
    usages = defaultdict(list)

    def add(res_path, label):
        if not res_path.startswith("res://"):
            return
        rel = res_path[len("res://"):]
        if label not in usages[rel]:
            usages[rel].append(label)

    for p in iter_project_text_files({".tscn", ".tres"}):
        text = p.read_text(encoding="utf-8", errors="ignore")
        ext = {}
        sub_atlas = {}
        blocks = []
        current = None

        for raw_line in text.splitlines():
            line = raw_line.strip()
            if line.startswith("[ext_resource"):
                attrs = dict(ATTR_RE.findall(line))
                path = attrs.get("path", "")
                if path.endswith(".png") and "id" in attrs:
                    ext[attrs["id"]] = path
                current = None
                continue
            if line.startswith("[sub_resource"):
                attrs = dict(ATTR_RE.findall(line))
                current = {
                    "kind": "sub",
                    "id": attrs.get("id", ""),
                    "type": attrs.get("type", ""),
                    "lines": [],
                }
                blocks.append(current)
                continue
            if line.startswith("[node"):
                attrs = dict(ATTR_RE.findall(line))
                current = {
                    "kind": "node",
                    "name": attrs.get("name", ""),
                    "type": attrs.get("type", ""),
                    "lines": [],
                }
                blocks.append(current)
                continue
            if line.startswith("["):
                current = None
                continue
            if current is not None and line:
                current["lines"].append(line)

        # sub-recursos que embrulham um PNG (AtlasTexture, StyleBoxTexture, ...)
        for block in blocks:
            if block["kind"] != "sub":
                continue
            for line in block["lines"]:
                m = RES_REF_RE.search(line)
                if m and m.group(1) == "ExtResource" and m.group(2) in ext:
                    sub_atlas[block["id"]] = (ext[m.group(2)], block["type"])
                    break
                if m and m.group(1) == "SubResource" and m.group(2) in sub_atlas:
                    sub_atlas[block["id"]] = sub_atlas[m.group(2)]
                    break

        if p.suffix == ".tres":
            for path in ext.values():
                add(path, "resource:" + p.name)
            continue

        scene = p.name
        for block in blocks:
            if block["kind"] != "node":
                continue
            target = None
            sub_type = None
            for line in block["lines"]:
                m = RES_REF_RE.search(line)
                if not m:
                    continue
                if m.group(1) == "ExtResource" and m.group(2) in ext:
                    target = ext[m.group(2)]
                    break
                if m.group(1) == "SubResource" and m.group(2) in sub_atlas:
                    target, sub_type = sub_atlas[m.group(2)]
                    break
            if not target:
                continue
            scale = None
            frames = None
            extra = []
            if sub_type == "AtlasTexture":
                extra.append("AtlasTexture")
            elif sub_type and sub_type.startswith("StyleBox"):
                extra.append("9-slice")
            for line in block["lines"]:
                m = SCALE_RE.match(line)
                if m:
                    try:
                        vals = [float(v) for v in m.group(1).split(",")]
                        scale = "x".join(fmt_num(v) for v in vals)
                    except ValueError:
                        pass
                if line.startswith("hframes = ") or line.startswith("vframes = "):
                    frames = frames or ["1", "1"]
                    if line.startswith("hframes = "):
                        frames[0] = line.split("=")[1].strip()
                    else:
                        frames[1] = line.split("=")[1].strip()
                if line.startswith("texture_margin_"):
                    extra.append("9-slice")
                if line.startswith("region_rect = ") or line.startswith("region = "):
                    extra.append("region")
            desc = block["type"] + "@" + scene
            if scale:
                desc += " scale=" + scale
            if frames and frames != ["1", "1"]:
                desc += " frames=" + frames[0] + "x" + frames[1]
            for item in extra:
                if item not in desc:
                    desc += " " + item
            add(target, desc)

    for p in iter_project_text_files({".gd", ".cfg", ".godot"}):
        text = p.read_text(encoding="utf-8", errors="ignore")
        for m in PNG_RE.findall(text):
            add(m, "script:" + p.name)

    return usages


def usage_summary(usages, rel, limit=3):
    items = usages.get(rel, [])
    if not items:
        return ""
    shown = items[:limit]
    out = " ; ".join(shown)
    if len(items) > limit:
        out += " (+%d)" % (len(items) - limit)
    return out


# --------------------------------------------------------------------------
# Montagem das linhas + status
# --------------------------------------------------------------------------

def build_rows(baseline, current, manual):
    rows = {}
    for rel in baseline:
        phase, cat, sub = classify(rel)
        if manual.get(rel) == "feito":
            status = "feito"
        elif rel not in current:
            status = "removido"
        elif current[rel]["sha1"] != baseline[rel]["sha1"]:
            status = "feito"
        else:
            status = "pendente"
        info = current.get(rel, baseline[rel])
        rows[rel] = {
            "rel": rel,
            "phase": phase,
            "category": cat,
            "subcategory": sub,
            "w": info["w"],
            "h": info["h"],
            "status": status,
        }
    new_files = sorted(set(current) - set(baseline))
    return rows, new_files


def bar(pct, width=20):
    filled = int(round(pct / 100.0 * width))
    return "[" + "#" * filled + "." * (width - filled) + "]"


def sorted_rows(rows):
    return sorted(
        rows.values(),
        key=lambda r: (
            r["phase"],
            category_sort_key(r["phase"], r["category"]),
            r["subcategory"],
            r["rel"],
        ),
    )


# --------------------------------------------------------------------------
# Comandos
# --------------------------------------------------------------------------

def cmd_init_baseline():
    files = scan_files()
    save_baseline(files)
    print("Baseline criado: %s (%d PNGs)" % (BASELINE_PATH.relative_to(ROOT), len(files)))


def cmd_summary(rows, new_files, detail=False):
    total = len(rows)
    done = sum(1 for r in rows.values() if r["status"] == "feito")
    missing = sum(1 for r in rows.values() if r["status"] == "removido")
    pct = done * 100.0 / total if total else 0.0
    print("Upscaling de sprites — progresso")
    print("Total: %d/%d  %s %5.1f%%" % (done, total, bar(pct), pct))
    if missing:
        print("Removidos (nao contam como feitos): %d" % missing)
    if new_files:
        print("Novos arquivos fora do baseline: %d (ver --list-novos)" % len(new_files))
    print("")

    by_phase = defaultdict(list)
    for r in rows.values():
        by_phase[r["phase"]].append(r)

    for phase, _ in PHASES:
        items = by_phase.get(phase, [])
        if not items:
            continue
        p_done = sum(1 for r in items if r["status"] == "feito")
        p_pct = p_done * 100.0 / len(items)
        print(
            "Fase %s — %-32s %4d/%-4d %s %5.1f%%"
            % (phase, phase_title(phase), p_done, len(items), bar(p_pct), p_pct)
        )

        by_cat = defaultdict(list)
        for r in items:
            by_cat[r["category"]].append(r)
        for cat in sorted(by_cat, key=lambda c: category_sort_key(phase, c)):
            c_items = by_cat[cat]
            c_done = sum(1 for r in c_items if r["status"] == "feito")
            c_pct = c_done * 100.0 / len(c_items)
            print(
                "    %-38s %4d/%-4d %s %5.1f%%"
                % (pretty_category(cat), c_done, len(c_items), bar(c_pct, 12), c_pct)
            )
            if detail:
                by_sub = defaultdict(list)
                for r in c_items:
                    by_sub[r["subcategory"]].append(r)
                for sub in sorted(by_sub):
                    s_items = by_sub[sub]
                    s_done = sum(1 for r in s_items if r["status"] == "feito")
                    s_pct = s_done * 100.0 / len(s_items)
                    print(
                        "        %-34s %4d/%-4d %5.1f%%"
                        % (sub, s_done, len(s_items), s_pct)
                    )
        print("")

    pending = [r for r in sorted_rows(rows) if r["status"] != "feito"]
    if pending:
        first = pending[0]
        print("Proximos passos (fase %s — %s):" % (first["phase"], phase_title(first["phase"])))
        shown = 0
        last_sub = None
        for r in pending:
            if r["phase"] != first["phase"]:
                break
            if r["subcategory"] != last_sub:
                print("  %s:" % r["subcategory"])
                last_sub = r["subcategory"]
            print("    [ ] %s  (%dx%d)" % (r["rel"], r["w"], r["h"]))
            shown += 1
            if shown >= 8:
                break
        print("  (use --next 20 para ver mais, --list <filtro> para listar um grupo)")
    else:
        print("100%% concluido!")


def cmd_list(rows, new_files, filtro, usages):
    needle = filtro.lower()
    matches = [r for r in sorted_rows(rows) if needle in r["rel"].lower()]
    if not matches:
        print("Nenhum arquivo pendente/trackeado corresponde a %r" % filtro)
    for r in matches:
        uso = usage_summary(usages, r["rel"])
        line = "%-9s %5dx%-5d %s" % (r["status"], r["w"], r["h"], r["rel"])
        if uso:
            line += "  | " + uso
        print(line)
    novos = [n for n in new_files if needle in n.lower()]
    for n in novos:
        src = ROOT / n
        size = png_size(src) or (0, 0)
        print("%-9s %5dx%-5d %s  | (novo, fora do baseline)" % ("novo", size[0], size[1], n))


def cmd_next(rows, count):
    pending = [r for r in sorted_rows(rows) if r["status"] != "feito"]
    for r in pending[:count]:
        print("[ ] %s  (%dx%d)" % (r["rel"], r["w"], r["h"]))
    if not pending:
        print("Nada pendente.")


def cmd_list_novos(new_files):
    if not new_files:
        print("Nenhum arquivo novo fora do baseline.")
        return
    by_dir = defaultdict(list)
    for rel in new_files:
        by_dir[str(Path(rel).parent)].append(rel)
    for folder in sorted(by_dir):
        print("%s/ (%d)" % (folder, len(by_dir[folder])))
        for rel in by_dir[folder]:
            print("    " + rel)


def cmd_mark(baseline, paths, mark):
    manual = load_manual()
    for raw in paths:
        rel = raw.replace("\\", "/")
        while rel.startswith("./"):
            rel = rel[2:]
        if rel.startswith("res://"):
            rel = rel[len("res://"):]
        if rel not in baseline:
            print("Ignorado (nao esta no baseline): " + rel)
            continue
        if mark:
            manual[rel] = "feito"
            print("Marcado como feito: " + rel)
        else:
            manual.pop(rel, None)
            print("Marcacao removida: " + rel)
    save_manual(manual)


def cmd_json(rows, new_files):
    data = {
        "total": len(rows),
        "feitos": sum(1 for r in rows.values() if r["status"] == "feito"),
        "novos": new_files,
        "fases": {},
    }
    by_phase = defaultdict(list)
    for r in rows.values():
        by_phase[r["phase"]].append(r)
    for phase, _ in PHASES:
        items = by_phase.get(phase, [])
        if not items:
            continue
        data["fases"][phase] = {
            "titulo": phase_title(phase),
            "total": len(items),
            "feitos": sum(1 for r in items if r["status"] == "feito"),
            "arquivos": sorted(r["rel"] for r in items if r["status"] != "feito"),
        }
    print(json.dumps(data, indent=2, ensure_ascii=False))


def cmd_write_inventory(rows, new_files, usages):
    DOCS.mkdir(parents=True, exist_ok=True)
    ordered = sorted_rows(rows)

    # CSV completo (todos os arquivos, inclusive os 2800+ icones de itens)
    with open(str(INVENTORY_CSV), "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            ["fase", "categoria", "subcategoria", "arquivo", "largura", "altura", "status", "uso"]
        )
        for r in ordered:
            writer.writerow(
                [
                    r["phase"],
                    pretty_category(r["category"]),
                    r["subcategory"],
                    r["rel"],
                    r["w"],
                    r["h"],
                    r["status"],
                    usage_summary(usages, r["rel"]),
                ]
            )

    total = len(ordered)
    done = sum(1 for r in ordered if r["status"] == "feito")
    pct = done * 100.0 / total if total else 0.0

    lines = []
    lines.append("# Inventario de sprites para upscaling")
    lines.append("")
    lines.append(
        "> Gerado por `python3 tools/upscale_progress.py --write-inventory`. Nao edite a mao."
    )
    lines.append(
        "> Status: **pendente** = igual ao original (`baseline.json`); **feito** = PNG modificado"
        " (ou marcado com `--mark`); **removido** = nao existe mais."
    )
    lines.append(
        "> Coluna Uso: analise estatica de cenas/scripts (`Tipo@Cena scale=... frames=...`);"
        " vazio = carregado por script/pasta ou sem uso estatico."
    )
    lines.append("")
    lines.append("## Resumo")
    lines.append("")
    lines.append("Progresso total: **%d/%d (%.1f%%)**" % (done, total, pct))
    lines.append("")
    lines.append("| Fase | Arquivos | Feitos | Progresso |")
    lines.append("|------|---------:|-------:|-----------|")
    by_phase = defaultdict(list)
    for r in ordered:
        by_phase[r["phase"]].append(r)
    for phase, _ in PHASES:
        items = by_phase.get(phase, [])
        if not items:
            continue
        p_done = sum(1 for r in items if r["status"] == "feito")
        llines_pct = p_done * 100.0 / len(items)
        lines.append(
            "| %s — %s | %d | %d | %.1f%% |"
            % (phase, phase_title(phase), len(items), p_done, llines_pct)
        )
    if new_files:
        lines.append("")
        lines.append(
            "Arquivos novos fora do baseline: **%d** (ver `python3 tools/upscale_progress.py --list-novos`)."
            % len(new_files)
        )
    lines.append("")

    # Detalhes por fase (fase 7 = packs de itens: apenas resumo; lista completa no CSV)
    for phase, _ in PHASES:
        items = by_phase.get(phase, [])
        if not items:
            continue
        lines.append("## Fase %s — %s" % (phase, phase_title(phase)))
        lines.append("")
        by_cat = defaultdict(list)
        for r in items:
            by_cat[r["category"]].append(r)
        for cat in sorted(by_cat, key=lambda c: category_sort_key(phase, c)):
            c_items = by_cat[cat]
            c_done = sum(1 for r in c_items if r["status"] == "feito")
            lines.append(
                "### %s — %d/%d (%.1f%%)"
                % (pretty_category(cat), c_done, len(c_items), c_done * 100.0 / len(c_items))
            )
            lines.append("")
            by_sub = defaultdict(list)
            for r in c_items:
                by_sub[r["subcategory"]].append(r)
            if len(by_sub) > 1:
                lines.append("| Subcategoria | Arquivos | Feitos | % |")
                lines.append("|--------------|---------:|-------:|---|")
                for sub in sorted(by_sub):
                    s_items = by_sub[sub]
                    s_done = sum(1 for r in s_items if r["status"] == "feito")
                    lines.append(
                        "| %s | %d | %d | %.1f%% |"
                        % (sub, len(s_items), s_done, s_done * 100.0 / len(s_items))
                    )
                lines.append("")
            if phase == "7":
                lines.append(
                    "_Lista arquivo a arquivo desta categoria no `inventory.csv` "
                    "(packs grandes; trabalhe em lotes)._"
                )
                lines.append("")
                continue
            lines.append("| Status | Arquivo | Dimensoes | Uso atual |")
            lines.append("|--------|---------|-----------|-----------|")
            for r in c_items:
                lines.append(
                    "| %s | `%s` | %dx%d | %s |"
                    % (
                        r["status"],
                        r["rel"],
                        r["w"],
                        r["h"],
                        usage_summary(usages, r["rel"]).replace("|", "\\|"),
                    )
                )
            lines.append("")

    write_lf(INVENTORY_MD, "\n".join(lines) + "\n")
    print("Inventario gerado: %s e %s" % (INVENTORY_MD.relative_to(ROOT), INVENTORY_CSV.relative_to(ROOT)))
    cmd_write_html(rows, new_files, usages)


# --------------------------------------------------------------------------
# Painel HTML (docs/upscale/index.html)
# --------------------------------------------------------------------------

HTML_HEAD = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Upscaling de Sprites — Remnants of Darkness</title>
<style>
:root{
  --bg:#0c0a11; --bg2:#13101b; --panel:#191523; --panel2:#211c30; --line:#322a47;
  --text:#eae4f4; --muted:#9c92b6; --gold:#d8b45c; --gold2:#f3d98d;
  --ok:#63d68f; --warn:#e7a23e; --bad:#e36868; --accent:#8a63d2; --accent2:#5d4699;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace;
  --serif: "Cinzel", "Trajan Pro", "Palatino Linotype", Georgia, serif;
  --sans: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --topbar-h: 104px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:radial-gradient(1200px 520px at 50% -120px, #241a3c 0%, var(--bg) 62%) fixed, var(--bg);color:var(--text);font-family:var(--sans);font-size:14px;line-height:1.45}
a{color:var(--gold2);text-decoration:none}
a:hover{text-decoration:underline}
code,.mono{font-family:var(--mono)}
.hidden{display:none !important}
.topbar{position:sticky;top:0;z-index:60;background:linear-gradient(180deg, rgba(12,10,17,.97), rgba(12,10,17,.9));border-bottom:1px solid var(--line);backdrop-filter:blur(6px);padding:12px 22px}
.topbar .row1{display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.brand{font-family:var(--serif);letter-spacing:.06em;text-transform:uppercase;font-size:18px;font-weight:700;color:var(--gold2);text-shadow:0 0 18px rgba(216,180,92,.25)}
.brand small{display:block;font-family:var(--sans);letter-spacing:0;text-transform:none;font-weight:400;font-size:11.5px;color:var(--muted)}
.overall{flex:1;min-width:220px;display:flex;align-items:center;gap:10px}
.overall .pct{font-family:var(--mono);font-size:12.5px;color:var(--gold2);white-space:nowrap}
.row2{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:10px}
input[type=search], select{background:var(--panel);border:1px solid var(--line);color:var(--text);border-radius:8px;padding:8px 11px;font-size:13px;outline:none}
input[type=search]{flex:1;min-width:220px}
input[type=search]:focus, select:focus{border-color:var(--gold)}
#visible-count{font-size:12px;color:var(--muted);white-space:nowrap}
.bar{display:inline-block;position:relative;height:8px;width:100%;background:#231d33;border:1px solid var(--line);border-radius:99px;overflow:hidden;vertical-align:middle}
.bar > i{display:block;height:100%;width:0;background:linear-gradient(90deg, var(--accent2), var(--gold));border-radius:99px}
.layout{display:flex;align-items:flex-start;max-width:1700px;margin:0 auto}
.sidebar{width:286px;flex:0 0 286px;position:sticky;top:var(--topbar-h);max-height:calc(100vh - var(--topbar-h));overflow:auto;padding:16px 12px 40px 18px;border-right:1px solid var(--line);background:rgba(15,12,22,.72)}
.sidebar h4{margin:0 0 8px;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.sidebar details{margin-bottom:4px}
.sidebar summary{cursor:pointer;list-style:none;padding:7px 8px;border-radius:8px;font-weight:600;font-size:12.5px;color:var(--gold2)}
.sidebar summary::-webkit-details-marker{display:none}
.sidebar summary:hover{background:var(--panel)}
.sidebar summary .n{float:right;font-family:var(--mono);font-weight:400;color:var(--muted);font-size:11px}
.sidebar .catlink{display:flex;justify-content:space-between;gap:8px;padding:4px 8px 4px 18px;border-radius:6px;color:var(--text);font-size:12px}
.sidebar .catlink:hover{background:var(--panel);text-decoration:none;color:var(--gold2)}
.sidebar .catlink .n{font-family:var(--mono);font-size:11px;color:var(--muted)}
.sidebar .nav-top{display:block;padding:6px 8px;margin-bottom:8px;font-size:12px;color:var(--muted)}
main{flex:1;min-width:0;padding:22px 30px 120px}
.callout{display:flex;gap:14px;flex-wrap:wrap;background:linear-gradient(180deg, rgba(138,99,210,.12), rgba(39,31,61,.35));border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin-bottom:22px}
.callout .rule{font-family:var(--serif);color:var(--gold2);font-size:15px;white-space:nowrap}
.callout ul{margin:0;padding-left:18px;color:var(--muted);font-size:12.5px}
.callout li{margin:2px 0}
.callout b{color:var(--text)}
h1,h2,h3,h4{font-family:var(--serif);font-weight:700;letter-spacing:.02em}
h1{font-size:26px;margin:0 0 4px;color:var(--gold2)}
.sub-lead{color:var(--muted);margin:0 0 20px;font-size:13px}
.phase-cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin-bottom:26px}
.phase-card{display:block;background:linear-gradient(180deg, var(--panel2), var(--panel));border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--text)}
.phase-card:hover{border-color:var(--gold);text-decoration:none;transform:translateY(-1px)}
.phase-card .num{font-family:var(--mono);font-size:11px;color:var(--gold);letter-spacing:.08em}
.phase-card strong{display:block;font-family:var(--serif);font-size:15px;margin:2px 0 8px}
.phase-card .cnt{display:flex;justify-content:space-between;font-size:11.5px;color:var(--muted);font-family:var(--mono);margin-top:6px}
.next-box{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:26px}
.next-box h3{margin:0 0 8px;font-size:14px;color:var(--gold2)}
.next-box ol{margin:0;padding-left:20px}
.next-box li{font-size:12.5px;margin:3px 0;font-family:var(--mono)}
.next-box li span{color:var(--muted)}
details.next-more summary{cursor:pointer;color:var(--gold2);font-size:12px;margin-top:6px}
section.phase{margin-bottom:44px;scroll-margin-top:calc(var(--topbar-h) + 10px)}
.phase-head{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;border-bottom:2px solid var(--line);padding-bottom:8px;margin-bottom:8px}
.phase-head .pnum{font-family:var(--mono);color:var(--gold);font-size:13px;letter-spacing:.1em}
.phase-head h2{margin:0;font-size:21px;color:var(--gold2)}
.phase-head .pcnt{font-family:var(--mono);font-size:12.5px;color:var(--muted);margin-left:auto}
.phase-head .bar{max-width:240px;flex:0 0 240px}
.phase-note{color:var(--muted);font-size:12.5px;max-width:980px;margin:0 0 16px}
section.cat{margin:22px 0 30px;scroll-margin-top:calc(var(--topbar-h) + 10px)}
section.cat > h2{display:flex;align-items:center;gap:10px;font-size:17px;margin:0 0 10px;color:var(--text)}
section.cat > h2 .cnt{font-family:var(--mono);font-size:11.5px;font-weight:400;color:var(--muted)}
details.cat-details{background:var(--panel);border:1px dashed var(--line);border-radius:10px;padding:8px 12px;margin-bottom:8px}
details.cat-details > summary{cursor:pointer;color:var(--gold2);font-size:12.5px;padding:3px 0}
.sub-block{margin:14px 0 22px;scroll-margin-top:calc(var(--topbar-h) + 60px)}
.sub-block h3{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;font-size:14px;margin:0 0 2px;color:var(--gold2)}
.sub-block h3 .n{font-family:var(--mono);font-weight:400;font-size:11.5px;color:var(--muted)}
.sub-block .dir{font-family:var(--mono);font-size:11px;color:var(--muted);background:rgba(0,0,0,.28);border:1px solid var(--line);border-radius:6px;padding:2px 7px;display:inline-block;margin-bottom:10px;word-break:break-all}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:10px}
.card{background:linear-gradient(180deg, var(--panel2), var(--panel));border:1px solid var(--line);border-left:3px solid #5b5273;border-radius:10px;overflow:hidden;cursor:pointer;transition:border-color .12s, transform .12s, box-shadow .12s;scroll-margin-top:calc(var(--topbar-h) + 20px)}
.card:hover{border-color:var(--gold);transform:translateY(-1px);box-shadow:0 6px 18px rgba(0,0,0,.35)}
.card.st-pendente{border-left-color:#6b6286}
.card.st-feito{border-left-color:var(--ok)}
.card.st-removido{border-left-color:var(--bad);opacity:.75}
.thumb{height:112px;display:flex;align-items:center;justify-content:center;padding:6px;background-color:#2a2436;background-image:linear-gradient(45deg,#352e45 25%,transparent 25%),linear-gradient(-45deg,#352e45 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#352e45 75%),linear-gradient(-45deg,transparent 75%,#352e45 75%);background-size:16px 16px;background-position:0 0,0 8px,8px -8px,-8px 0}
.thumb img{max-width:100%;max-height:100%;width:auto;height:auto;image-rendering:pixelated;image-rendering:crisp-edges;display:block;filter:drop-shadow(0 2px 4px rgba(0,0,0,.45))}
.thumb.big{background-color:#1e1a2b;background-image:none;border-bottom:1px solid var(--line);text-align:center;color:var(--muted);font-size:10.5px;line-height:1.5;font-family:var(--mono)}
.thumb.big em{color:var(--gold);font-style:normal;font-size:10px}
.card .meta{padding:7px 8px 8px}
.card .name{font-size:11.5px;font-family:var(--mono);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--text)}
.card .sub{display:flex;align-items:center;justify-content:space-between;gap:6px;margin-top:3px}
.card .dims{font-family:var(--mono);font-size:10.5px;color:var(--muted)}
.badge{font-size:9.5px;text-transform:uppercase;letter-spacing:.06em;padding:1px 6px;border-radius:99px;border:1px solid transparent;white-space:nowrap}
.b-pendente{color:#c9bedf;border-color:#4a4163;background:rgba(107,98,134,.2)}
.b-feito{color:var(--ok);border-color:rgba(99,214,143,.45);background:rgba(99,214,143,.12)}
.b-removido{color:var(--bad);border-color:rgba(227,104,104,.45);background:rgba(227,104,104,.12)}
.card .use{font-size:10px;color:var(--muted);margin-top:4px;font-family:var(--mono);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:break-word}
.modal{position:fixed;inset:0;z-index:100;display:none;align-items:center;justify-content:center;background:rgba(4,3,8,.82);padding:22px}
.modal.open{display:flex}
.modal-card{background:var(--panel);border:1px solid var(--gold);border-radius:14px;max-width:min(1100px,94vw);max-height:92vh;display:flex;flex-direction:column;overflow:hidden;box-shadow:0 20px 70px rgba(0,0,0,.7)}
.modal-head{display:flex;align-items:center;gap:10px;padding:10px 14px;border-bottom:1px solid var(--line);background:var(--panel2)}
.modal-head strong{font-family:var(--mono);font-size:13px;word-break:break-all}
.modal-close{margin-left:auto;background:none;border:1px solid var(--line);color:var(--text);border-radius:8px;width:30px;height:30px;cursor:pointer;font-size:16px;line-height:1}
.modal-close:hover{border-color:var(--gold);color:var(--gold2)}
.modal-body{overflow:auto;padding:16px;display:flex;flex-direction:column;gap:12px;align-items:center;background-color:#201b2d;background-image:linear-gradient(45deg,#2b2439 25%,transparent 25%),linear-gradient(-45deg,#2b2439 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#2b2439 75%),linear-gradient(-45deg,transparent 75%,#2b2439 75%);background-size:22px 22px;background-position:0 0,0 11px,11px -11px,-11px 0}
.modal-body img{image-rendering:pixelated;image-rendering:crisp-edges;max-width:86vw;max-height:66vh;width:auto;height:auto;display:block}
.modal-foot{padding:10px 14px;border-top:1px solid var(--line);background:var(--panel2);display:flex;flex-direction:column;gap:6px;font-size:12px}
.modal-foot .path{font-family:var(--mono);font-size:11.5px;color:var(--muted);word-break:break-all}
.modal-foot .use{color:var(--muted);font-family:var(--mono);font-size:11px}
.modal-foot .btns{display:flex;gap:8px;flex-wrap:wrap;margin-top:2px}
.btn{background:var(--panel);border:1px solid var(--line);color:var(--text);border-radius:8px;padding:6px 11px;font-size:12px;cursor:pointer}
.btn:hover{border-color:var(--gold);color:var(--gold2)}
.status-line{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
@media (max-width:980px){
  .sidebar{display:none}
  main{padding:18px 14px 90px}
  .topbar{padding:10px 14px}
}
@media print{
  .topbar,.sidebar,.modal,.next-box{display:none}
  body{background:#fff;color:#000}
}
</style>
</head>
<body>
"""

HTML_FOOT_JS = """
</main></div>
<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="modal-title">
  <div class="modal-card">
    <div class="modal-head">
      <strong id="modal-title"></strong>
      <button class="modal-close" id="modal-close" aria-label="Fechar">&times;</button>
    </div>
    <div class="modal-body"><img id="modal-img" alt=""></div>
    <div class="modal-foot">
      <div class="status-line" id="modal-info"></div>
      <div class="path" id="modal-path"></div>
      <div class="btns"><button class="btn" id="copy-path">Copiar caminho</button><button class="btn" id="modal-close2">Fechar (Esc)</button></div>
    </div>
  </div>
</div>
<script>
(function(){
  var topbar = document.querySelector('.topbar');
  function setTopHeight(){
    if(topbar){ document.documentElement.style.setProperty('--topbar-h', topbar.offsetHeight + 'px'); }
  }
  window.addEventListener('resize', setTopHeight);
  setTopHeight();

  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  var search = document.getElementById('search');
  var statusSel = document.getElementById('status-filter');
  var countEl = document.getElementById('visible-count');
  var detailsList = Array.prototype.slice.call(document.querySelectorAll('details.collapsed-by-default'));

  function applyFilters(){
    var q = (search.value || '').trim().toLowerCase();
    var st = statusSel.value;
    var visible = 0;
    cards.forEach(function(c){
      var ok = (!q || c.getAttribute('data-path').toLowerCase().indexOf(q) !== -1) && (!st || c.getAttribute('data-status') === st);
      c.classList.toggle('hidden', !ok);
      if(ok){ visible++; }
    });
    function hideIfEmpty(selector){
      Array.prototype.forEach.call(document.querySelectorAll(selector), function(el){
        el.classList.toggle('hidden', !el.querySelector('.card:not(.hidden)'));
      });
    }
    hideIfEmpty('.sub-block');
    hideIfEmpty('.cat');
    hideIfEmpty('section.phase');
    var expand = q !== '' || st !== '';
    detailsList.forEach(function(d){ d.open = expand; });
    if(countEl){ countEl.textContent = visible + ' de ' + cards.length + ' sprites visíveis'; }
  }
  if(search){ search.addEventListener('input', applyFilters); }
  if(statusSel){ statusSel.addEventListener('change', applyFilters); }
  if(countEl){ countEl.textContent = cards.length + ' sprites no total'; }

  var modal = document.getElementById('modal');
  var mImg = document.getElementById('modal-img');
  var mTitle = document.getElementById('modal-title');
  var mPath = document.getElementById('modal-path');
  var mInfo = document.getElementById('modal-info');
  var copyBtn = document.getElementById('copy-path');

  function openCard(card){
    var d = card.dataset;
    mImg.src = d.src;
    mImg.alt = d.name;
    mImg.style.maxHeight = d.big === '1' ? '72vh' : '66vh';
    mTitle.textContent = d.name;
    mPath.textContent = d.path;
    mInfo.textContent = '';
    var badge = document.createElement('span');
    badge.className = 'badge b-' + d.status;
    badge.textContent = d.status;
    mInfo.appendChild(badge);
    var dims = document.createElement('span');
    dims.className = 'dims';
    dims.style.fontFamily = 'var(--mono)';
    dims.style.color = 'var(--muted)';
    dims.textContent = d.w + '×' + d.h + ' px';
    mInfo.appendChild(dims);
    if(d.usage){
      var u = document.createElement('div');
      u.className = 'use';
      u.textContent = 'Uso: ' + d.usage;
      mInfo.appendChild(u);
    }
    modal.classList.add('open');
  }
  function closeModal(){ modal.classList.remove('open'); }
  cards.forEach(function(c){ c.addEventListener('click', function(){ openCard(c); }); });
  document.getElementById('modal-close').addEventListener('click', closeModal);
  document.getElementById('modal-close2').addEventListener('click', closeModal);
  modal.addEventListener('click', function(e){ if(e.target === modal){ closeModal(); } });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape'){ closeModal(); } });
  function openAncestors(el){
    if(!el){ return; }
    var node = el.parentElement;
    while(node){
      if(node.tagName === 'DETAILS'){ node.open = true; }
      node = node.parentElement;
    }
  }
  function jumpToHash(){
    if(!location.hash){ return; }
    var el = document.getElementById(location.hash.slice(1));
    if(el){ openAncestors(el); }
  }
  window.addEventListener('hashchange', jumpToHash);
  document.addEventListener('click', function(e){
    var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if(a){
      var el = document.getElementById(a.getAttribute('href').slice(1));
      if(el){ openAncestors(el); }
    }
  }, true);
  jumpToHash();

  copyBtn.addEventListener('click', function(){
    var path = mPath.textContent;
    function done(){ copyBtn.textContent = 'Copiado!'; setTimeout(function(){ copyBtn.textContent = 'Copiar caminho'; }, 1400); }
    if(navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(path).then(done, fallback);
    } else { fallback(); }
    function fallback(){
      var ta = document.createElement('textarea');
      ta.value = path; document.body.appendChild(ta); ta.select();
      try{ document.execCommand('copy'); done(); }catch(e){}
      document.body.removeChild(ta);
    }
  });
})();
</script>
</body>
</html>
"""


def slugify(text):
    out = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return out or "x"


def preview_scale(w, h, box_w=146, box_h=100):
    if w <= 0 or h <= 0:
        return 1
    s = int(min(box_w / w, box_h / h))
    return max(1, min(s, 10))


PHASE_NOTES = {
    "1": "Comece pelos arquivos do <code>NewHUD.tscn</code> (cena do HUD em <code>Game.tscn</code>). "
         "9-slice: dobre as margens; AtlasTexture/region: dobre a região; barras 5x3/5x6 são fills esticados. "
         "Dígitos: atualize <code>ImageNumber.gd</code> e <code>custom_minimum_size</code> (5x8). "
         "DamageNumbers: <code>damage_numbers.gd</code> (NUMBER_WIDTH=8, NUMBER_HEIGHT=11).",
    "2": "Tiles: mesmo grid (16 colunas, 512 px de largura) e mesmos ids de atlas — redesenhos nativos em 32 px "
         "não exigem mexer em cenas/TileSet. 17 das 22 folhas ainda são arte de 16 px ampliada 2x "
         "(Waterway, BossBackground, mountain…); 5 já são nativas em 32 px (padrão de estilo). "
         "Fundos: confira repetição/parallax.",
    "3": "Cada objeto tem cena própria: ajuste só a escala do Sprite2D (hframes/vframes iguais). "
         "Cuidado com AnimationPlayer que anima position/frame e com hitboxes de portas/plataformas.",
    "4": "Folhas com hframes/vframes: dimensões ×2, manter hframes/vframes, escala do nó ÷2. "
         "Escalas atuais variam (a maioria scale=2; Skeleton em 1x; ArmorLord ~1.68x1.86). "
         "Deixe chefes/folhas gigantes (DragonZombie 16704x2800) por último. Procure pixels fixos no script do inimigo.",
    "5": "Hector já está em 1x (frames 90x70): para densidade 2x, frames 180x140 e scale 0.5. "
         "Familiares: 247 arquivos em frames individuais — dá para automatizar em lote.",
    "6": "Armas são folhas de animação de ataque (mesma regra: folha ×2, hframes/vframes iguais, escala ÷2). "
         "Efeitos/partículas costumam ser modulados/esticados: teste visual.",
    "7": "Packs enormes de ícones 16x16 (OtherIcons 2195, InventoryIcons 629). Trabalhe em lotes por pasta; "
         "considere atlas. A lista completa está no inventory.csv; aqui os grupos grandes ficam recolhidos.",
    "8": "Itens isolados — ícone do executável e folha auxiliar.",
}


def cmd_write_html(rows, new_files, usages):
    DOCS.mkdir(parents=True, exist_ok=True)
    ordered = sorted_rows(rows)
    total = len(ordered)
    done = sum(1 for r in ordered if r["status"] == "feito")
    missing = sum(1 for r in ordered if r["status"] == "removido")
    pct = done * 100.0 / total if total else 0.0

    by_phase = defaultdict(list)
    for r in ordered:
        by_phase[r["phase"]].append(r)

    out = []
    out.append(HTML_HEAD)

    # ---- topbar ----
    out.append('<header class="topbar">')
    out.append('<div class="row1">')
    out.append('<div class="brand">Remnants of Darkness · Upscaling<small>Painel de trabalho da pixel art high-resolution — '
               'HUD → Cenário → Objetos → Inimigos → …</small></div>')
    out.append('<div class="overall"><span class="bar"><i style="width:%.1f%%"></i></span>'
               '<span class="pct">%d/%d · %.1f%%</span></div>' % (pct, done, total, pct))
    out.append('</div>')
    out.append('<div class="row2">')
    out.append('<input type="search" id="search" placeholder="Buscar sprite ou pasta… (ex.: Numbers, Tiles, ArmorLord, HUD/InGameHUD)">')
    out.append('<select id="status-filter" title="Filtrar por status">'
               '<option value="">Todos os status</option>'
               '<option value="pendente">Pendentes</option>'
               '<option value="feito">Feitos</option>'
               '<option value="removido">Removidos</option></select>')
    out.append('<span id="visible-count"></span>')
    if new_files:
        out.append('<span id="visible-count" style="color:var(--gold)">%d novos fora do baseline</span>' % len(new_files))
    out.append('</div>')
    out.append('</header>')

    out.append('<div class="layout">')

    # ---- sidebar ----
    out.append('<aside class="sidebar">')
    out.append('<a class="nav-top" href="#visao-geral">↑ Visão geral</a>')
    for phase, _ in PHASES:
        items = by_phase.get(phase, [])
        if not items:
            continue
        p_done = sum(1 for r in items if r["status"] == "feito")
        out.append('<details open><summary>Fase %s — %s<span class="n">%d/%d</span></summary>'
                   % (phase, html_lib.escape(phase_title(phase)), p_done, len(items)))
        by_cat = defaultdict(list)
        for r in items:
            by_cat[r["category"]].append(r)
        for cat in sorted(by_cat, key=lambda c: category_sort_key(phase, c)):
            c_items = by_cat[cat]
            c_done = sum(1 for r in c_items if r["status"] == "feito")
            out.append('<a class="catlink" href="#cat-%s"><span>%s</span><span class="n">%d/%d</span></a>'
                       % (slugify(cat), html_lib.escape(pretty_category(cat)), c_done, len(c_items)))
        out.append('</details>')
    out.append('</aside>')

    out.append('<main>')
    out.append('<div id="visao-geral"></div>')
    out.append('<h1>Upscaling de sprites — painel de trabalho</h1>')
    out.append('<p class="sub-lead">Gerado por <code>tools/upscale_progress.py --write-inventory</code> · '
               'status automático por hash contra o <code>baseline.json</code> · '
               'clique em qualquer card para ampliar, ver o uso na cena e copiar o caminho.</p>')

    out.append('<div class="callout"><div class="rule">Regra de ouro: ×2 px, escala ÷2</div><ul>'
               '<li>Novo PNG com <b>2× largura e 2× altura</b> (mesma grade de frames/hframes/vframes); no nó, '
               '<b>escala ÷ 2</b> (Sprite2D scale=2 → 1; escala 1 → 0.5).</li>'
               '<li><b>Salve no mesmo caminho</b> (os <code>.import</code>/<code>.uid</code> continuam válidos). '
               'Ajuste 9-slice (margens ×2), <code>AtlasTexture.region</code> ×2 e constantes em pixels do código.</li>'
               '<li>Colisão, posição, física e tiles do mundo <b>não mudam</b>.</li>'
               '<li>Depois de cada lote: <code>python3 tools/upscale_progress.py --write-inventory</code> '
               'regenera este painel, o INVENTORY.md e o CSV com o progresso novo.</li></ul></div>')

    # visao geral (cards das fases)
    out.append('<h2 style="font-size:17px;margin:0 0 10px">Progresso por fase</h2>')
    out.append('<div class="phase-cards">')
    for phase, _ in PHASES:
        items = by_phase.get(phase, [])
        if not items:
            continue
        p_done = sum(1 for r in items if r["status"] == "feito")
        p_pct = p_done * 100.0 / len(items)
        out.append('<a class="phase-card" href="#phase-%s"><span class="num">FASE %s</span>'
                   '<strong>%s</strong><span class="bar"><i style="width:%.1f%%"></i></span>'
                   '<span class="cnt"><span>%d/%d</span><span>%.1f%%</span></span></a>'
                   % (phase, phase, html_lib.escape(phase_title(phase)), p_pct, p_done, len(items), p_pct))
    out.append('</div>')

    # proximos passos
    pending = [r for r in ordered if r["status"] != "feito"]
    if pending:
        first_phase = pending[0]["phase"]
        first_pending = [r for r in pending if r["phase"] == first_phase]
        out.append('<div class="next-box"><h3>Próximos passos — Fase %s · %s</h3><ol>'
                   % (first_phase, html_lib.escape(phase_title(first_phase))))
        shown = 0
        for r in first_pending[:10]:
            cid = "card-" + slugify(Path(r["rel"]).stem)[:24] + "-" + hashlib.sha1(r["rel"].encode("utf-8")).hexdigest()[:6]
            out.append('<li><a href="#%s">%s</a> <span>(%d×%d)</span></li>'
                       % (cid, html_lib.escape(r["rel"]), r["w"], r["h"]))
            shown += 1
        out.append('</ol>')
        if len(first_pending) > shown:
            out.append('<details class="next-more"><summary>Ver mais %d pendentes desta fase (use a busca para filtrar)</summary>'
                       '<ol start="%d">' % (len(first_pending) - shown, shown + 1))
            for r in first_pending[shown:shown + 80]:
                out.append('<li><span>%s</span></li>' % html_lib.escape(r["rel"]))
            out.append('</ol></details>')
        out.append('</div>')

    def card_html(r):
        rel = r["rel"]
        w, h = r["w"], r["h"]
        name = Path(rel).name
        src = "../../" + rel
        status = r["status"]
        uso = usage_summary(usages, rel)
        cid = "card-" + slugify(Path(rel).stem)[:24] + "-" + hashlib.sha1(rel.encode("utf-8")).hexdigest()[:6]
        big = w * h > 4_000_000 or w > 4096 or h > 4096
        if big:
            thumb = ('<div class="thumb big"><span>folha grande<br>%d&times;%d<br>'
                     '<em>clique para abrir</em></span></div>' % (w, h))
        else:
            s = preview_scale(w, h)
            thumb = ('<div class="thumb"><img loading="lazy" src="%s" width="%d" height="%d" alt="%s"></div>'
                     % (html_lib.escape(src, True), w * s, h * s, html_lib.escape(name, True)))
        attrs = (
            ' data-path="%s" data-status="%s" data-src="%s" data-name="%s" data-w="%d" data-h="%d" data-usage="%s" data-big="%d"'
            % (
                html_lib.escape(rel, True),
                status,
                html_lib.escape(src, True),
                html_lib.escape(name, True),
                w,
                h,
                html_lib.escape(uso, True),
                1 if big else 0,
            )
        )
        use_html = ('<div class="use" title="%s">%s</div>' % (html_lib.escape(uso, True), html_lib.escape(uso))) if uso else ''
        return (
            '<article class="card st-%s" id="%s"%s>%s<div class="meta">'
            '<div class="name" title="%s">%s</div>'
            '<div class="sub"><span class="dims">%d&times;%d</span><span class="badge b-%s">%s</span></div>'
            '%s</div></article>'
            % (
                status,
                cid,
                attrs,
                thumb,
                html_lib.escape(rel, True),
                html_lib.escape(name),
                w,
                h,
                status,
                status,
                use_html,
            )
        )

    for phase, _ in PHASES:
        items = by_phase.get(phase, [])
        if not items:
            continue
        p_done = sum(1 for r in items if r["status"] == "feito")
        p_pct = p_done * 100.0 / len(items)
        out.append('<section class="phase" id="phase-%s">' % phase)
        out.append('<div class="phase-head"><span class="pnum">FASE %s</span><h2>%s</h2>'
                   '<span class="bar"><i style="width:%.1f%%"></i></span>'
                   '<span class="pcnt">%d/%d · %.1f%%</span></div>'
                   % (phase, html_lib.escape(phase_title(phase)), p_pct, p_done, len(items), p_pct))
        note = PHASE_NOTES.get(phase)
        if note:
            out.append('<p class="phase-note">%s</p>' % note)

        by_cat = defaultdict(list)
        for r in items:
            by_cat[r["category"]].append(r)
        for cat in sorted(by_cat, key=lambda c: category_sort_key(phase, c)):
            c_items = by_cat[cat]
            c_done = sum(1 for r in c_items if r["status"] == "feito")
            out.append('<section class="cat" id="cat-%s">' % slugify(cat))
            out.append('<h2>%s <span class="cnt">%d/%d feitos · %d arquivos</span></h2>'
                       % (html_lib.escape(pretty_category(cat)), c_done, len(c_items), len(c_items)))

            by_sub = defaultdict(list)
            for r in c_items:
                by_sub[r["subcategory"]].append(r)

            def sub_blocks_html():
                chunks = []
                for sub in sorted(by_sub):
                    s_items = by_sub[sub]
                    s_done = sum(1 for r in s_items if r["status"] == "feito")
                    folder = Path(s_items[0]["rel"]).parent.as_posix().rstrip("/") + "/"
                    chunks.append('<div class="sub-block" id="sub-%s">' % slugify(sub))
                    chunks.append('<h3><span>%s</span><span class="n">%d arquivos · %d feitos</span></h3>'
                                  % (html_lib.escape(sub), len(s_items), s_done))
                    chunks.append('<div class="dir">%s</div>' % html_lib.escape(folder))
                    chunks.append('<div class="grid">')
                    for r in s_items:
                        chunks.append(card_html(r))
                    chunks.append('</div></div>')
                return "".join(chunks)

            if len(c_items) > 80:
                out.append('<details class="cat-details collapsed-by-default"><summary>Mostrar %d sprites desta categoria '
                           '(pasta <code>%s</code>) — recolhido para não pesar</summary>'
                           % (len(c_items), html_lib.escape(Path(c_items[0]["rel"]).parent.as_posix() + "/")))
                out.append(sub_blocks_html())
                out.append('</details>')
            else:
                out.append(sub_blocks_html())
            out.append('</section>')
        out.append('</section>')

    out.append(HTML_FOOT_JS)
    HTML_INDEX = DOCS / "index.html"
    write_lf(HTML_INDEX, "".join(out))
    print("Painel HTML gerado: %s" % HTML_INDEX.relative_to(ROOT))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--init-baseline", action="store_true", help="(re)cria docs/upscale/baseline.json com o estado atual")
    parser.add_argument("--detail", action="store_true", help="mostra subcategorias no resumo")
    parser.add_argument("--list", metavar="FILTRO", help="lista arquivos cujo caminho contem FILTRO")
    parser.add_argument("--list-novos", action="store_true", help="lista PNGs novos fora do baseline")
    parser.add_argument("--next", type=int, metavar="N", help="lista os N proximos sprites pendentes")
    parser.add_argument("--mark", nargs="+", metavar="ARQUIVO", help="marca arquivo(s) como feito manualmente")
    parser.add_argument("--unmark", nargs="+", metavar="ARQUIVO", help="remove marcacao manual")
    parser.add_argument("--write-inventory", action="store_true", help="regenera INVENTORY.md, inventory.csv e index.html")
    parser.add_argument("--write-html", action="store_true", help="regenera apenas docs/upscale/index.html (painel visual)")
    parser.add_argument("--json", action="store_true", help="saida JSON")
    args = parser.parse_args()

    if args.init_baseline:
        cmd_init_baseline()
        return

    baseline = load_baseline()
    current = scan_files(baseline)
    manual = load_manual()
    rows, new_files = build_rows(baseline, current, manual)

    if args.mark:
        cmd_mark(baseline, args.mark, True)
        return
    if args.unmark:
        cmd_mark(baseline, args.unmark, False)
        return

    if args.json:
        cmd_json(rows, new_files)
        return
    if args.list_novos:
        cmd_list_novos(new_files)
        return
    if args.next is not None:
        cmd_next(rows, args.next)
        return
    if args.list is not None:
        cmd_list(rows, new_files, args.list, scan_usages())
        return
    if args.write_inventory:
        cmd_write_inventory(rows, new_files, scan_usages())
        return
    if args.write_html:
        cmd_write_html(rows, new_files, scan_usages())
        return

    cmd_summary(rows, new_files, detail=args.detail)


if __name__ == "__main__":
    main()
