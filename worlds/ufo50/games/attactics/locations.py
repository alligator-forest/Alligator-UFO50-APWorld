from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import Region, Location, Item, ItemClassification
from worlds.generic.Rules import add_rule

from ...constants import get_game_base_id

if TYPE_CHECKING:
    from ... import UFO50World


class LocationInfo(NamedTuple):
    id_offset: int
    region_name: str


location_table: dict[str, LocationInfo] = {

    # All Campaign Levels
    "Campaign - First Encounter": LocationInfo(1, "Campaign Mode"),
    "Campaign - Arrow Defense": LocationInfo(2, "Campaign Mode"),
    "Campaign - Attrition": LocationInfo(3, "Campaign Mode"),
    "Campaign - Under Fire": LocationInfo(4, "Campaign Mode"),
    "Campaign - Here They Come": LocationInfo(5, "Campaign Mode"),
    "Campaign - Escalation": LocationInfo(6, "Campaign Mode"),
    "Campaign - Protect Yourself": LocationInfo(7, "Campaign Mode"),
    "Campaign - What's the Point?": LocationInfo(8, "Campaign Mode"),
    "Campaign - Porcupine Style": LocationInfo(9, "Campaign Mode"),
    "Campaign - So It Goes": LocationInfo(10, "Campaign Mode"),
    "Campaign - Knives Out": LocationInfo(11, "Campaign Mode"),
    "Campaign - Poke and Dagger": LocationInfo(12, "Campaign Mode"),
    "Campaign - Stem The Tide": LocationInfo(13, "Campaign Mode"),
    "Campaign - Ready Or Not": LocationInfo(14, "Campaign Mode"),
    "Campaign - Stand Back": LocationInfo(15, "Campaign Mode"),
    "Campaign - Blast Damage": LocationInfo(16, "Campaign Mode"),
    "Campaign - Guerrilla Warfare": LocationInfo(17, "Campaign Mode"),
    "Campaign - Rally The Troops": LocationInfo(18, "Campaign Mode"),
    "Campaign - Traffic Jam": LocationInfo(19, "Campaign Mode"),
    "Campaign - Acts of Heroism": LocationInfo(20, "Campaign Mode"),
    "Campaign - Back To Basics": LocationInfo(21, "Campaign Mode"),
    "Campaign - Barreling Ahead": LocationInfo(22, "Campaign Mode"),
    "Campaign - War Is Bad": LocationInfo(23, "Campaign Mode"),
    "Campaign - The Final Battle": LocationInfo(24, "Campaign Mode"),

    # All Ranked Mode Ranks
    "Ranked - First Class" : LocationInfo(31, "Ranked Early"),
    "Ranked - Corporal" : LocationInfo(32, "Ranked Early"),
    "Ranked - Sergeant" : LocationInfo(33, "Ranked Early"),
    "Ranked - Lieutenant" : LocationInfo(34, "Ranked Early"),
    "Ranked - Captain" : LocationInfo(35, "Ranked Mid"),
    "Ranked - Major" : LocationInfo(36, "Ranked Mid"),
    "Ranked - Colonel" : LocationInfo(37, "Ranked Mid"),
    "Ranked - General" : LocationInfo(38, "Ranked Mid"),
    "Ranked - Lord" : LocationInfo(39, "Ranked Mid"),
    "Ranked - Baron" : LocationInfo(40, "Ranked Late"),
    "Ranked - Viscount" : LocationInfo(41, "Ranked Late"),
    "Ranked - Earl" : LocationInfo(42, "Ranked Late"),
    "Ranked - Marques" : LocationInfo(43, "Ranked Late"),
    "Ranked - Duke" : LocationInfo(44, "Ranked Late"),
    "Ranked - Prince" : LocationInfo(45, "Ranked Late"),
    "Ranked - Monarch" : LocationInfo(46, "Ranked Late"),
    "Ranked - Emperor" : LocationInfo(47, "Ranked Late"),
    "Ranked - Demigod" : LocationInfo(48, "Ranked Late"),
    "Ranked - God" : LocationInfo(49, "Ranked Late"),

    # All Survival Mode Ranks
    "Survival - 25 Turns" : LocationInfo(50, "Survival Early"),
    "Survival - 50 Turns" : LocationInfo(51, "Survival Early"),
    "Survival - 75 Turns" : LocationInfo(52, "Survival Mid"),
    "Survival - 100 Turns" : LocationInfo(53, "Survival Mid"),
    "Survival - 125 Turns" : LocationInfo(54, "Survival Late"),
    "Survival - 150 Turns" : LocationInfo(55, "Survival Late"),

    # For the sake of simplicity we are assuming beating a level without having all the required units is 'out of logic' since it is harder than the vanilla game.
    "Garden": LocationInfo(997, "Campaign Mode"), # You can beat 12 levels with just Grunt, Archer, Shield, Spear, and Cavalry. This is the lowest amount of units you can beat 12 levels with assuming the rule above.
    "Gold": LocationInfo(998, "Campaign Mode"), # If Level 24 is in-logic, then the rest must also be since Level 24 includes every unit in the game.
    "Cherry": LocationInfo(999, "Campaign Mode")
}


# this is for filling out location_name_to_id, it should be static regardless of yaml options
def get_locations() -> dict[str, int]:
    return {f"Attactics - {name}": data.id_offset + get_game_base_id("Attactics") for name, data in location_table.items()}


# this should return the location groups for this game, independent of yaml options
# you should include a group that contains all location for this game that is called the same thing as the game
def get_location_groups() -> dict[str, set[str]]:
    location_groups: dict[str, set[str]] = {"Attactics": {f"Attactics - {loc_name}" for loc_name in location_table.keys()}}
    return location_groups


# this is not a required function, but a recommended one -- the world class does not call this function
def create_locations(world: "UFO50World", regions: dict[str, Region]) -> None:
    for loc_name, loc_data in location_table.items():
        if loc_name == "Cherry" and "Attactics" not in world.options.cherry_allowed_games:
            break

        if loc_name in ["Gold", "Cherry"] and "Attactics" in world.goal_games:
            if (loc_name == "Gold" and "Attactics" not in world.options.cherry_allowed_games) or loc_name == "Cherry":
                loc = Location(world.player, f"Attactics - {loc_name}", None, regions[loc_data.region_name])
                loc.place_locked_item(Item("Completed Attactics", ItemClassification.progression, None, world.player))
                add_rule(world.get_location("Completed All Games"), lambda state: state.has("Completed Attactics", world.player))
                regions[loc_data.region_name].locations.append(loc)
                break
        if not world.options.attactics_survival_mode and "Survival" in loc_name:
            continue

        loc = Location(world.player, f"Attactics - {loc_name}", get_game_base_id("Attactics") + loc_data.id_offset,
                       regions[loc_data.region_name])
        regions[loc_data.region_name].locations.append(loc)
