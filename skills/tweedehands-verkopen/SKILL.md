---
name: tweedehands-verkopen
description: 'Use when the user wants to sell second-hand items online ("zet dit op Marktplaats", "verkoop dit", "plaats op Tweakers", "wat is dit nog waard"), often with photos attached. Covers judging the item from photos, price research, timing, the draft, and placing ads on Marktplaats and Tweakers Vraag & Aanbod through Claude in Chrome. For an ad that is already online (repost, extend, change), use tweedehands-bijwerken.'
---

# Tweedehands verkopen (Marktplaats en Tweakers)

The user sends photos and a line of text; you turn that into ads that sell at the right price. Work
in the user's real Chrome through Claude in Chrome (`mcp__claude-in-chrome__*`), where they are signed in to
Marktplaats and Tweakers. Ads go out in Dutch, without em dashes.

## Order of work

1. **Read the photos.** Note brand, exact model and variant (labels on the bottom or back; a
   "3" and a "3S" can differ a lot in price), accessories, visible wear. The model drives the
   price research, so zoom on labels. A label that is still unreadable after one enlargement
   becomes the first question in step 2.
2. **Ask only what changes the price or the text**: what an unreadable label says (model number
   for tech, maximum weight or age for baby gear, size for clothes), defects, size, what comes
   with it, which of several things is meant. For a label, ask for a close-up photo or the text on
   it, and ask before you write the draft: once the draft has an OK button, the question gets
   skipped. One question at a time with your guess; skip what you can see.
3. **The goal:** highest price (wait longer) or sell fast (a bit lower). If the message already
   says it ("snel weg"), use that and do not ask. Else recommend one: cheap bulky stuff fast,
   valuable tech high.
4. **Price research** (below). Show the user the numbers you based it on.
5. **Timing check** (below). Say if waiting pays off, else say "nu verkopen is prima".
6. **Show the full draft per item:** title, text, price, "bieden vanaf", delivery, category, which
   photos. Place nothing before their OK on that draft. A price change they ask for needs no new OK
   for the rest.
7. **Place** on Marktplaats, and on Tweakers when they want it (recipes below).
8. **Check** the live ads and report: a table with item, price, delivery, link, plus anything
   they still have to do. Compare the live Marktplaats page with the draft, every feature included.
9. **Keep the photos and links** in `~/tweedehands-advertenties/`: photos in a folder per item, a row
   in `advertenties.md`. The skill `tweedehands-bijwerken` needs them later.

## Price research

Collect all three for tech; for non-tech items (garden, furniture, household) skip the Tweakers
rows and use the maker's shop or a big web shop for the new price:

| Source | How | Gives |
|---|---|---|
| New price | `https://tweakers.net/pricewatch/zoeken/?keyword=<model>`, else the maker's shop | Ceiling, and proof for the ad |
| Marktplaats asking prices | `https://www.marktplaats.nl/q/<search+words>/`, read with the snippet below (page text often comes back empty) | What others ask now |
| Tweakers V&A | `https://tweakers.net/aanbod/zoeken/?keyword=<model>` | Prices among tech buyers |

Read the Marktplaats results with this. It returns a list on purpose: `javascript_tool` cuts a
single text off at 1,000 characters, a list comes back whole.

```js
[...new Set([...document.querySelectorAll('li[class*="Listing"]')].map(li => {
  const all = s => [...li.querySelectorAll(s)].map(e => e.textContent.trim());
  return [/Bezoek website/.test(li.textContent) ? 'SHOP' : 'private',
    all('[class*="ListingTitle_"]')[0],
    all('[class*="ListingAttribute_"]').find(t => /^(Nieuw|Zo goed als nieuw|Gebruikt)$/.test(t)) || '?',
    all('[class*="ListingPrice_"]')[0]].join(' | ');
}))]
```

- `private` rows are what others ask. `Bieden` means no asking price.
- `SHOP` rows marked `Nieuw` are new prices. Shops also sell returned and used items there, so
  the other `SHOP` rows say nothing about the new price.

New price of a non-tech item: when it will sell for under about 50 euro, comparable `SHOP` rows
marked `Nieuw` are enough. Above that, or without such a row, open a web shop and read the real
price.

Marktplaats also shows a price hint ("Midden vraagprijs") in the ad form; use it as a check.

Rules of thumb for used items in good working order, as a share of today's new price:
- Tech still sold new (switches, docks, monitors): 30 to 40 percent; older generation or a
  real limitation (no 4K, old ports): the low end.
- Furniture, stands, arms: 40 to 55 percent, capped by what others ask.
- Garden, outdoor and household items: 25 to 40 percent; rust, stains or missing parts: the
  low end or below.
- Cables, adapters, small parts: 3 to 10 euro, or add them free to a bigger item. Parts that
  belong to an item (receiver, charger, remote) go with it, never as a separate ad.
- "Sell fast": about 15 to 20 percent under the middle of the asking prices. "High": at the top
  of the range, with bidding on.

**Never price from used listings alone.** Asking prices of a different or broken model can be far
off. Price an item worth 300 euro new at 45 euro and you lose money: check the new price first.

## Timing check

Wait only with a concrete reason, and say how long:
- Season: garden and bikes sell best in spring, heaters and winter gear in autumn, gifts and
  gaming gear in November and December.
- A new model or a big sale (Black Friday) just lowered new prices: used prices follow, so
  selling soon beats waiting.
- Nothing seasonal: sell now.
- The goal clashes with the season (they want it gone fast, spring would pay more): name the
  rough difference in euros and the month, and let them choose. Default to their stated goal.

## Ad text

Title: brand, model, what it is, max 60 characters (the form's counter; Marktplaats
refuses longer titles). Count the title before showing the draft, so the approved title is the
placed title.
Text, in short lines: what it is and does, what comes with it, condition and honest limits,
"Nieuw kost deze nog ..." when that helps, then delivery. Bulky or heavy: "Alleen ophalen".

## Placing on Marktplaats

1. `navigate` to `https://www.marktplaats.nl/plaats`. Type the title, click "Vind categorie",
   pick the best suggestion or choose yourself (Computers en Software, Randapparatuur, then type).
   There is no KVM category: use Dockingstations.
2. Photos: find the hidden `file-input` "Voeg foto's toe" with `find`, then `file_upload` with the
   absolute paths of the attached images. Never click the upload button (native dialog).
3. Fill the description, condition (Gebruikt), brand (a modal: type in its search box and click
   the match), and features that apply.
4. Delivery: Ophalen, or Ophalen of Verzenden for small items.
5. Price: type the asking price; Marktplaats sets "bieden vanaf" itself, keep it unless they want
   another floor.
6. Choose **Gratis** advertising (the first card at the bottom; nothing is preselected, and the
   form refuses to place without a choice). Never tick paid options.
7. Run the form check below with `javascript_tool`. Click "Plaats je advertentie" only when
   `problems` is empty and every other field equals the approved draft. Then confirm the ad page.

Form check (`Totaal: € 0,00` also shows when no ad type is chosen yet, so `bundle` must say
`FREE`):

```js
(() => {
  const all = s => [...document.querySelectorAll(s)], v = s => document.querySelector(s)?.value || '';
  const ad = {
    title: v('[name="title_nl-NL"]'),
    text: (document.querySelector('[contenteditable=true]')?.innerText || '').split(/\n+/).filter(Boolean),
    features: all('select[name^="singleSelectAttribute"]').map(s => s.name.slice(22, -1) + ': ' + (s.value ? s.selectedOptions[0].text : 'EMPTY')),
    checked: all('[name^="multiSelectAttribute"]').map(e => (e.closest('label')?.innerText || document.querySelector(`label[for="${e.id}"]`)?.innerText || e.value).trim() + ': ' + (e.checked ? 'YES' : 'no')),
    price: v('[name="price.value"]'), minBid: v('[name="price.minimumBidPrice"]'),
    delivery: v('[name="deliveryMethod"]:checked'), parcel: v('[name="packageSize"]:checked'),
    carriers: all('[name="shippingMethod"]:checked').map(e => e.value),
    photos: all('img[alt^="Toegevoegde afbeelding"]').length,
    bundle: v('[name="bundle-selection"]:checked'),
    total: document.body.innerText.match(/Totaal:\s*€\s*[\d.,]+/)?.[0].replace(/\s+/g, ' ') || ''
  };
  const paid = all('[name^="features."]:checked').map(e => e.name);
  ad.problems = [
    !ad.title && 'no title', ad.title.length > 60 && 'title over 60', !ad.text.length && 'no text',
    !ad.price && 'no price', !ad.photos && 'no photos', !ad.delivery && 'no delivery',
    ad.features.includes('condition: EMPTY') && 'no condition',
    ad.bundle !== 'FREE' && 'Gratis not chosen', paid.length && 'paid extras: ' + paid,
    !/€ 0,00$/.test(ad.total) && 'total is not € 0,00'
  ].filter(Boolean);
  return ad;
})()
```

## Placing on Tweakers Vraag & Aanbod

1. `navigate` to `https://tweakers.net/aanbod/nieuw/aanbod/`.
2. Link the Pricewatch product when it exists (ads with a product get more views). Picking a
   product **fills the title by itself**: click the title field, press ctrl+a, then type your
   title. Without a product, pick a category with "Zoek categorie".
3. Before typing the description, click the editor and confirm with `javascript_tool` that
   `document.activeElement` is the `ProseMirror` editor. Typed newlines in any other field can
   submit the form half-filled.
4. Price, Leeftijd ("Onbekend" when unsure), Staat (Goed).
5. Photos: `file_upload` to the hidden file input (`advertisement_form[images]`); wait a few
   seconds and check the thumbnails.
6. Verzendmethoden: the defaults include **(Pakket)post internationaal**; untick it. For
   "Alleen ophalen" untick nationaal too.
7. Read the form back with `javascript_tool`, then "Advertentie opslaan".
8. New ads stay "Niet geactiveerd" until the user clicks the activation mail Tweakers
   sends. Leave that inbox to them: tell them, and after they say it is done, open each ad and
   check the status line is gone.

If an ad gets saved too early, it is not public yet (activation is still needed): open
"Advertentie aanpassen", fix it and save again. Tell the user what happened.

## When Chrome does not respond

`tabs_context_mcp` saying the extension is not connected: ask the user to open Chrome, click the
Claude icon and sign in (install link:
https://chromewebstore.google.com/detail/fcoeoabgfenejglbffodgkkbkcdhcgfn), then retry. Do not
switch to the built-in browser without asking: they are not signed in there.

## Never

- Place, change or delete an ad without the user's OK on the draft.
- Pay for extra visibility.
- Enter passwords, bank details or answer buyers in the user's name unless they ask for that message
  and approve the text.
