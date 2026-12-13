extends SceneTree

const Session := preload("res://session/session.tscn")
const State := preload("res://session/session.gd").RunState
var session: Node3D
var passed := 0
var failed := 0

func _initialize() -> void:
	call_deferred("_run")

func _check(condition: bool, label: String) -> void:
	if condition:
		passed += 1
		print("PASS: ", label)
	else:
		failed += 1
		push_error("FAIL: " + label)

func _ticks(count: int) -> void:
	for step in count:
		await physics_frame
	await process_frame

func _key(code: Key, pressed: bool) -> void:
	var event := InputEventKey.new()
	event.physical_keycode = code
	event.pressed = pressed
	Input.parse_input_event(event)

func _hold(code: Key, frames: int) -> void:
	_key(code, true)
	await _ticks(frames)
	_key(code, false)
	await _ticks(2)

func _press_restart() -> void:
	_key(KEY_R, true)
	await _ticks(2)
	_key(KEY_R, false)
	await _ticks(4)

func _grounded() -> bool:
	return session.actor.is_on_floor()

func _cue_clear(point: Vector3) -> bool:
	var camera: Camera3D = session.camera
	if not camera.is_position_in_frustum(point):
		return false
	var screen := camera.unproject_position(point)
	var ray_origin := camera.project_ray_origin(screen)
	var ray := PhysicsRayQueryParameters3D.create(ray_origin, point)
	ray.exclude = [session.actor.get_rid()]
	return session.get_world_3d().direct_space_state.intersect_ray(ray).is_empty()

func _run() -> void:
	session = Session.instantiate()
	root.add_child(session)
	await _ticks(6)
	_check(session.state == State.SEARCHING and _grounded(), "main scene spawns grounded in SEARCHING")
	_check(absf(session.actor.global_position.z - 3.4) < 0.01, "spawn resolves to map marker")
	_check(_cue_clear(Vector3(0, 0.1, 4.7)), "dock center is in the camera frustum with clear geometry at spawn")

	await _hold(KEY_DOWN, 22)
	_check(session.state == State.SEARCHING and "Dock locked" in session.detail, "dock rejects courier before relay")
	await _hold(KEY_UP, 45)
	await _hold(KEY_RIGHT, 25)
	await _hold(KEY_UP, 52)
	_check(session.actor.position.z > -1.2 and _grounded(), "off-center approach collides with door shoulder")
	await _hold(KEY_A, 25)
	await _hold(KEY_W, 66)
	_check(session.actor.position.z < -4.8 and _grounded(), "center doorway and slab-to-ramp seam traverse under input")
	_check(session.actor.position.y > 0.1 and session.actor.position.y < 0.8, "mid-ramp gains height")
	await _hold(KEY_W, 51)
	_check(session.actor.position.y > 0.98 and _grounded(), "ramp crest joins raised relay landing")
	_check(_cue_clear(Vector3(0, 2.4, -10.2)), "amber beacon is in camera frustum with clear geometry at relay approach")
	await _hold(KEY_W, 18)
	_check(session.state == State.RETURNING and not session.route.relay_marker.visible, "physical relay trigger arms return and hides beacon")
	await _hold(KEY_S, 100)
	_check(_grounded() and session.actor.position.y < 0.03, "ramp descent and floor seam remain traversable")
	await _hold(KEY_S, 120)
	_check(session.state == State.WON and not session.actor.active, "physical dock trigger wins only after relay")

	var old_run: Node3D = session.run
	await _press_restart()
	_check(not is_instance_valid(old_run), "R removes and frees the completed run")
	_check(session.state == State.SEARCHING and _grounded() and session.route.relay_marker.visible
		and session.actor.active and session.get_child_count() == 4, "restart restores actor, objective and one live run")

	await _hold(KEY_W, 29)
	await _hold(KEY_D, 98)
	_check(session.actor.position.x > 4.62 and session.actor.position.x < 4.72 and _grounded(), "spur dead end blocks eastward travel")
	# No floor on the north side of the spur.
	await _hold(KEY_W, 110)
	_check(session.state == State.LOST and not session.actor.active, "stepping off spur truly falls and enters LOST")
	await _press_restart()
	_check(session.state == State.SEARCHING and _grounded() and absf(session.actor.position.x) < 0.01,
		"R after failure returns courier to spawn")

	# Swap content at the composition root, then play the same full loop via physics.
	session.map_scene = load("res://maps/relay_route_alt.tscn")
	session.appearance = load("res://actors/courier_visual_alt.tscn")
	await _press_restart()
	_check(absf(session.actor.position.x - 20.0) < 0.01, "alternate map changes world-space spawn without changing session code")
	_check(session.actor.visual.name == "AmberCourier" and is_equal_approx(session.actor.get_node("Hull").shape.radius, 0.33),
		"alternate visual instantiates without modifying collision")
	await _hold(KEY_W, 214)
	_check(session.state == State.RETURNING, "swapped map and visual preserve physical relay activation")
	await _hold(KEY_S, 237)
	_check(session.state == State.WON, "swapped map and visual preserve the physical round trip")
	print("Beacon Return: %d passed, %d failed" % [passed, failed])
	quit(0 if failed == 0 else 1)
