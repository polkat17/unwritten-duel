# Painted art: plan, recipes, progress
The owner chose painted dark fantasy (21 Dec 2026, "Yes") over pixel art, after seeing a mock-up. Generator: Hugging Face Space
`mcp-tools/Z-Image-Turbo` (tool `gr1_z_image_turbo_generate`, on the owner's connector named "Huggingface MCP"; the ready-made
"Hugging Face" connector refuses to run it). Free quota: about 8 pictures a day. Never use paid credits without the owner's yes.
Results are saved to a file named in the tool result; copy it here. Seeds are fixed so a picture can be repeated.

## Rules
- Stage 1 is wired since 24 Dec (game copies: art/dark/h, m, f). Wire a later stage only when its whole set is complete, so painted and pixel art never stand side by side.
- Files: halls 1248x832 `art/dark/paint/halls/<theme>.webp`; mages 864x1152 on flat grey `mages/<id>.webp` (cut the background out when
  wiring; mages lose none of their glow); cards 1152x864 `cards/<card id>.webp`, shown cropped to the card. Convert for the game to webp near
  the size shown (halls about 860 px wide, mages 600 px high, cards 360 px wide), keeping these masters.
- Player faces right, rivals face left. Reject pictures with a painted frame, border, writing, extra people or bad hands (or crop a border off).
- Wiring the arena: halls and mages need a sharp layer (canvas at about 3x or a second canvas), effects then redone as smooth light, smoke
  and sparks. Mages are single paintings: breathing, robe sway, staff glow, lunge, recoil and fall are done in code. No camera or screen shake.

## Prompt frames
HALL: "Wide video game background, dark gothic fantasy oil painting. <PLACE>. Flat empty stone duelling floor across the lower quarter, seen
straight from the side, no people. <PALETTE>, intricate detail, visible painterly brushwork, atmospheric depth. No text, no border."
MAGE: "Full body video game character art, dark gothic fantasy oil painting. <FIGURE>, seen in side profile, facing left. The whole figure
visible with empty margin around it, centred, isolated on a plain flat light grey studio background, no floor, no scenery. Cold silver rim
light, intricate detail, visible painterly brushwork."
CARD: "Fantasy card illustration, dark gothic oil painting. <SUBJECT>. One clear subject, <PALETTE>, visible painterly brushwork. No text, no
border, no frame."

## Stage 1: halls and mages
- [x] halls drowned (seed 11), forge (12), court (13)
- [x] thornwood (14): haunted thornwood swallowing a ruined gothic chapel, gigantic twisted black trees, thorn vines round broken arches, hanging
      cages, sickly green mist, huge pale moon behind branches; black, dark moss green, cold silver
- [x] sky (15): ruined cathedral terrace high above a sea of moonlit clouds, slender spires, colossal white moon, broken stone angels, torn
      banners; black, midnight blue, silver, faint gold light
- [x] void (16): tower top in a black void under a total eclipse with a thin violet corona, floating arches and obsidian shards, stars, violet dust
- [x] page (17): a world of old torn parchment, a ghostly cathedral in dripping black ink, huge black ink sun; ash grey, bone, black
- [x] mages you (21), hemlock (22)
- [x] varn (23): cold sea-witch in a deep blue hooded gown like falling water, silver fish-bone crown, raised pale hand, blue light
- [x] brakk (24): huge scarred forge-duellist, blackened iron and crimson leather, glowing cracked gauntlet, ember light
- [x] moth (25): gaunt nun in violet and black, tattered moth-wing cloak, wide veil, a hollow iron lantern with pale flame
- [x] kesh (26): ash oracle in charcoal rags, blindfolded, hair of smoke, ember eyes behind the cloth, burning orange hands
- [x] vane (27): tarnished silver saint, feathered wings of torn white cloth, broken halo, wind-blown pale robes, slender lance
- [x] unwritten (28): faceless tall figure in bone-white robes of blank torn pages, empty hood; unwritten2 (29): the same figure soaked in
      dripping black ink, white void for a face
- [x] new rivals for C4: grenna (41), kell (42), crane (43): cut out, with faces and MAGE anchors, not yet in RIVALS
- [x] altar (51): props/altar, the Moonlit Altar
- [x] kennel (44): Grenna's hall, moonlit ruined kennel yard with cages, chains and antlers
- [x] clock (45): Kell's hall; the painted hands were taken off the dial in the game copy, the game draws its own at 8:56
- [x] chapel (46): Crane's hall
Stage 1 is complete (25 Dec).
Game copies: mages are cut with rembg (isnet-general-use; pip install rembg onnxruntime), grey un-mixed from soft edges, cropped at the feet line, x0.44; faces 380 px
around the face to 300x300; halls cropped to 1.44:1 at 1008x700, webp q80. All of it is tools/cut.py: `python3 tools/cut.py <mage id>` (add the face centre there).
## Stage 2: the cards
Since 25 Dec every card has a repainted scene (tools/cards.py: the owner's pixel scene, enlarged by an open upscaler and set in our halls), so nothing on a card is pixel art and
masters may go in ONE AT A TIME. Paint with the CARD frame, save the master as cards/<card id>.webp, run `python3 tools/cards.py masters <school>`, look at the card, commit both files.
Names, schools and effects are in CARDS in index.html; seed 100 + position in CARDS. Paint the rare cards and Words first, then the starters' cards, then the rest.
- [x] tidal (31), fireball (32), lance (33); 25 Dec: sunfall (105), boiling (114), zero (123), wrath (132), forest (141), skysplit (150): 9 in the game, 123 to go
- Next, the other Words: judgedawn (159, a colossal pillar of pale gold light through the broken dome of a black cathedral), unmaking (170), exsang (183), colossus (195),
  heavens (207), collapse (219), hour (231); then the rare cards. If a picture comes with a white margin, crop it off.
PAINT THE CREATURES BEFORE MORE CARDS (25 Dec): beside the painted mages the 21 beasts are what looks weakest now. One side view on flat grey each, facing right, like the
mages; cut out with tools/cut.py, then breathing, lunge, recoil and fall in code (drawCreatures, as drawPaint does for mages). Start with ember_hound, wisp, drake, root_golem, skeleton.
## Stage 3: effects, close-up faces, creatures (icons, emblems and frames are done: vectors, tools/ui.py). `tools/cards.py creatures` and `fx` repaint the owner's sheets without quota.
