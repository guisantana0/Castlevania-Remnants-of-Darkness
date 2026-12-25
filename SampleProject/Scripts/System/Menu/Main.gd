extends MenuState
class_name InvMenu

@export var elements: Control
@export var id_label: RichTextLabelWithButtons
@export var combine_button: InventoryButton
@export var bestiary_button: InventoryButton
@export var MP_bar: TextureProgressBar

func enter():
	MP_bar.texture_progress = Global.HUD.mana.texture_progress
	animation.play_backwards("change")
	if last_button == null or last_button.disabled:
		focusFirstEnabled()
	else:
		last_button.grab_focus()
	updateStats()
	
func focusFirstEnabled():
	var menu_container: Node = get_node("Display/Menu")
	for child in menu_container.get_children():
		if child is Button and not child.disabled:
			child.grab_focus()
			return
	
func Update(delta: float):
	if Input.is_action_just_pressed("ui_cancel"):
		Transitioned.emit(self, "closed")
	if Input.is_action_just_pressed("guard") and Global.player.innocent_devil != null:
		Transitioned.emit(self, "devil")
		animation.play("change")
	
func Physics_Update(delta: float):
	pass
		
func updateStats():
	elements.SubStatValues.text = ""
	elements.ExperienceValues.text = ""
	elements.GoldValue.text = ""
	
	var level: int = Global.getStat("LV")
	var hp: int = Global.getStat("HP")
	var max_hp: int = Global.getStat("MHP")
	
	elements.MainStatsValues.text = str(level)
	if elements.hp_label != null:
		elements.hp_label.text = tr("MENU_HP") + ": %d / %d" % [hp, max_hp]
	
	elements.health_bar.value = float(hp) / max_hp * elements.health_bar.max_value
	if Global.player.unlocked_magic:
		elements.mana_bar.value = float(Global.getStat("MP")) / Global.getStat("MMP") * elements.mana_bar.max_value
	else:
		elements.mana_bar.value = 0
	elements.synergy_bar.value = float(Global.getStat("SP")) / Global.getStat("MSP") * elements.synergy_bar.max_value
	
	for stat in ["ATK", "DEF"]:
		elements.SubStatValues.text += str(Global.getStat(stat)) + "\n"
	for stat in Global.getBasicStats():
		elements.SubStatValues.text += str(stat) + "\n"
	
	var exp_value: int = Global.getStat("EXP")
	var exp_needed: int = Global.player.expNeededToLvUp()
	elements.ExperienceValues.text = "%d / %d XP" % [exp_value, exp_needed]
	if elements.next_label != null:
		elements.next_label.text = tr("MENU_NEXT") + ": " + str(max(exp_needed - exp_value, 0))
	if elements.exp_bar != null:
		elements.exp_bar.value = 0.0 if exp_needed <= 0 else float(exp_value) / exp_needed * elements.exp_bar.max_value
	elements.GoldValue.text += str(Global.getStat("GOLD"))
	elements.TimeValue.text = Global.player.stats.play_time._to_string()
	
	showButtonWithCondition(default_button, "SUMMON_BUTTON", Global.player.pocket_size > 0)
	showButtonWithCondition(combine_button, "COMBINE_BUTTON", Global.player.stats.findItem(Skill.Skills.BLACKSMITH_CONTRACT, Global.player.stats.skill_inventory))
	showButtonWithCondition(bestiary_button, "BESTIARY_BUTTON", Global.player.stats.findItem(Skill.Skills.TOME_OF_MONSTERS, Global.player.stats.skill_inventory))
	
	var new_icon: TextureRect = combine_button.get_node_or_null("New")
	if new_icon != null:
		if not combine_button.disabled:
			CombineButtons.new_craftable_items = false
			InvCombine.verifyNewRecipe.call()
			new_icon.visible = CombineButtons.new_craftable_items
		else:
			new_icon.visible = false
	
	# This line will be decommented in a further update, when there are more than one innocent devil
	#default_button.disabled = true
	default_button.disabled = Global.player.pocket_size == 0
	id_label.visible = Global.player.innocent_devil != null

func showButtonWithCondition(button: InventoryButton, button_name: String, condition: bool):
	if condition:
		button.text = button_name
	else:
		button.text = ""
	button.disabled = not condition
	var icon: Control = button.get_node_or_null("Icon")
	if icon != null:
		icon.visible = condition
