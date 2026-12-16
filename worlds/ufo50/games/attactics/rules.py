from typing import TYPE_CHECKING

from BaseClasses import Region, CollectionState
from worlds.generic.Rules import set_rule
from ...constants import get_game_base_id
from .locations import location_table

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

    # Ranked Mode
    regions["Menu"].connect(regions["Ranked Mode"], rule=lambda state: state.has(ranked, player))
    regions["Ranked Mode"].connect(regions["Ranked Early"], rule=lambda state: state.has_group("Attactics - Units", player, 4))
    regions["Ranked Early"].connect(regions["Ranked Mid"], rule=lambda state: state.has_group("Attactics - Units", player, 7))
    regions["Ranked Mid"].connect(regions["Ranked Late"], rule=lambda state: state.has_group("Attactics - Units", player, 12))

    # Survival Mode
    if world.options.attactics_survival_mode:
        regions["Menu"].connect(regions["Survival Mode"], rule=lambda state: state.has(survival, player))
        regions["Survival Mode"].connect(regions["Survival Early"], rule=lambda state: state.has_group("Attactics - Units", player, 4))
        regions["Survival Early"].connect(regions["Survival Mid"], rule=lambda state: state.has_group("Attactics - Units", player, 7))
        regions["Survival Mid"].connect(regions["Survival Late"], rule=lambda state: state.has_group("Attactics - Units", player, 12))

    # Campaign Mode
    regions["Menu"].connect(regions["Campaign Mode"])
    set_rule(world.get_location("Attactics - Campaign - Arrow Defense"), rule=lambda state: state.has(archer, player))
    set_rule(world.get_location("Attactics - Campaign - Attrition"), rule=lambda state: state.has(archer, player))
    set_rule(world.get_location("Attactics - Campaign - Under Fire"), rule=lambda state: state.has(shield, player))
    set_rule(world.get_location("Attactics - Campaign - Here They Come"), rule=lambda state: state.has_all((cavalry, archer), player))
    set_rule(world.get_location("Attactics - Campaign - Escalation"), rule=lambda state: state.has_all((archer, cavalry), player))
    set_rule(world.get_location("Attactics - Campaign - Protect Yourself"), rule=lambda state: state.has_all((archer, cavalry, shield), player))
    set_rule(world.get_location("Attactics - Campaign - What's the Point?"), rule=lambda state: state.has_all((archer, cavalry, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Porcupine Style"), rule=lambda state: state.has_all((shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - So It Goes"), rule=lambda state: state.has_all((archer, cavalry, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Knives Out"), rule=lambda state: state.has_all((archer, assassin, cavalry, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Poke and Dagger"), rule=lambda state: state.has_all((assassin, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Stem The Tide"), rule=lambda state: state.has_all((archer, assassin, cavalry, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Ready Or Not"), rule=lambda state: state.has_all((archer, assassin, cavalry, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Stand Back"), rule=lambda state: state.has_all((archer, cavalry, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Blast Damage"), rule=lambda state: state.has_all((cavalry, sapper, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Guerrilla Warfare"), rule=lambda state: state.has_all((assassin, cavalry, sapper), player))
    set_rule(world.get_location("Attactics - Campaign - Rally The Troops"), rule=lambda state: state.has_all((archer, assassin, cavalry, sapper, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Traffic Jam"), rule=lambda state: state.has_all((archer, assassin, cavalry, sapper, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - Acts of Heroism"), rule=lambda state: state.has_all((archer, assassin, hero, shield), player))
    set_rule(world.get_location("Attactics - Campaign - Barreling Ahead"), rule=lambda state: state.has_all((archer, sapper), player))
    set_rule(world.get_location("Attactics - Campaign - War Is Bad"), rule=lambda state: state.has_all((archer, assassin, cavalry, sapper, shield, spear), player))
    set_rule(world.get_location("Attactics - Campaign - The Final Battle"), rule=lambda state: state.has_all((archer, assassin, cavalry, hero, sapper, shield, spear), player))


    # Meta
    set_rule(world.get_location("Attactics - Garden"), rule=lambda state: state.can_reach_location("Attactics - Campaign - So It Goes", player))
    set_rule(world.get_location("Attactics - Gold"),
             rule=lambda state: state.can_reach_location("Attactics - Campaign - The Final Battle", player))
    if "Attactics" in world.options.cherry_allowed_games:
        set_rule(world.get_location("Attactics - Cherry"),
                 rule=lambda state: state.can_reach_location("Attactics - Campaign - The Final Battle", player) and state.can_reach_location("Attactics - Ranked - Lord", player))
