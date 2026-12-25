extends Menu
class_name MenuButtons

func on_button_pressed(which):
	match which.get_index():
		0:
			menu.Transitioned.emit(menu, "items")
		1:
			menu.Transitioned.emit(menu, "equip")
		2:
			menu.Transitioned.emit(menu, "skills")
		3:
			menu.Transitioned.emit(menu, "hints")
		4:
			menu.Transitioned.emit(menu, "options")
		5:
			menu.Transitioned.emit(menu, "summons")
		6:
			menu.Transitioned.emit(menu, "combine")
		7:
			menu.Transitioned.emit(menu, "bestiary")
	sound.play_sound_effect_from_library("confirm")
