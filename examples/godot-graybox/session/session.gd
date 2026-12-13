extends Node3D

enum RunState { SEARCHING, RETURNING, WON, LOST }

@export var map_scene: PackedScene = preload("res://maps/relay_route.tscn")
@export var courier_scene: PackedScene = preload("res://actors/courier.tscn")
@export var appearance: PackedScene

const HudScript := preload("res://ui/status.gd")

var state := RunState.SEARCHING
var run: Node3D
var route: Node3D
var actor: CharacterBody3D
var camera: Camera3D
var hud: CanvasLayer
var detail: String

func _ready() -> void:
	_register_controls()
	var light := DirectionalLight3D.new()
	light.rotation_degrees = Vector3(-60, -20, 0)
	light.light_energy = 1.35
	add_child(light)
	camera = Camera3D.new()
	camera.projection = Camera3D.PROJECTION_ORTHOGONAL
	camera.size = 11.0
	add_child(camera)
	hud = HudScript.new()
	add_child(hud)
	restart()

func _register_controls() -> void:
	_bind("north", [KEY_W, KEY_UP])
	_bind("south", [KEY_S, KEY_DOWN])
	_bind("west", [KEY_A, KEY_LEFT])
	_bind("east", [KEY_D, KEY_RIGHT])
	_bind("restart", [KEY_R])

func _bind(action: StringName, keycodes: Array) -> void:
	if InputMap.has_action(action):
		return
	InputMap.add_action(action)
	for keycode in keycodes:
		var event := InputEventKey.new()
		event.physical_keycode = keycode
		InputMap.action_add_event(action, event)

func _register_actor() -> void:
	actor = courier_scene.instantiate()
	if appearance != null:
		actor.appearance = appearance
	actor.position = run.to_local(route.spawn.global_position)
	run.add_child(actor)

func restart() -> void:
	if is_instance_valid(run):
		route.relay_reached.disconnect(_on_relay)
		route.dock_reached.disconnect(_on_dock)
		remove_child(run)
		run.queue_free()
	run = Node3D.new()
	run.name = "Run"
	add_child(run)
	route = map_scene.instantiate()
	run.add_child(route)
	route.relay_reached.connect(_on_relay)
	route.dock_reached.connect(_on_dock)
	_register_actor()
	state = RunState.SEARCHING
	_present("Reach the amber relay north of the gate.")
	_track_camera()

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("restart") and not event.is_echo():
		restart()

func _physics_process(_delta: float) -> void:
	if state in [RunState.SEARCHING, RunState.RETURNING] and actor.global_position.y < -2.5:
		state = RunState.LOST
		actor.active = false
		_present("Off the platform. Press R to try again.")

func _process(_delta: float) -> void:
	if state != RunState.LOST:
		_track_camera()

func _track_camera() -> void:
	var target := actor.global_position
	target.y = maxf(target.y, 0.0)
	camera.position = target + Vector3(0, 10, 5)
	camera.look_at(target + Vector3(0, 0, -1.3))

func _on_relay() -> void:
	if state == RunState.SEARCHING:
		state = RunState.RETURNING
		route.set_relay_active(true)
		_present("Relay secured. Return to the mint dock.")

func _on_dock() -> void:
	if state == RunState.SEARCHING:
		_present("Dock locked. Find the amber relay first.")
	elif state == RunState.RETURNING:
		state = RunState.WON
		actor.active = false
		_present("Delivered. Press R to play again.")

func _present(copy: String) -> void:
	detail = copy
	hud.present(copy)
