extends Node2D
const PRESSED_COLOR: Color = Color(1,0,1,1)
const DEFAULT_COLOR: Color = Color(1,1,1,1)

func _ready() -> void:
	for i in range(0, get_child_count()):
		if i != get_child_count()-1:
			get_child(i).connect("pressed", press.bind(i))
			get_child(i).connect("released", release.bind(i))
		else:
			get_child(i).connect("pressed", toggle_touch)
	Input.joy_connection_changed.connect(_onJoyConnectionChanged)
	updateTouchState()

func press(button_index: int) -> void:
	get_child(button_index).modulate = PRESSED_COLOR
	
func release(button_index: int) -> void:
	get_child(button_index).modulate = DEFAULT_COLOR
	
func toggle_touch() -> void:
	var enabled: bool = not Global.game.touch_screen_enabled
	Global.game.touch_screen_enabled = enabled
	setButtonsVisible(enabled)

func _onJoyConnectionChanged(_device: int, _connected: bool) -> void:
	updateTouchState()

func updateTouchState() -> void:
	var enabled: bool = Global.isTouchControlsActive()
	var layer: CanvasLayer = get_parent() as CanvasLayer
	if layer != null:
		layer.visible = enabled
	setButtonsVisible(enabled)
	if Global.game != null:
		Global.game.touch_screen_enabled = enabled

func setButtonsVisible(enabled: bool) -> void:
	for i in range(0, get_child_count()-1):
		get_child(i).visible = enabled
