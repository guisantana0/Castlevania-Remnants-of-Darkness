extends Control

## Tela de seleção de idioma exibida no início do jogo (antes da tela de título).
## Cada bandeira (TextureButton "Flag" dentro de um item do GridContainer)
## corresponde a um índice em Global.Languages / Global.langs.
## A escolha é salva em user://settings.cfg (ver Global.saveLanguage/loadSavedLanguage).

const TITLE_SCENE_PATH: String = "res://SampleProject/extra_scenes/title_screen.tscn"
const TITLE_TRANSLATION_KEY: String = "LANGUAGE_SELECT_LABEL"
const GRID_COLUMNS: int = 4
const CONFIRM_DELAY: float = 0.18
const TWEEN_DURATION: float = 0.1
const FLAG_FOCUSED_COLOR: Color = Color(1, 1, 1, 1)
const FLAG_UNFOCUSED_COLOR: Color = Color(0.58, 0.55, 0.66, 1)
const FLAG_FOCUSED_SCALE: Vector2 = Vector2(1.08, 1.08)

@export var title_label: Label
@export var flag_grid: GridContainer
@export var sound: PolyphonicMenuAudio

var _buttons: Array[TextureButton] = []
var _tweens: Array[Tween] = []
var _changing_scene: bool = false

func _ready() -> void:
	_collectButtons()
	_connectButtons()
	title_label.text = tr(TITLE_TRANSLATION_KEY)
	if not _buttons.is_empty():
		var current: int = clampi(int(Global.language), 0, _buttons.size() - 1)
		_buttons[current].grab_focus.call_deferred()
	_updatePivots.call_deferred()

func _collectButtons() -> void:
	_buttons.clear()
	_tweens.clear()
	for child in flag_grid.get_children():
		var button: TextureButton = child.get_node_or_null("Flag") as TextureButton
		if button == null:
			continue
		_buttons.append(button)
		_tweens.append(null)
		button.modulate = FLAG_UNFOCUSED_COLOR
		button.scale = Vector2.ONE

func _updatePivots() -> void:
	for button in _buttons:
		button.pivot_offset = button.size / 2.0

func _connectButtons() -> void:
	var count: int = _buttons.size()
	for i in range(count):
		var button: TextureButton = _buttons[i]
		button.focus_entered.connect(_onFlagFocused.bind(i))
		button.focus_exited.connect(_onFlagUnfocused.bind(i))
		button.mouse_entered.connect(_onFlagMouseEntered.bind(i))
		button.pressed.connect(_onFlagPressed.bind(i))
		# navegação em grade com wrap-around
		button.focus_neighbor_left = _buttons[posmod(i - 1, count)].get_path()
		button.focus_neighbor_right = _buttons[posmod(i + 1, count)].get_path()
		button.focus_neighbor_top = _buttons[posmod(i - GRID_COLUMNS, count)].get_path()
		button.focus_neighbor_bottom = _buttons[posmod(i + GRID_COLUMNS, count)].get_path()
		button.focus_next = _buttons[posmod(i + 1, count)].get_path()
		button.focus_previous = _buttons[posmod(i - 1, count)].get_path()

func _onFlagFocused(index: int) -> void:
	_highlightFlag(index, true)
	_playSound("cursor")

func _onFlagUnfocused(index: int) -> void:
	_highlightFlag(index, false)

func _onFlagMouseEntered(index: int) -> void:
	if _changing_scene:
		return
	_buttons[index].grab_focus()

func _onFlagPressed(index: int) -> void:
	if _changing_scene:
		return
	_changing_scene = true
	_playSound("select")
	applyLanguage(index)
	await get_tree().create_timer(CONFIRM_DELAY).timeout
	get_tree().change_scene_to_file(TITLE_SCENE_PATH)

func applyLanguage(index: int) -> void:
	if index < 0 or index >= Global.langs.size():
		return
	Global.language = Global.Languages.values()[index]
	TranslationServer.set_locale(Global.langs[index])
	Global.saveLanguage()
	if Global.settings_node != null and Global.settings_node.settings.has("language"):
		Global.settings_node.settings["language"] = index
	title_label.text = tr(TITLE_TRANSLATION_KEY)

func _highlightFlag(index: int, focused: bool) -> void:
	if index < 0 or index >= _buttons.size():
		return
	var button: TextureButton = _buttons[index]
	var prev: Tween = _tweens[index]
	if prev != null and prev.is_valid():
		prev.kill()
	var tween: Tween = create_tween().set_parallel(true)
	tween.tween_property(button, "modulate", FLAG_FOCUSED_COLOR if focused else FLAG_UNFOCUSED_COLOR, TWEEN_DURATION)
	tween.tween_property(button, "scale", FLAG_FOCUSED_SCALE if focused else Vector2.ONE, TWEEN_DURATION)
	_tweens[index] = tween

func _playSound(tag: String) -> void:
	if sound != null:
		sound.play_sound_effect_from_library(tag)
