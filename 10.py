# Practical 10: Rule Based System - Laptop Troubleshooting (Forward Chaining)
# Facts are collected from the user, then IF-THEN rules fire repeatedly
# until no new fact can be derived.

RULES = [
    # (conditions that must all be true, fact to conclude)
    ({"no_power", "charger_connected"},               "check_charger_or_battery"),
    ({"no_power", "battery_old"},                     "replace_battery"),
    ({"no_display", "has_power"},                     "display_problem"),
    ({"display_problem", "external_monitor_works"},   "replace_screen_or_cable"),
    ({"display_problem", "external_monitor_fails"},   "graphics_card_problem"),
    ({"slow", "disk_full"},                           "free_up_disk_space"),
    ({"slow", "high_cpu"},                            "scan_for_malware_or_close_apps"),
    ({"slow", "old_hdd"},                             "upgrade_to_ssd"),
    ({"overheating", "loud_fan"},                     "clean_fan_and_vents"),
    ({"overheating", "high_cpu"},                     "reduce_load_and_reapply_thermal_paste"),
    ({"no_wifi", "other_devices_work"},               "reset_laptop_network_adapter"),
    ({"no_wifi", "other_devices_fail"},               "restart_router"),
]

ADVICE = {
    "check_charger_or_battery":              "Try another charger/outlet; remove and reinsert the battery.",
    "replace_battery":                       "Battery is worn out - replace the battery.",
    "replace_screen_or_cable":               "Replace the display panel or its cable.",
    "graphics_card_problem":                 "Update/reinstall GPU drivers; if that fails, service the motherboard/GPU.",
    "free_up_disk_space":                    "Delete unused files / run Disk Cleanup.",
    "scan_for_malware_or_close_apps":        "Run an antivirus scan and close heavy background apps.",
    "upgrade_to_ssd":                        "Upgrade the hard disk to an SSD.",
    "clean_fan_and_vents":                   "Clean dust from fan and vents.",
    "reduce_load_and_reapply_thermal_paste": "Close heavy apps and re-apply thermal paste.",
    "reset_laptop_network_adapter":          "Disable/enable the Wi-Fi adapter or reinstall its driver.",
    "restart_router":                        "Restart the router / contact your ISP.",
}

QUESTIONS = [
    ("no_power",              "Does the laptop fail to turn on at all?"),
    ("charger_connected",     "Is the charger connected?"),
    ("battery_old",           "Is the battery more than 3 years old?"),
    ("no_display",            "Is the screen blank?"),
    ("has_power",             "Do the lights/fan show it has power?"),
    ("external_monitor_works","Does an external monitor work?"),
    ("external_monitor_fails","Does an external monitor also fail?"),
    ("slow",                  "Is the laptop very slow?"),
    ("disk_full",             "Is the disk almost full?"),
    ("high_cpu",              "Is CPU usage constantly high?"),
    ("old_hdd",               "Does it use an old HDD (not SSD)?"),
    ("overheating",           "Is the laptop overheating?"),
    ("loud_fan",              "Is the fan very loud?"),
    ("no_wifi",               "Is Wi-Fi not working?"),
    ("other_devices_work",    "Do other devices connect to the same Wi-Fi?"),
    ("other_devices_fail",    "Do other devices also fail to connect?"),
]

def forward_chain(facts):
    facts = set(facts)
    changed = True
    while changed:
        changed = False
        for conditions, conclusion in RULES:
            if conditions <= facts and conclusion not in facts:
                facts.add(conclusion)
                print(f"  Rule fired: IF {sorted(conditions)} THEN {conclusion}")
                changed = True
    return facts

if __name__ == "__main__":
    print("=== Laptop Troubleshooting Rule-Based System ===")
    print("Answer y/n.\n")
    facts = set()
    for key, q in QUESTIONS:
        if input(q + " (y/n): ").strip().lower().startswith('y'):
            facts.add(key)
    print("\nInference:")
    result = forward_chain(facts)
    solutions = [f for f in result if f in ADVICE]
    print("\nRecommendations:")
    if solutions:
        for s in solutions:
            print(" *", ADVICE[s])
    else:
        print(" No rule matched. Please consult a technician.")
