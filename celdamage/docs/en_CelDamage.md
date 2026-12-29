# Cel Damage
[Setup Guide](../../../../worlds/celdamage/celdamage/docs/setup_en.md)

## What is Cel Damage?
Cel Damage is a fast-paced demolition derby type game. It is cel-shaded vehicular combat, in the style of a Saturday Morning Cartoon. All the characters allude to being on TV, and are goofy characterizations of common tropes. 
There are three game modes: 
Smack Attack, where you deal damage to other drivers, and the first to reach the goal number of "Smacks" wins.
Gate Relay, where you race back and forth between two gates, trying to be the quickest to reach the goal laps.
Flag Rally, where you are competing to grab 4 flags and run to the goal location.

These are all made more interesting by stage hazards, wacky items to kill, and characters that are goofy. Every time a vehicle is destroyed, the parts fly everywhere, and the character runs around sad.

## What does randomization do to this game?

This randomizes available levels, weapons, and characters. This means, each time you play this randomizer, you'll play with a different character (and therefore vehicle, turn speed, and friction), and a new set of weapons available to you.

## Items
There are twelve arenas, and each is playable in all three game modes.
## Arenas
|Desert | Jungle | Transylvania | Space |
|:---:|:---:|:---:|:---:|
| Wild Wooly West | Swamp Stomp | Monster Mosh | Babbling 5|
| Death Valley | Temple of Boom | Count's Castle | Lunarcy |
| Mesa Madness | Shmoe vs. The Volcano | Bohemian Rhapsody | Shooting Stars |

## Characters
Violet
B. T. Bruno
Sinder
Dominique Trix
Fowl Mouth
Flemming
Whack Angus
T. Wrecks
Count Earl
Brian the Brain

## Weapons
Mortar
Axe
Baseball Bat
Grenade
Boxing Gloves
Broadside Cannons
Gatling Gun
Chainsaw
Cluster Bombs
Dynamite Crossbow
Woodchipper
Vacuum
Freeze Ray
Hammer
Harpoon
Gatling Gun
Cleavers
Buzz Saw
Nuclear Mine
Personal Weapon
Portable Hole
Rocket Booster
Seeking Missile
Shrink Ray
Tommy Gun
Spring
Laser

## Progressive Reducers
These change the difficulty of the game. It isn't cut and dry that a lower amount means an easier time beating the levels. For this purpose, the client currently has commands for setting these within the range available
Progressive Smack Reducer: Reduces the number of smacks required to beat a Smack Attack Arena (/setsmacks)
Progressive Lap Reducer: Reduces the number of gate crosses required to beat a Gate Relay Arena (/setlaps)
Progressive AI Difficulty Reducer: Reduces the "AI Difficulty" setting. This reduces car speed and the AI difficulty (/setdifficulty)

## Filler Items
Currently not configurable, but present in generation.

Boom! Does nothing
Render Mode Swap swaps you between Plastic and Cartoon render modes. This basically does nothing for gameplay, neither good nor bad, unless you're really into your graphics.


## Difficulty
Difficulty settings make this about stamina.
If your lap count is higher than ~60 it can take a long time, and depending on the weapons you're given, the AI can easily beat you.
Anything over 100 laps can take ~30 minutes

If your smack count is higher than 2000, it can take a similar amount of time.

When the AI difficulty is at it's highest, everything is quick, and the AI do better than normal.
This isn't always a debuff for the player, because it can make the laps go quicker, and one can have an easier getting to the AI to deal smacks.

Reducers calculate the amount to reduce by based on the difference between starting and minimum, and the number of reducers. This means that fewer reducers and a further distance between the starting and minimum amounts will make reducers more valuable, while have more reducers and a closer distance between the starting and minimum amounts makes the reducers less valuable (but still helpful!).

Recommended settings are:
|---|Starting Smacks|Minimum Smacks|Smack Reducers|Starting Laps|Minimum Laps|Lap Reducers|
|---|---|---|---|---|---|---|
|Easy|500|75|30|35|5|10|
|Medium|750|100|25|45|5|20|
|Hard|1750|100|60|120|30|60|