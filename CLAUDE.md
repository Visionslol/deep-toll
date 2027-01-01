# Deep Toll

A mobile boss-duel game for the browser. A diver in a brass helmet parries giant sea beasts, one at a time.
This repo is public, so this file has no spoilers. Never add boss names, surprises, story or plans for future bosses here, or to commit messages.

## Working with the owner
- The owner has no coding experience and mostly plays on a phone. Keep replies short and plain, with no jargon.
- For an open design question, offer 3 different ideas first and wait for a pick. When the request is already concrete, build it.
- A quick sketch in the game's own art style, before building something big, saves a lot of time.
- Update the private test version first. Change the public page or the website only after the owner says yes to that update.

- Every push to main puts the website live and costs 15 of the 300 free Netlify credits a month. The owner wants act updates only: push once a whole act is finished and they say yes, not for single fixes. Batch changes: one push for many fixes, never a push for notes alone, and check everything before pushing.

## Design rules
- Every boss teaches a new mechanic, and should feel alive, desperate and different from the others.
- Frightening beats silly. Avoid cliches.
- Every attack must be readable before it lands. Hard is fine, unfair is not.
- Items should be interesting, not overpowered.
- Losing should never send a player back through bosses they already beat just to retry one.
- Keep the current art style: thick ink outlines, flat colors, deep teal water.

## Where things are
- `game/index.html` is the whole game: one file, no libraries, drawn on a canvas, with sound made in code.
- `site/` is the website, including a copy of the game. Netlify publishes this folder on every push to `main`.
- When the game changes, update both `game/index.html` and the copy in `site/`, or they drift apart.

## Things that bite
- The world is 400 units wide. The floor is y = 0 and up is negative.
- Progress is saved in the browser. Do not rename the saved keys (they start with `toll-`), or players lose their progress.
- Search for a name before adding it. Everything shares one scope, and clashes have caused bugs.
- Anything a boss hides or moves on screen must be restored when the fight ends, including when the player dies or quits.
- Respect the reduced motion setting.
- The website build turns on optional playtest reports (`PTON`), sent to a Netlify form defined in `site/__forms.html`. They must stay off until the player says yes, and the privacy page must match what is sent.
- A spare copy of each save is kept under `dt-backup-*`. Never write to it anywhere else.

## Before every update
1. Check that the script parses (`node --check` on the contents of the script tag).
2. Play it at phone size (390 x 780), in both looks, with no errors in the console.
3. Win, lose and quit a fight, then start another one.
4. Look at screenshots of anything visual that changed.
