extends Control

# Updates the gold/time values shown in the top-right header of the pause submenus.
@export var gold_value: Label
@export var time_value: Label

func _process(_delta: float) -> void:
	if not is_visible_in_tree():
		return
	if gold_value != null:
		gold_value.text = str(Global.getStat("GOLD"))
	if time_value != null and Global.player != null:
		time_value.text = Global.player.stats.play_time._to_string()
