from typing import NamedTuple, TYPE_CHECKING

from BaseClasses import Region

from .locations import create_locations
from .rules import create_rules

if TYPE_CHECKING:
    from ... import UFO50World


# not sure if we really need this yet, but making it in case we need it later since it's easy to remove
class RegionInfo(NamedTuple):
    rooms: list[str] = []  # rooms this region contains, for the purpose of the garden prize access rule


regions: list[str] = [
    "Menu",  # the non-existent start menu, every game needs a region named "Game Name - Menu"
    "Campaign Mode", # includes all campaign levels
    "Ranked Mode", # the ranked mode
    "Survival Mode", # the survival mode

    # Ranked Mode Regions
    "Ranked Early", # Ranks 0 - 50
    "Ranked Mid", # Ranks 60 - 100
    "Ranked Late", # Ranks 110 - 200

    # Survival Mode Regions
    "Survival Early",
    "Survival Mid",
    "Survival Late",

]


# this function is required, and its only argument can be the world class
# it must return the regions that it created
# it is recommended that you prepend each region name with the game it is from to avoid overlap
def create_regions_and_rules(world: "UFO50World") -> dict[str, Region]:
    attactics_regions: dict[str, Region] = {}
    for region_name in regions:
        if world.options.attactics_survival_mode and "Survival" in region_name:
            continue
        attactics_regions[region_name] = Region(f"Attactics - {region_name}", world.player, world.multiworld)

    create_locations(world, attactics_regions)
    create_rules(world, attactics_regions)

    return attactics_regions
