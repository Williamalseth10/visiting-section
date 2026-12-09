# The Visiting Section

Away-game guides for parents and fans of small-college teams. 46 schools in Washington, Oregon, Idaho and California, Division II and III.

## How the site is built

Do not hand-edit the school pages. They are generated.

- `_build/gen.py` holds every school's data and writes all pages.
- `_build/style.css` is the one stylesheet.
- `_build/tests.py` runs 17 checks in a headless browser (needs Python Playwright with Chromium).

To change anything: edit `_build/gen.py`, then from the repository root run

```
OUT=. python3 _build/gen.py
OUT=. python3 _build/tests.py
```

Only commit if the tests print `17 of 17`. If you add or remove schools, update the expected counts at the top of the tests in the same commit.

## What visitors can do

- Pick their team on the home page and see every away trip in its conference. The choice is remembered on their device.
- Search by school, city or mascot, or filter by division and conference.
- On a school page, pick a sport to see only that venue, tap Directions, or copy the venue and parking details for a group chat.

Keep these working. The tests cover each one.

## Owner settings

In `_build/gen.py`, the `CONFIG` line holds `HOTEL_AFFILIATE_ID`, `CONTACT_EMAIL` and `SITE_URL`. All are blank. Set `SITE_URL` to the public address as soon as the site is live: it is added to every copied group-chat message, which is how the site spreads. Filling them in turns on the affiliate disclosure line and the corrections email on every page.

## Money settings

All three are at the top of `_build/gen.py` or in its `CONFIG` line.

- **Hotel affiliate:** `HOTEL_AFFILIATE_ID` in `CONFIG`. Blank until the owner is approved by a program.
- **Local sponsors:** the `SPONSORS` dictionary. Add a paid sponsor under its school's slug. It appears on that school's page in a card labeled "Sponsored", with `rel="sponsored"` on the link. Remove the entry when the sponsorship ends.
- **Ad network:** `ADS_ON` and `AD_SNIPPET`. Turning `ADS_ON` on adds a labeled ad slot to every school page and rewrites the Privacy page to disclose ads. Leave it off until a network has approved the site and the owner says yes.

Sponsors and ads never change the facts in a guide.

## The rule for facts

Every fact comes from the school's own website or its conference's, and each page links its sources. If a fact cannot be found, the page says "Not listed". Never guess an address, a parking lot, a price or a hotel.

## Pages that still need work (12)

These are marked "Partial listing". For each one, open the school's facilities, directions and parking pages, then in `gen.py` fill in what is missing: which sports use each venue, the address, and where visitors park. Add each page you used to that school's sources. When a school is complete, set `basic=False` for it.

- Saint Martin's (Lacey, WA, GNAC): `saint-martins/` · start at https://smusaints.com/facilities
- Western Oregon (Monmouth, OR, GNAC): `western-oregon/` · start at https://wouwolves.com/facilities
- Cal Poly Humboldt (Arcata, CA, CCAA): `cal-poly-humboldt/` · start at https://humboldtathletics.com/facilities
- Fresno Pacific (Fresno, CA, CCAA): `fresno-pacific/` · start at https://www.fpusunbirds.com
- Menlo (Atherton, CA, CCAA): `menlo/` · start at https://menloathletics.com
- San Francisco State (San Francisco, CA, CCAA): `san-francisco-state/` · start at https://www.sfstategators.com/facilities
- Stanislaus State (Turlock, CA, CCAA): `stanislaus-state/` · start at https://www.warriorathletics.com
- UC Merced (Merced, CA, CCAA): `uc-merced/` · start at https://ucmercedbobcats.com/facilities
- Biola (La Mirada, CA, PW): `biola/` · start at https://thepacwest.com
- Dominican (San Rafael, CA, PW): `dominican/` · start at https://dominicanathletics.com/facilities
- Point Loma (San Diego, CA, PW): `point-loma/` · start at https://thepacwest.com
- Westmont (Santa Barbara, CA, PW): `westmont/` · start at https://athletics.westmont.edu

Stanislaus State, Biola and Point Loma have no venues yet. Biola and Point Loma also have no school site link: find each school's official athletics site and replace the conference link. Saint Martin's has a visitor guide PDF that should fill in most of its page.

## After the site has a public address

Create `sitemap.xml` listing the home page, `about/`, `privacy/`, `terms/`, `advertise/` and every school folder with the full public address, and add a `Sitemap:` line to `robots.txt`.
