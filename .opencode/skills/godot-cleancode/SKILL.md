---
name: clean-code-godot
description: Clean Code especializado em Godot 4.x (GDScript, cenas, nós, sinais e performance). Use ao criar, revisar ou refatorar scripts, cenas, componentes e arquitetura de projetos Godot.
---

# Clean Code Godot 4.x

> Baseado no GDScript Style Guide oficial, nas boas práticas de organização de cenas do Godot 4.3+ e nos princípios de Clean Code adaptados ao paradigma de nós e sinais do engine.

## 1. Quando usar

- Criar ou alterar scripts GDScript (`.gd`).
- Estruturar cenas (`.tscn`), nós e subcenas.
- Definir comunicação entre nós (sinais vs chamadas diretas).
- Revisar performance de scripts e cenas.
- Refatorar código Godot legado ou gerado por agente.

## 2. Princípios centrais adaptados ao Godot

### 2.1 Nomes revelam intenção — e seguem o padrão do engine

| Elemento | Convenção | Exemplo correto | Evitar |
|---|---|---|---|
| Arquivos `.gd` | `snake_case.gd` | `player_controller.gd` | `PlayerController.gd` |
| Classes nomeadas (`class_name`) | `PascalCase` | `class_name PlayerController` | `class_name player_controller` |
| Variáveis e funções | `snake_case` | `current_health`, `take_damage()` | `currentHealth`, `TakeDamage()` |
| Sinais | **Passado** (`snake_case`) | `door_opened`, `score_changed` | `open_door`, `score_change` |
| Constantes | `CONSTANT_CASE` | `MAX_SPEED = 200` | `maxSpeed = 200` |
| Enums (nome) | `PascalCase` singular | `enum Element { ... }` | `enum Elements { ... }` |
| Enums (membros) | `CONSTANT_CASE` | `EARTH`, `WATER` | `Earth`, `Water` |
| Métodos virtuais / privados | Prefixo `_` | `_ready()`, `_recalculate_path()` | `ready()`, `recalculate_path()` |
| Nós na cena | `PascalCase` descritivo | `SaveButton`, `PlayerSprite` | `Button1`, `Node2D` |
| Abreviações | Evitar | `PlayerController` | `PlyrCtrl` |

**Fonte:** GDScript Style Guide oficial. A consistência com o estilo do engine evita conflitos com o editor e facilita revisão.

### 2.2 Funções pequenas, com uma responsabilidade e sem flags

- Funções devem fazer **uma coisa** e ter nomes que digam o que fazem.
- Evite *flag arguments* (`func update(is_physics: bool)`). Prefira funções separadas: `update_physics()` e `update_process()`.
- Prefira **poucos parâmetros**; se precisar de muitos, use um `Resource` ou uma `RefCounted` como DTO.
- Não esconda efeitos colaterais: se a função emite sinal, salva, instancia ou remove nó, o nome deve deixar isso claro.

### 2.3 Cenas como componentes: composição em vez de herança profunda

- **Uma cena, uma responsabilidade.** Cada cena deve ser reutilizável e conter tudo o que precisa para funcionar.
- Prefira **composição de componentes** a hierarquias profundas de herança:

```text
Player.tscn
├── CharacterBody2D (player.gd)
│   ├── Sprite2D
│   ├── CollisionShape2D
│   ├── HealthComponent (health_component.tscn)
│   ├── HitboxComponent (hitbox_component.tscn)
│   └── MovementComponent (movement_component.tscn)
```

- Subcenas devem ser **autocontidas**; se precisarem de contexto externo, use **injeção de dependência** (pai inicializa propriedades, `Callable` ou `NodePath`), não `get_node("../../..")` frágil.

### 2.4 Sinais: "Signal Up, Call Down"

- **Sinais são eventos no passado.** Use `died`, `health_changed`, `item_collected`. Para comandos, chame método diretamente: `take_damage()`, `kill()`.
- **Crianças emitem sinais para cima; pais chamam métodos para baixo.**
- Use **sinais tipados** quando possível:

```gdscript
signal health_changed(current: int, maximum: int)
signal died
```

- Use `signal.connect(_callback)` em vez de `connect("signal_name", ...)` para validação em tempo de compilação.
- Não conecte o mesmo `Callable` duas vezes sem `CONNECT_REFERENCE_COUNTED`.
- Desconecte sinais de nós que serão liberados (`queue_free`) para evitar *ghost signals*.
- **Não use sinal como comando** (top-down). Sinal não substitui chamada de método.

### 2.5 Tipagem estática obrigatória quando viável

- Use tipagem em variáveis, parâmetros, retornos e sinais.
- Em Godot 4.x, tipos conhecidos em tempo de compilação permitem **opcodes otimizados** e evitam checagem dinâmica de `Variant` em runtime.

```gdscript
var health: int = 100
const MOVE_SPEED: float = 50.0

func take_damage(amount: int) -> void:
    health -= amount
```

- Prefira `:=` para inferência segura quando o tipo for óbvio.
- Ative o aviso de "untyped declaration" no editor para não regredir.

### 2.6 Ordem e formatação do script (GDScript Style Guide)

Organize o arquivo nesta ordem para leitura de cima para baixo:

```text
01. @tool, @icon, @static_unload
02. class_name
03. extends
04. ## doc comment
05. signals
06. enums
07. constants
08. static variables
09. @export variables
10. variáveis regulares
11. @onready variables
12. _static_init()
13. métodos estáticos
14. métodos virtuais sobrescritos (_init, _enter_tree, _ready, _process, _physics_process, ...)
15. métodos customizados sobrescritos
16. demais métodos
17. classes internas
```

- Público antes de privado.
- `_init` e `_ready` antes de métodos que modificam o objeto em runtime.

### 2.7 Comentários: "porquê", não "o quê"

- Use `##` para documentação de classe e membros (aparece no editor).
- Comente decisões não óbvias: por que um sinal foi desconectado, por que um `await` foi usado, por que um nó é opcional.
- **Proibido código comentado.** Remova ou use controle de versão.
- Não comente o óbvio (`# incrementa i`).

### 2.8 Tratamento de erros e contratos explícitos

- Não engula erros. Use `push_error()`, `assert()` em invariantes de desenvolvimento ou retorne `null`/`Error` de forma explícita.
- Em funções que buscam nós, valide o resultado:

```gdscript
@onready var _health: HealthComponent = $HealthComponent as HealthComponent
```

- Prefira `get_node_or_null()` quando o nó for opcional; use `get_node()` quando for obrigatório e deixe falhar cedo.
- Em `_ready`, valide dependências críticas com `assert` ou `push_error`.

### 2.9 Performance sem sacrificar legibilidade

- **Tipagem estática** é a otimização mais barata e legível.
- Evite `get_node()` em `_process`/`_physics_process`; cacheie em `@onready`.
- Evite alocar objetos por frame (strings, arrays, dicionários) em loops críticos.
- Use `@onready` para referências de nó; não refaça lookup toda hora.
- Prefira `Callable` e conexões tipadas a strings.
- Em cenas grandes, divida em subcenas para reduzir complexidade e facilitar *culling* lógico.
- Meça antes/depois: use o profiler do Godot e compare tempo de frame, chamadas e alocações.

### 2.10 Testes e refatoração

- Godot suporta testes com **GUT** (Godot Unit Test) ou **GdUnit4**. Se o projeto usar, escreva testes para lógica pura (`RefCounted`, `Resource`, serviços) e para contratos de sinal.
- Refatore com testes ou com cena de smoke test; não altere comportamento observável sem validação.
- Refatoração deve preservar:
  - conexões de sinal existentes;
  - nomes de nós referenciados por `NodePath` externos;
  - contratos de `@export` usados em cenas.

## 3. Checklist "Clean Code Godot" (gate final)

- [ ] Nomes seguem o GDScript Style Guide (snake_case, PascalCase, CONSTANT_CASE, sinais no passado).
- [ ] Funções pequenas, com uma responsabilidade e sem flag arguments.
- [ ] Cenas autocontidas; composição em vez de herança profunda.
- [ ] Comunicação por sinal no passado; comandos por chamada direta.
- [ ] Sinais tipados e conectados via `signal.connect(_callback)`.
- [ ] Tipagem estática em variáveis, parâmetros e retornos.
- [ ] `@onready` para referências de nó; sem `get_node()` em loop de frame.
- [ ] Sem código comentado; comentários só para "porquê".
- [ ] Ordem do script conforme style guide.
- [ ] Erros explícitos (`push_error`, `assert`, retorno `null` documentado).
- [ ] Sem alocação desnecessária em `_process`/`_physics_process`.
- [ ] Refatoração validada com profiler/testes/smoke test.

## 4. Antipadrões proibidos (Godot)

| Antipadrão | Por que evitar | Alternativa |
|---|---|---|
| `get_node("../../UI/HealthBar")` dentro de lógica de dano | Acoplamento forte à árvore; quebra ao mover cena. | Sinal `health_changed` para o pai/UI. |
| Sinal como comando (`emit_signal("kill")`) | Inverte fluxo; sinais são eventos, não ordens. | Chamar `kill()` diretamente. |
| `connect("died", self, "_on_died")` (string) | Erro silencioso por typo. | `died.connect(_on_died)`. |
| Variáveis sem tipo em código novo | Perde performance de opcode e segurança. | `var health: int`. |
| `_process` com `get_node` ou `find_child` | Custo por frame desnecessário. | `@onready var`. |
| Cena gigante com dezenas de responsabilidades | Difícil reuso e manutenção. | Subcenas/componentes. |
| Código comentado "para não perder" | Polui leitura; versionamento já guarda. | Remover. |
| Flag argument `update(true, false)` | Legibilidade e testabilidade ruins. | Funções separadas ou enum explícito. |

## 5. Exemplos rápidos

### 5.1 Componente de saúde limpo

```gdscript
class_name HealthComponent
extends Node

signal health_changed(current: int, maximum: int)
signal died

@export var max_health: int = 100

var current_health: int:
    set(value):
        current_health = clamp(value, 0, max_health)
        health_changed.emit(current_health, max_health)
        if current_health <= 0:
            died.emit()

func _ready() -> void:
    current_health = max_health

func take_damage(amount: int) -> void:
    current_health -= amount
```

### 5.2 Pai orquestrando componentes

```gdscript
class_name Player
extends CharacterBody2D

@onready var _health: HealthComponent = $HealthComponent
@onready var _movement: MovementComponent = $MovementComponent

func _ready() -> void:
    _health.died.connect(_on_died)

func _physics_process(delta: float) -> void:
    var input_dir := Input.get_vector("left", "right", "up", "down")
    _movement.move(input_dir, delta)

func _on_died() -> void:
    queue_free()
```

## 6. Referências

- GDScript Style Guide (Godot 4.x).
- GDScript static typing (Godot 4.3+).
- Scene organization (Godot 4.3+).
- Scene Composition Patterns (comunidade).
- Signal Architecture (Signal Up/Call Down).