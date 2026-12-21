extends CanvasLayer

func _ready() -> void:
	Input.joy_connection_changed.connect(_onJoyConnectionChanged)
	updateVisibility()

func _onJoyConnectionChanged(_device: int, _connected: bool) -> void:
	updateVisibility()

func updateVisibility() -> void:
	visible = Global.isTouchControlsActive()
