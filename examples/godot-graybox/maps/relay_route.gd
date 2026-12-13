extends Node3D

signal relay_reached
signal dock_reached

@export var survey_offset := Vector3.ZERO

const FLOOR := Color("#4d687e")
const TRIM := Color("#31485b")
const GOLD := Color("#ffc95d")
const MINT := Color("#54e0a7")

var dock: Area3D
var relay: Area3D
var relay_marker: Node3D
var spawn: Marker3D

func _ready() -> void:
	position += survey_offset
	_solid("DockSlab", Vector3(0, -0.2, 3), Vector3(5, 0.4, 6), FLOOR)
	_solid("GateSlab", Vector3(0, -0.2, -2), Vector3(5, 0.4, 4), Color("#547387"))
	_solid("WestShoulder", Vector3(-2.05, 0.55, -1.5), Vector3(1.9, 1.1, 0.7), TRIM)
	_solid("EastShoulder", Vector3(2.05, 0.55, -1.5), Vector3(1.9, 1.1, 0.7), TRIM)
	_solid("Spur", Vector3(4, -0.2, 1.5), Vector3(3, 0.4, 2), FLOOR)
	_solid("SpurStop", Vector3(5.25, 0.55, 1.5), Vector3(0.5, 1.1, 2), TRIM)

	# Ramp meets flat tops at z=-4 and z=-8, without rotating a box through the seam.
	_ramp()
	_solid("RelaySlab", Vector3(0, 0.8, -9.5), Vector3(5, 0.4, 3), FLOOR)
	_solid("RelayBackstop", Vector3(0, 1.55, -10.7), Vector3(5, 1.1, 0.6), TRIM)

	_mark("GateStrip", Vector3(0, 0.012, -1.5), Vector3(2.05, 0.02, 0.16), GOLD)
	_mark("SpurStrip", Vector3(5, 0.012, 1.5), Vector3(0.16, 0.02, 1.8), Color("#ff8672"))
	_mark("DockPad", Vector3(0, 0.012, 4.7), Vector3(2.4, 0.02, 1.6), MINT)
	_mark("RelayPad", Vector3(0, 1.012, -9.3), Vector3(2.4, 0.02, 1.6), GOLD)
	relay_marker = _mark("Beacon", Vector3(0, 2.4, -10.3), Vector3(0.48, 1.7, 0.48), GOLD)
	_sign("DOCK", Vector3(0, 0.06, 4.7), Color("#083b31"))
	_sign("NORTH   ↑", Vector3(0, 0.06, 0.2), Color("#e5f1ff"))
	_sign("CLOSED", Vector3(4.5, 0.06, 1.5), Color("#ffe0d9"))
	_sign("RELAY", Vector3(0, 1.06, -9.3), Color("#452a08"))

	spawn = Marker3D.new()
	spawn.name = "Spawn"
	spawn.position = Vector3(0, 0.06, 3.4)
	add_child(spawn)
	dock = _trigger("Dock", Vector3(0, 0.7, 4.7))
	relay = _trigger("Relay", Vector3(0, 1.7, -9.3))
	dock.body_entered.connect(func(body: Node3D) -> void:
		if body is CharacterBody3D:
			dock_reached.emit())
	relay.body_entered.connect(func(body: Node3D) -> void:
		if body is CharacterBody3D:
			relay_reached.emit())

func _material(color: Color) -> StandardMaterial3D:
	var material := StandardMaterial3D.new()
	material.albedo_color = color
	material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	return material

func _mark(label: String, center: Vector3, dimensions: Vector3, color: Color) -> MeshInstance3D:
	var marker := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = dimensions
	box.material = _material(color)
	marker.mesh = box
	marker.name = label
	marker.position = center
	add_child(marker)
	return marker

func _sign(copy: String, center: Vector3, color: Color) -> void:
	var label := Label3D.new()
	label.text = copy
	label.position = center
	label.rotation.x = -PI / 2.0
	label.pixel_size = 0.009
	label.font_size = 48
	label.outline_size = 0
	label.modulate = color
	add_child(label)

func _solid(label: String, center: Vector3, dimensions: Vector3, color: Color) -> void:
	_mark(label + "Mesh", center, dimensions, color)
	var body := StaticBody3D.new()
	var hull := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = dimensions
	hull.shape = box
	body.name = label
	body.position = center
	body.add_child(hull)
	add_child(body)

func _ramp() -> void:
	var corners := PackedVector3Array([
		Vector3(-2.5, 0, -4), Vector3(2.5, 0, -4),
		Vector3(2.5, 1, -8), Vector3(-2.5, 1, -8),
		Vector3(-2.5, -0.4, -4), Vector3(2.5, -0.4, -4),
		Vector3(2.5, 0.6, -8), Vector3(-2.5, 0.6, -8)])
	var body := StaticBody3D.new()
	body.name = "Ramp"
	var hull := CollisionShape3D.new()
	var convex := ConvexPolygonShape3D.new()
	convex.points = corners
	hull.shape = convex
	body.add_child(hull)
	add_child(body)

	var surface := SurfaceTool.new()
	surface.begin(Mesh.PRIMITIVE_TRIANGLES)
	for index in [0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 0, 4, 7, 0, 7, 3, 1, 2, 6, 1, 6, 5]:
		surface.add_vertex(corners[index])
	surface.generate_normals()
	var ramp_mesh := MeshInstance3D.new()
	ramp_mesh.mesh = surface.commit()
	var ramp_material := _material(Color("#607f91"))
	ramp_material.cull_mode = BaseMaterial3D.CULL_DISABLED
	ramp_mesh.material_override = ramp_material
	add_child(ramp_mesh)

func _trigger(label: String, center: Vector3) -> Area3D:
	var area := Area3D.new()
	area.name = label
	area.position = center
	area.collision_layer = 0
	var hull := CollisionShape3D.new()
	var box := BoxShape3D.new()
	box.size = Vector3(2.2, 1.3, 1.5)
	hull.shape = box
	area.add_child(hull)
	add_child(area)
	return area

func set_relay_active(value: bool) -> void:
	relay_marker.visible = not value
