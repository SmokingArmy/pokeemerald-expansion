# Multiverse — Chapter 1 review build

Base: 8a47d478, preserving all existing maps, opening, artwork and ship travel.

Flow: obtain the Nexus Device at Nebulane HQ, return to Evermere Lakeside, complete the existing rift encounter; interact with the Dresco Gym entrance. Defeat both trainers and Kellan, receive the Alloy Badge and Steel Wing TM, then interact with the north wall's anchor. Speak to the professor at HQ; return to the lake and interact with the rift. Enter the pocket, calm the Murklume, interact with Nexspark, activate the stabilizer and return home. Speak to the professor after closure to optionally recruit Nexspark (level 10). A full party can send it to the PC; if there is no room the gift remains available.

Debug: R + START (overworld); SELECT (battle); SELECT (Pokémon summary).
Warp targets (group 0): Dresco Gym map 73, Evermere Rift Pocket map 74; warp 0 uses the explicit safe landing. Debug warps bypass story access and are intended only for disposable test saves.

Static QA: `python tools/multiverse_qa/chapter1_check.py`.
Test in Delta with an ordinary in-game save, not an old emulator state. Verify pre/post Nexus menus, existing ship flight, rift scene, closed/open gym, both trainer victories, leader victory and repeat talks, full bag TM retry, anchor, professor calibration, pocket entry/exit, battle retreat/defeat/retry, Nexspark encounter/gift, closure and safe Evermere after save/reload. The south road remains reserved for Chapter 2; no later maps or villain reveal are added here.

Review choices: Kellan, Jett and Rhea, badge name Alloy, Steel Wing TM, and level 10 optional Nexspark are provisional. The existing first badge system and badge art are retained. New map layouts use only the project’s existing authored tileset. The actual ROM was built with GNU Arm 14.3.Rel1, which is separate from the earlier laptop build environment.
