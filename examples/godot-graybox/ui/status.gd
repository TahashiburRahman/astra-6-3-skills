extends CanvasLayer

var status: Label

func _ready() -> void:
	var card := PanelContainer.new()
	card.position = Vector2(22, 20)
	var style := StyleBoxFlat.new()
	style.bg_color = Color("#142537")
	style.border_color = Color("#426276")
	style.set_border_width_all(1)
	style.set_corner_radius_all(12)
	style.content_margin_left = 16
	style.content_margin_right = 16
	style.content_margin_top = 11
	style.content_margin_bottom = 11
	card.add_theme_stylebox_override("panel", style)
	add_child(card)
	var rows := VBoxContainer.new()
	card.add_child(rows)
	_label(rows, "FIELD TEST  /  BEACON RETURN", 16, Color("#54e0a7"))
	status = _label(rows, "", 23, Color("#f4f9ff"))
	_label(rows, "WASD / Arrows: move     R: restart     Stay on the platform", 14, Color("#a6bdcc"))

func _label(parent: Control, copy: String, size: int, color: Color) -> Label:
	var line := Label.new()
	line.text = copy
	line.add_theme_font_size_override("font_size", size)
	line.add_theme_color_override("font_color", color)
	parent.add_child(line)
	return line

func present(copy: String) -> void:
	status.text = copy
