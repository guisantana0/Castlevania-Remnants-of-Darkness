extends Sprite2D

@export var pages: Array[Texture2D] = []
@export var frame_size: Vector2i = Vector2i(464, 350)

var frame_index: int = 0:
	set(value):
		frame_index = maxi(value, 0)
		applyFrame()

func _ready() -> void:
	applyFrame()

func applyFrame() -> void:
	if pages.is_empty():
		return
	var remaining: int = frame_index
	for page in pages:
		if page == null:
			continue
		var columns: int = int(page.get_width() / frame_size.x)
		var rows: int = int(page.get_height() / frame_size.y)
		var page_frames: int = columns * rows
		if remaining < page_frames:
			hframes = columns
			vframes = rows
			texture = page
			frame = remaining
			return
		remaining -= page_frames
