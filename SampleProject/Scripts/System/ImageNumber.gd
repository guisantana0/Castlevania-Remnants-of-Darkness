extends HBoxContainer
class_name ImageNumber

## Altura (em espaco local do HBox) que cada digito ocupa. A largura vem da
## proporcao do PNG (os digitos de New/Numbers tem larguras diferentes).
const DIGIT_HEIGHT: float = 8.0

var path = "res://assets/sprites/HUD/InGameHUD/New/Numbers/"

func updateHP(_HP, _MHP):
	if _HP <= _MHP/4:
		modulate = Color(1, 0.776, 0.302)
	else:
		modulate = Color(1, 1, 1)
	printNumber(_HP)
	
func printNumber(value: int):
	for child in get_children():
		child.queue_free()
	for i in str(value):
		var num = TextureRect.new()
		add_child(num)
		var digit: Texture2D = load(path + i + ".png")
		num.texture = digit
		num.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		num.stretch_mode = TextureRect.STRETCH_SCALE
		var aspect: float = float(digit.get_width()) / float(digit.get_height()) if digit.get_height() > 0 else 0.6
		num.custom_minimum_size = Vector2(DIGIT_HEIGHT * aspect, DIGIT_HEIGHT)
