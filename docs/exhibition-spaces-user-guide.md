---
category: User Guide
title: Exhibition spaces - front-of-house space allocation
---

# Exhibition spaces - front-of-house space allocation

Where the **Strongrooms** module manages back-of-house storage, **Exhibition spaces** manages your front-of-house: galleries, halls, display cases, plinths, vitrines. It tracks how much physical or wall space each room has, what's currently on display, and warns you before you over-commit a space.

## What's different from Strongrooms?

| | Strongrooms | Exhibition spaces |
|---|---|---|
| Audience | Back-of-house storage (curators, registrars) | Front-of-house display (curators, exhibition designers) |
| What's placed | Physical objects (boxes, crates, archival storage units) | Information objects - artworks, artefacts, the records that have an `informationobject` page |
| Time-boundedness | Open-ended (object lives in the strongroom until moved) | **Date-bounded** (an exhibit is in a gallery from Jun 1 to Aug 31) |
| Capacity model | Boxes, shelves, linear metres, cubic metres | Linear wall metres, display cases, plinths, square metres |
| Capacity validation | Total used vs total capacity | Total used **during the requested date range** vs capacity |
| Extra metadata | Location description, notes | Building, floor, lighting lux target (optional) |

## Adding an exhibition space

1. Go to **AHG Plugins → Exhibition spaces** (or the `/exhibition-space/browse` URL).
2. Click **Add exhibition space**.
3. Fill in:
   - **Name** (required) - e.g. *"Gallery 3 - Modern Wing"*
   - **Type** - Gallery / Hall / Display case / Plinth / Vitrine
   - **Building** + **Floor** (optional but useful for large institutions)
   - **Capacity** + **Unit** - leave blank if you don't want capacity enforcement; otherwise pick a unit (linear wall metres, display cases, plinths, square metres) and enter the number
   - **Lighting target (lux)** - optional, captures the target light level for conservation purposes
   - **Notes**
4. Save. You'll land on the space's detail page where you can start adding placements.

## Placing an information object in a space

From the exhibition space's detail page:

1. Scroll to the **Add a placement** form at the bottom.
2. Enter the **Information object ID** - the numeric id of the record (e.g. `1234`). Tip: the id appears in the URL when you view an information object.
3. **Units used** - how much of the space's capacity this placement consumes. For a wall-mounted painting needing 2.5 linear metres, enter `2.5`. For a sculpture on its own plinth, enter `1` (one plinth).
4. **Starts** + **Ends** - the date range the object will be on display. Leave both blank for an open-ended placement (rare but supported).
5. **Notes** - optional remarks about the placement.
6. Click **Place**.

## Capacity is date-aware

This is the most important difference from strongrooms. Two placements only **conflict** if their date ranges overlap.

Example: Gallery 3 has a 10 linear-metre wall.

- **Placement A** - Painting X, uses 8 m, Jun 1 - Aug 31. ✓
- **Placement B** - Painting Y, uses 9 m, Sep 1 - Nov 30. ✓ (No overlap. Even though 8+9=17 exceeds 10, they're not in the gallery at the same time.)
- **Placement C** - Sculpture Z, uses 5 m, Jul 15 - Sep 30. ✗ **Rejected** - between Jul 15 and Aug 31, this would put 8+5=13 m on a 10 m wall.

When a placement is rejected for over-capacity, the system tells you the date range and the amount of overflow, so you can shrink the placement, shift its dates, or pick a different space.

## Removing a placement

From the space's detail page, each placement row has a delete button (visible to logged-in users). Removing a placement frees up the capacity immediately for that date range.

## Browsing your spaces

The browse page (`/exhibition-space/browse`) shows every space with:

- **Current utilisation** - a progress bar showing what fraction of capacity is in use **today** (not for any other date - for that, open the specific space)
- **Current placements** - how many information objects are currently on display in this space

The progress bar turns amber at 70% and red at 90% of capacity, so you can spot pressure at a glance.

## Deleting an exhibition space

You can delete an empty space (no placements). A space with placements is blocked - remove the placements first. This is a safety check, not a deletion of placement history per se; you can always delete the placements then the space.

## What this doesn't (yet) do

- **No floor-plan map** - placements are listed in a table, not pinned to a visual floor plan. (That's a future enhancement.)
- **No best-fit allocator** - the system tells you when a placement won't fit, but doesn't suggest alternatives.
- **No automatic placement from an exhibition** - if you have a curated exhibition with an object list, the placements still need to be entered here individually. Future work.

## Quick links

- **Browse all spaces** - `/exhibition-space/browse`
- **Add a space** - `/exhibition-space/add` (requires login)
- **Strongrooms** (sibling module for back-of-house storage) - `/strongroom/browse`

## Floor plan, analytics and conservation forecast

The page of an exhibition space has three more buttons after Walkthrough. **Floor plan** opens the floor plan builder, for editors and administrators. Objects you move on the floor plan are saved as you go. Switch to **Wall** view to arrange the objects hung on one wall: drag them into place, and searching for an object there hangs it on the wall shown. Their positions are saved too and used in the 3D walkthrough. **Analytics** and **Conservation forecast** open the space's visitor figures and its conservation outlook; each of those pages also links to the other.

## Live conditions in the builder

The builder (Floor plan) has a **Live conditions** panel. For each room of the building it shows the latest light, temperature, humidity and visitor readings, whether they are within conservation targets (light against the room's lux target, temperature 16-24C, humidity 40-60%), and the objects placed in that room. When a room is outside its targets, its objects are listed in red as at risk.

Readings come from your sensors through the sensor link on the Analytics page. Before sensors are connected, **Simulate live data** adds one set of demonstration readings for every room, so you can see this panel and the Live overlay in the walkthrough. The demonstration readings are stored with the real ones and appear in Analytics and the conservation forecast, so use it on a practice space, not one whose figures you report.

## Guided tours with recorded narration

In the builder, **Guided tour (audio)** authors the tours that the walkthrough's tour button plays. A building can have several named tours: pick one, or press **New tour** and name it.

1. Add stops in visiting order: choose a placed object under **Add stop** and press **Add**, or press **Pick on plan** and click objects on the floor plan (the route is drawn on the plan). Use the arrows to reorder and the cross to remove a stop.
2. For each stop, type the **Narration / transcript** and the seconds to stay. Without a clip the browser voice reads the narration.
3. To use a recording instead, choose a **Narration clip** for the stop: MP3, M4A, OGG, WAV or AAC, up to 25 MB (your server's upload limit may be lower). You can play it back in the builder. A stop with a clip must have its transcript: the walkthrough shows it in the tour banner (the captions button shows or hides it) and announces it to screen readers.
4. Press **Save tours**. Only objects placed in the building can be stops.

Only editors and administrators can change tours or upload clips. Clips are stored with the exhibition plan images as plain web files: like those images, anyone who has a clip's address can play it, so do not record anything confidential.

## In the 3D walkthrough

The walkthrough is for signed-in users, like the rest of exhibition spaces.

**People.** The people button (and the "here now" pill at the top) shows who else is walking through the same building right now, as figures in the room. Type a name so others know who you are. Editors and administrators can **Start guided tour** there and type a message for the group; everyone else then gets **Follow the docent**, which walks them behind the tour leader and opens whatever object the leader opens. Only a random code for your browser is kept, never your account, and it is dropped two minutes after you leave.

**Wall notes.** The spray-can button lets a signed-in user write a short note on a wall (up to 160 characters). Notes stay for later visitors. Click a note in spray-can mode to delete it: you can delete your own notes, and editors and administrators can delete any.

**Related objects.** When you open an object, objects in the same building whose titles share words with it are listed under it; click one to walk to it.

**Talk and Ask.** Hold T and click an object to hear its description read aloud. Hold G (or ask a question in the Ask panel) to get an answer from the site's AI service, based only on that object's catalogue record. AI answers are only given between 06:00 and 18:00 (South African time), only for published records placed in an exhibition, and never for a record excluded from AI. Answers are kept, so the same question is answered at once next time. Each visitor can ask about 40 AI questions an hour.

**Voice.** Narration uses the AI service's natural voice when it is available, and the browser's own voice otherwise.

Object views are counted for the space's visitor figures (anonymously).

