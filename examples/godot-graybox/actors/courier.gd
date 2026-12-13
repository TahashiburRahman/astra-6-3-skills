extends CharacterBody3D

@export var appearance: PackedScene = preload("res://actors/courier_visual.tscn")

const SPEED := 4.0
const GRAVITY := 18.0

var active := true
var visual: Node3D

func _ready() -> void:
	visual = appearance.instantiate()
	add_child(visual)

func _physics_process(delta: float) -> void:
	if not active:
		return
	var direction := Input.get_vector("west", "east", "north", "south")
	velocity.x = direction.x * SPEED
	velocity.z = direction.y * SPEED
	velocity.y -= GRAVITY * delta
	move_and_slide()
