from typing import TYPE_CHECKING

from BaseClasses import Region, CollectionState
from worlds.generic.Rules import set_rule
from ...constants import get_game_base_id

if TYPE_CHECKING:
    from ... import UFO50World

def create_rules(world: "UFO50World", regions: dict[str, Region]) -> None:

    # Note: x1 Grunt is given to you by default. 1 Progressive Grunt is in the world as an upgrade for enabling promotion
    archer = "Attactics - Progressive Archer"
    shield = "Attactics - Progressive Shieldman"
    cavalry = "Attactics - Progressive Cavalry"
    spear = "Attactics - Progressive Spearman"
    assassin = "Attactics - Progressive Assassin"
    sapper = "Attactics - Progressive Sapper"
    hero = "Attactics - Hero Spawning"

    ranked = "Attactics - Ranked Mode Access"
    survival = "Attactics - Survival Mode Access"

    player = world.player

    # Grunt is assumed by default because you start with it
    level_units = [
        [],
        [archer],
        [archer],
        [shield],
        [archer, cavalry], 
        [archer, cavalry], 
        [archer, cavalry, shield],
        [archer, cavalry, spear],
        [shield, spear],
        [archer, cavalry, shield, spear],
        [archer, assassin, cavalry, spear],
        [assassin, spear],
        [archer, assassin, cavalry, shield, spear],
        [archer, assassin, cavalry, shield, spear],
        [archer, cavalry, shield, spear],
        [cavalry, sapper, shield, spear],
        [assassin, cavalry, sapper],
        [archer, assassin, cavalry, sapper, shield, spear],
        [archer, assassin, cavalry, sapper, shield, spear],
        [archer, assassin, hero, shield],
        [],
        [archer, sapper],
        [archer, assassin, cavalry, sapper, shield, spear],
        [archer, assassin, cavalry, hero, sapper, shield, spear],
        ]

    # Different screens
    regions["Menu"].connect(regions["Campaign Mode"])
    regions["Menu"].connect(regions["Ranked Mode"], rule=lambda state: state.has(ranked, player))
    regions["Menu"].connect(regions["Survival Mode"], rule=lambda state: state.has(survival, player))

    # Different levels of the Campaign Mode
    for i in range(1,25):
        set_rule(world.get_location(world.location_id_to_name[i + get_game_base_id("Attactics")]), rule = lambda state : state.has_all(level_units[i-1], player))

    # Ranked Mode
    regions["Ranked Mode"].connect(regions["Ranked Early"], rule=lambda state: state.has_group("Attactics - Units", player, 4))
    regions["Ranked Early"].connect(regions["Ranked Mid"], rule=lambda state: state.has_group("Attactics - Units", player, 7))
    regions["Ranked Mid"].connect(regions["Ranked Late"], rule=lambda state: state.has_group("Attactics - Units", player, 12))

    # Survival Mode
    regions["Survival Mode"].connect(regions["Survival Early"], rule=lambda state:  state.has_group("Attactics - Units", player, 4))
    regions["Survival Early"].connect(regions["Survival Mid"], rule=lambda state: state.has_group("Attactics - Units", player, 7))
    regions["Survival Mid"].connect(regions["Survival Late"], rule=lambda state: state.has_group("Attactics - Units", player, 12))

    set_rule(world.get_location("Attactics - Garden"), rule=lambda state: state.can_reach_location("Attactics - Campaign - So It Goes", player))

    set_rule(world.get_location("Attactics - Gold"),
             rule=lambda state: state.can_reach_location("Attactics - Campaign - The Final Battle", player))

    if "Attactics" in world.options.cherry_allowed_games:
        set_rule(world.get_location("Attactics - Cherry"),
                 rule=lambda state: state.can_reach_location("Attactics - Gold", player) and state.can_reach_location("Attactics - Ranked - Lord", player))
