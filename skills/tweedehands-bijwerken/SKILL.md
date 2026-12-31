---
name: tweedehands-bijwerken
description: 'Use when the user wants their existing second-hand ads looked after: "loop Marktplaats na", "repost", "plaats opnieuw", "verleng", "verlaag de prijs", "waarom verkoopt dit niet", "het is verkocht". Covers reviewing the live ads, open bids and chats, then edit, extend, repost or remove. For an item that has no ad yet, use tweedehands-verkopen.'
---

# Bestaande advertenties bijwerken

The ads are already online; you review them and give each one the lightest action that helps. Work in
the user's real Chrome (`mcp__claude-in-chrome__*`), in Dutch, without em dashes. Load
`tweedehands-verkopen` too: price research, the ad form, the form check, Tweakers and the "Never"
rules live there and apply here.

## 1. Review every ad

Open `https://www.marktplaats.nl/my-account/sell/index.html` and read per ad: title, price, end date,
views and position in the search results. Open `/seller/view/<ad id>` for the start date, saves and
bids, and `/messages` for the chats about it. Opening a chat marks it as read: name the unread ones
you opened.

Records live in `~/tweedehands-advertenties/` on the user's own computer: `advertenties.md` with a row per
ad, and a folder with photos per item. Read it for the Tweakers twin and what was done before. No such
folder yet: make it in step 7.

Done when every active ad has a row with: days online, views, position, highest bid, live chat.

A **live lead** is an open bid, a payment request, a counter-offer or a buyer waiting for an answer.

## 2. Pick one action per ad

Take the first row that fits:

| Situation | Action |
|---|---|
| Sold | **Remove** here and on Tweakers |
| Live lead | **Settle the lead first**: show the user the bid, the age and the last message |
| Online under two weeks | **Leave** |
| Seen often, no serious bid | **Edit**: lower price, or answer in the text what buyers keep asking |
| Hardly seen, or beyond page 10 after two weeks | **Repost** |
| Ends within a week, otherwise fine | **Extend** |

What each action costs:

- **Edit** keeps the views, saves and bids. Position after an edit: not tested yet.
- **Extend** is free and leaves the ad at the same position. Marktplaats then offers a paid spot on
  top: close that window. "Sneller verkopen" and "Bel omhoog" in the overview are paid too.
- **Repost** is free and gives a fresh start, but deleting the old ad is permanent: views, saves and
  bids are gone.

## 3. Show the plan, then wait

One table with all ads (ad, days online, views, action, reason), then the full draft of every edit and
repost, also when the text stays the same. For a repost say what gets lost. For a live lead offer:
accept the bid themselves, send the buyer a message (show the text), or repost anyway.

Change nothing before the user's OK. That OK covers the ads and drafts shown, nothing else.

## 4. Repost

Per ad, in this order, so the item is offline for seconds only:

1. **Record the old ad.** Keep the text of `/seller/view/<id>`: title, text, category, price, lowest
   bid, delivery and every feature under "Kenmerken".
2. **Get the photos** from `~/tweedehands-advertenties/<item>/`. Missing: run
   `python scripts/recover_photos.py "<part of the ad title>" <output folder>` from this skill's
   folder. It takes the photos out of old Claude Code chats on this computer. View each one, because one chat can hold photos of
   several items. Still missing: ask the user.
3. **Fill the new form** in a second tab and run the form check. Go on only when `problems` is empty
   and title, text, price, features and `checked` match the draft.
4. **Look at the leads once more.** A new bid or message since their OK: stop and ask.
5. **Delete the old ad**: on `/seller/view/<id>` wait until the page has loaded, "Verwijder", then
   "Niet verkocht via Marktplaats". Take a screenshot that shows it is gone.
6. **Place the new ad** right away. If placing fails, keep the filled form open and tell the user the
   item is offline.

## 5. Edit, extend, remove

- **Edit:** open `/plaats/<ad id>/edit`, change it, run the form check, "Opslaan". This form
  has no ad type, so `Gratis not chosen` and `total is not € 0,00` are normal here; any other problem
  counts.
- **Extend:** "Verlengen" in the overview, close the paid offer, read the new end date.
- **Remove:** as in repost step 5, with the choice that fits how it was sold.

## 6. Check on the live page

Load `/seller/view/<new id>` and compare it line by line with the old ad or the draft: title, text,
price, lowest bid, delivery, number of photos, every feature. Only the live page counts: the edit form
can show a feature as ticked that was never saved. Missing something: open the edit form, "Opslaan",
load the live page again.

Position settles after about ten minutes, so report it as a first reading.

## 7. Record and report

- Update `advertenties.md`: ad id, date placed, price, Tweakers link, what was done. Keep the photos
  in the item's folder. The folder is local only and holds no names or messages of buyers.
- Tell the user per ad what happened with the link, which leads are open, and which Tweakers ads need the
  same change.
- Tell a buyer a bid has lapsed only after you saw that in the chat. An old bid can keep its
  "Accepteren" button after the ad is deleted.
