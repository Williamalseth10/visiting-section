import html, os, urllib.parse, shutil, json
# ===== MONEY SETTINGS (edit here, then regenerate) =====
# Paid local sponsors. Key = school slug. Each entry: name, kind ("Hotel", "Restaurant"...), line (one plain sentence), url (https).
# Example: SPONSORS={"george-fox":[dict(name="Example Inn",kind="Hotel",line="Five minutes from campus, with a visiting-family rate.",url="https://example.com")]}
SPONSORS={}
# Public address of the site. Used in the sitemap, robots.txt, and the copied group-chat messages.
SITE_URL="https://williamalseth10.github.io/visiting-section/"
# Ad network. Leave off until a network has approved the site AND the owner says yes.
ADS_ON=False
AD_SNIPPET=""   # the network's own embed code, pasted exactly as they give it
# =======================================================
CHECKED="December 9, 2026"
FLO="Home games stream on FloCollege (paid subscription), the conference's exclusive streaming partner since fall 2025."
S=[
dict(slug="george-fox",name="George Fox",full="George Fox University",nick="Bruins",city="Newberg, OR",site="https://athletics.georgefox.edu",
 venues=[
  ("Miller Gymnasium, Wheeler Sports Center","Basketball, volleyball","1200 E Fulton St, Newberg, OR 97132. Seats 2,750.","Use the Wheeler/Le Shana lot off Fulton Street."),
  ("Stoffer Family Stadium","Football, track and field","1150 Fulton St, Newberg, OR 97132, opposite Wheeler Sports Center.","On football game days, free parking is listed in the Stevens, Hoover, Le Shana and Roberts Center lots. Visitors may tailgate in the Hoover lot off Meridian Street."),
  ("Austin Sports Complex","Soccer, women's lacrosse","1953 N. Center St, Newberg, about half a mile north of campus.","On-site parking, with overflow at Joan Austin Elementary, Newberg Christian Church and Northside Community Church."),
  ("Morse Athletic Fields","Check the Bruins facilities page for which teams play here","On the Newberg campus.","Not listed by the school. Ask at the gate or use the Wheeler/Le Shana lot.")],
 notes=["Concessions are just outside Miller Gymnasium and take cash and cards.","The school asks visitors to use campus lots, not neighborhood streets."],
 src=[("Wheeler Sports Center","https://www.georgefox.edu/maps_locations/wheeler.html"),("Bruins facilities","https://athletics.georgefox.edu/facilities"),("Football game day","https://athletics.georgefox.edu/sports/2021/5/28/football-game-day-information.aspx")]),
dict(slug="lewis-and-clark",name="Lewis & Clark",full="Lewis & Clark College",nick="Pioneers",city="Portland, OR",site="https://lcpioneers.com",
 venues=[
  ("Pamplin Sports Center","Basketball, volleyball","615 S. Palatine Hill Road, Portland, OR 97219. The large brick building across the lot from the stadium. Ticket office and main entrance are on the upper level.","Turn in at the second campus entrance, marked Information, for visitor parking."),
  ("Griswold Stadium","Football","Next to Pamplin Sports Center on the main campus.","Same visitor parking as Pamplin, at the entrance marked Information."),
  ("Huston Sports Complex","Baseball, softball","Behind the Law School. Coming up Terwilliger Blvd, turn right on Boones Ferry Rd before campus. The fields are almost immediately on the left.","Very limited at the fields. A shuttle runs from main campus on some dates. Otherwise the school says to park at Riverdale High or St. Mark's Church on Terwilliger Blvd.")],
 notes=["The school charges admission only for football and basketball. Other sports are listed as free.","Parking in the neighborhood around campus is prohibited, so use campus lots."],
 src=[("Directions and parking","https://lcpioneers.com/sports/2022/5/18/about-directions-directions.aspx"),("Game day information","https://lcpioneers.com/sports/2022/5/18/information-Game-Day-Game-Day.aspx")]),
dict(slug="linfield",name="Linfield",full="Linfield University",nick="Wildcats",city="McMinnville, OR",site="https://golinfieldwildcats.com",
 venues=[
  ("Ted Wilson Gymnasium","Basketball, volleyball","Main campus.","On-street parking."),
  ("Roy Helser Field at Jim Wright Stadium","Baseball","Main campus. The stadium entrance is on Lever Street.","Lots south of the stadium on the Keck Campus."),
  ("Maxwell Field at Memorial Stadium","Football, track and field","Main campus. The visitor entrance is on S. Davis Street.","Large lot on the Keck Campus south of the stadium. Parking guides help on football game days."),
  ("Del Smith Stadium","Softball","Renshaw Street, two blocks south of Linfield Avenue.","On-street parking."),
  ("Soccer and Lacrosse Field","Soccer, women's lacrosse","Lever Street, south of the football and baseball stadiums.","Keck Campus lots just south of the field.")],
 notes=["Linfield publishes its own visitors guide with local hotels and restaurants. It is linked below."],
 src=[("Linfield visitors guide","https://golinfieldwildcats.com/sports/2017/7/6/visitors"),("Parking by venue","https://golinfieldwildcats.com/sports/2017/8/23/parking.aspx?id=31")]),
dict(slug="pacific",name="Pacific",full="Pacific University",nick="Boxers",city="Forest Grove, OR",site="https://goboxers.com",
 venues=[
  ("Stoller Center","Basketball, volleyball, wrestling","Forest Grove campus, 2043 College Way, Forest Grove, OR 97116. Next to the Forest Grove Aquatic Center. Seats 2,500.","Campus lots and city streets around campus. Lots M and L beside Stoller close on football game days."),
  ("Hanson Stadium","Football, soccer, women's lacrosse, track and field","Forest Grove campus, beside the Stoller Center.","Campus lots and city streets. Lots M and L are closed on football game days."),
  ("Chuck Bafaro Stadium","Baseball","Forest Grove campus.","Not listed by the school. Use campus lots or street parking."),
  ("Sherman/Larkins Stadium","Softball","Forest Grove campus.","Not listed by the school. Use campus lots or street parking.")],
 notes=["There are no ATMs in Hanson Stadium or on campus. The nearest are at banks on Pacific Avenue downtown.","Downtown Forest Grove restaurants are within walking distance of campus."],
 src=[("Athletic facilities","https://www.pacificu.edu/sports-recreation/athletic-facilities"),("Directions and maps","https://pacificu.edu/node/7730"),("Football parking closures","https://www.pacificu.edu/announcements/home-football-game-parking-lot-closures")]),
dict(slug="pacific-lutheran",name="Pacific Lutheran",full="Pacific Lutheran University",nick="Lutes",city="Tacoma, WA",site="https://golutes.com",
 venues=[
  ("Olson Auditorium, Names Family Court","Basketball, volleyball","Main campus along 124th Street S. Campus address: 12180 Park Ave S, Tacoma, WA 98447. Seats 3,200.","The lot next to the tennis courts on 124th Street, or the lot beside building 40 on the campus map."),
  ("PLU Baseball Field","Baseball","Main campus.","The tennis court parking lot."),
  ("PLU Softball Field","Softball","South side of 124th Street, west of the track.","The Olson Auditorium lot across from the field."),
  ("PLU Soccer Field","Soccer","South of the softball field, west of the track.","The Olson Auditorium lot."),
  ("Sparks Stadium","Football","601 7th Ave SW, Puyallup, WA 98371. About 10 miles east of campus, not on campus.","Surrounding streets and designated lots.")],
 notes=["Football is in Puyallup, not on campus. Check which venue before you book a hotel.","PLU offers free visitor parking passes from Campus Safety. Put the pass on your dashboard.","From I-5, take exit 127 to Highway 512 east, then the Pacific Avenue exit."],
 src=[("Directions and venues","https://golutes.com/sports/2018/5/15/directions.aspx"),("Visiting team guide","https://golutes.com/sports/2018/5/15/visiting-team-guide.aspx"),("Visitor parking","https://www.plu.edu/campus-safety/parking")]),
dict(slug="puget-sound",name="Puget Sound",full="University of Puget Sound",nick="Loggers",city="Tacoma, WA",site="https://loggerathletics.com",
 venues=[
  ("Memorial Fieldhouse","Basketball, volleyball","N. 11th Street and N. Union Avenue. Campus address: 1500 N. Warner St, Tacoma, WA 98416.","West side of the Fieldhouse, plus street parking."),
  ("Baker Stadium, Peyton Field","Football, soccer, women's lacrosse, track and field","Beside Memorial Fieldhouse.","West side of the Fieldhouse, plus street parking."),
  ("West Athletic Field","Baseball","On campus. Visitor seating is behind the visitors' bench on the north side.","The school lists parking west of Memorial Fieldhouse, plus street parking."),
  ("East Logger Field","Softball","On campus.","The school lists parking west of Memorial Fieldhouse, plus street parking.")],
 notes=["Doors and the ticket booth open one hour before games.","The school's guide lists football and basketball at $10 for adults and $6 for students, seniors and military. Confirm before you go.","You may bring your own food and non-alcoholic drinks.","From I-5, take exit 132 to Highway 16, exit at Union Avenue and go north about two miles."],
 src=[("Visitor information guide","https://loggerathletics.com/sports/2021/5/25/information-visitors.aspx?id=187")]),
dict(slug="whitman",name="Whitman",full="Whitman College",nick="Blues",city="Walla Walla, WA",site="https://whitmanblues.com",
 venues=[
  ("George Ball Court, Sherwood Athletic Center","Basketball, volleyball","47 S. Park St, Walla Walla, WA 99362.","Not listed by the school. Check the Blues site before you go."),
  ("Borleske Stadium","Baseball","409 E. Rees Ave, Walla Walla, WA 99362. A short walk from campus.","Free parking at the stadium. Gates open at least 30 minutes before first pitch.")],
 notes=["Basketball and baseball are at different addresses, so check which one before you set your map."],
 src=[("Sherwood Athletic Center","https://whitmanblues.com/facilities/sherwood-athletic-center/2"),("Borleske Stadium","https://whitmanblues.com/facilities/?id=1")]),
dict(slug="whitworth",name="Whitworth",full="Whitworth University",nick="Pirates",city="Spokane, WA",site="https://whitworthpirates.com",
 venues=[
  ("Whitworth Fieldhouse","Basketball, volleyball","Main campus, 300 W. Hawthorne Road, Spokane, WA 99251. Seats 1,620 for basketball.","Marked visitor spaces. All lots open to everyone after 5 p.m."),
  ("Merkel Field","Baseball","Across from the back of the Fieldhouse.","Marked visitor spaces or general parking."),
  ("Pine Bowl","Football, track and field","Main campus.","Marked visitor spaces or general parking."),
  ("Diana Marks Field","Softball","Main campus.","Marked visitor spaces or general parking.")],
 notes=["Whitworth's policy says visitors need a temporary parking permit during the day. Ask campus security or the HUB info desk.","The school's directions start from the Division Street exit (281) off I-90."],
 src=[("Athletic facilities","https://whitworthpirates.com/sports/2021/5/19/information-insideathletics-facilities.aspx"),("Visitor parking","https://www.whitworth.edu/parking/"),("Map and directions","https://www.whitworth.edu/campus-map")]),
dict(slug="willamette",name="Willamette",full="Willamette University",nick="Bearcats",city="Salem, OR",site="https://wubearcats.com",
 venues=[
  ("Cone Field House, Sparks Center","Basketball, volleyball","Main campus, 900 State Street, Salem, OR 97301. Holds about 2,500.","Campus lots, including the Sparks Center lot."),
  ("McCulloch Stadium","Football","Bush's Pasture Park, south of campus.","The primary lot is off Mission St SE. If it fills, park on campus. Do not park in the Salem Hospital lots."),
  ("Spec Keene Stadium","Baseball","Bush's Pasture Park, the same park as McCulloch Stadium.","Not listed by the school. McCulloch Stadium's lot off Mission St SE serves the same park."),
  ("Sparks Field","Soccer, women's lacrosse","On the Willamette campus.","Campus lots.")],
 notes=["Football and baseball are in Bush's Pasture Park, not on the main campus."],
 src=[("McCulloch Stadium parking","https://www.wubearcats.com/facilities/mcculloch/parking"),("Bearcats athletics","https://wubearcats.com")]),

dict(slug="caltech",name="Caltech",full="California Institute of Technology",nick="Beavers",city="Pasadena, CA",site="https://gocaltech.com",
 venues=[("Braun Athletic Center","Indoor sports. Check the Beavers schedule for the court.","Campus address: 1200 E. California Blvd, Pasadena, CA. Braun is on the east side of the street on the school's directions.","Wilson Parking Structures, 341 S. Wilson Ave. Pay stations are on site.")],
 notes=["Team buses park on Wilson Ave or the service road south of Braun, so expect that stretch to be busy before games."],
 src=[("Directions","https://gocaltech.com/sports/2022/8/23/information-Directions-Directions.aspx"),("Campus map","https://www.caltech.edu/map/campus")]),
dict(slug="cal-lutheran",name="Cal Lutheran",full="California Lutheran University",nick="Kingsmen and Regals",city="Thousand Oaks, CA",site="https://clusports.com",
 venues=[("Gilbert Arena, Gilbert Sports and Fitness Center","Basketball, volleyball","130 Overton Court, Thousand Oaks, CA 91360. Seats 1,500.","The Gilbert Sports and Fitness Center lot, at the Campus Drive entrance off Olsen Road."),
  ("William Rolland Stadium","Football","On the Cal Lutheran campus. Campus address: 60 W. Olsen Road, Thousand Oaks, CA 91360.","Not listed by the school. Visitors may use any G lot without a permit."),
  ("George Sparky Anderson Field","Baseball","On the Cal Lutheran campus.","Not listed by the school. Visitors may use any G lot without a permit."),
  ("Hutton Softball Field","Softball","On the Cal Lutheran campus.","Not listed by the school. Visitors may use any G lot without a permit.")],
 notes=["Visitors may park without a permit in any G lot or the Chapel parking circle. Residence hall lots are off limits.","Use 60 W. Olsen Road in your GPS for the campus."],
 src=[("Gilbert Arena","https://clusports.com/facilities/gilbert-arena/2"),("Athletics facilities","https://clusports.com/sports/2023/7/24/facilities.aspx"),("Visitor parking","https://ksc.callutheran.edu/community-members/")]),
dict(slug="chapman",name="Chapman",full="Chapman University",nick="Panthers",city="Orange, CA",site="https://athletics.chapman.edu",
 venues=[("Harold Hutton Sports Center","Basketball, volleyball","On the Chapman campus in Orange. Capacity 2,400.","A valid visitor permit is required at all times in campus lots."),
  ("Ernie Chapman Stadium and Wilson Field","Outdoor sports. Check the Panthers schedule for which field.","Part of the Anderson Athletics Complex on campus. The stadium holds 2,800.","A valid visitor permit is required at all times in campus lots."),
  ("Hart Park and El Camino Real Park","Off-campus venues the school lists. Check the schedule for which sport.","City parks in Orange, not on campus.","Not listed by the school.")],
 notes=["City of Orange restricts street parking around campus, so read the signs before you leave the car.","Some Chapman teams play at city parks, not on campus. Check the venue on the schedule."],
 src=[("Hutton Sports Center","https://athletics.chapman.edu/sports/2023/6/15/facilities-hutton.aspx"),("Quick facts and venues","https://athletics.chapman.edu/sports/2023/6/15/information-quickfacts.aspx"),("Visitor parking map","https://www.chapman.edu/campus-services/parking-services/_files/visitor-parking-map-07-30-25.pdf")]),
dict(slug="claremont-mudd-scripps",name="Claremont-Mudd-Scripps",full="Claremont-Mudd-Scripps Colleges",nick="Stags and Athenas",city="Claremont, CA",site="https://cmsathletics.org",
 venues=[("Roberts Pavilion","Basketball, volleyball","On the Claremont McKenna campus, on Mills Ave north of 6th Street. The entrance is on the west side.","Along Mills Ave, south of the stop sign."),
  ("Rogan Stadium, the Sports Bowl","Football, lacrosse, track and field","The Sports Bowl at the Roberts Campus, which opened in fall 2026.","The Sports Bowl has a parking structure, but entry is gated. Ask the school before counting on it."),
  ("Arce Field, the Sports Bowl","Baseball","The Sports Bowl at the Roberts Campus.","Same as Rogan Stadium."),
  ("Athena Field, the Sports Bowl","Softball","The Sports Bowl at the Roberts Campus.","Same as Rogan Stadium."),
  ("Pritzlaff Field","Soccer","Between East Sixth Street and North Claremont Boulevard.","Not listed by the school.")],
 notes=["The outdoor venues moved to the new Sports Bowl in fall 2026. Older directions online may point to the wrong fields.","From the 10 Freeway, the school's route is Indian Hill Blvd north, right on 6th Street, left on Mills Ave."],
 src=[("Directions","https://cms.prestosports.com/directions/index"),("Sports Bowl fact sheet","https://www.cmc.edu/sports-bowl/fact-sheet"),("Visitor information","https://cmsathletics.org/sports/2024/5/24/visitor-information.aspx")]),
dict(slug="la-verne",name="La Verne",full="University of La Verne",nick="Leopards",city="La Verne, CA",site="https://leopardathletics.com",
 venues=[("Sports Science and Athletics Pavilion","Basketball, volleyball","1950 3rd Street, La Verne, CA 91750.","The Pavilion lot. From Foothill Blvd take D Street south to 2nd Street and turn right into the lot."),
  ("Ortmayer Stadium","Football, soccer, track and field","1950 3rd Street, La Verne, CA 91750.","For football the school points fans to the parking structure at Arrow Highway and D Street."),
  ("Campus West","Baseball, softball","1837 Wheeler Avenue, La Verne, CA 91750. Follow Wheeler Avenue south to the end of the street.","Not listed by the school."),
  ("Las Flores Park","Water polo, swimming and diving","3175 Bolling Avenue, La Verne, CA 91750. A city park, not on campus.","Not listed by the school.")],
 notes=["Campus lots are permit only. Visitors need a daily pass, and street parking is free for 90 minutes.","Baseball and softball are at Campus West, a separate site from the main campus."],
 src=[("Visitors guide: facilities","https://laverne.prestosports.com/insideAthletics/VisitorsGuide/facilities"),("Visitors guide","https://laverne.prestosports.com/insideAthletics/VisitorsGuide/Index"),("Parking rules","https://library.laverne.edu/about-us/library-a-z/driving-directions")]),
dict(slug="occidental",name="Occidental",full="Occidental College",nick="Tigers",city="Los Angeles, CA",site="https://oxyathletics.com",
 venues=[("Rush Gymnasium","Basketball, volleyball","Campus address: 1600 Campus Rd, Los Angeles, CA 90041. Capacity 2,000. Enter through the Alumni Gym hallway.","The campus map marks visitor parking for Kemp Stadium and Rush Gym. There is also free street parking on and around Campus Road."),
  ("Patterson Field, Jack Kemp Stadium","Soccer, lacrosse","Beside Rush Gymnasium. Capacity 2,400.","Same visitor parking as Rush Gym."),
  ("Anderson Field","Baseball","On the Occidental campus.","Not listed by the school.")],
 notes=["Occidental is in Eagle Rock, in northeast Los Angeles between Pasadena and Glendale."],
 src=[("Quick facts and venues","https://oxyathletics.com/sports/2023/7/31/sportsinformation-quickfacts.aspx"),("Facility information","https://oxyathletics.com/sports/2023/7/31/facilities-facility-hours.aspx"),("Guest parking","https://www.oxy.edu/conference-services/guest-resources")]),
dict(slug="pomona-pitzer",name="Pomona-Pitzer",full="Pomona and Pitzer Colleges",nick="Sagehens",city="Claremont, CA",site="https://sagehens.com",
 venues=[("Center for Athletics, Recreation, and Wellness","Indoor sports. Check the Sagehens schedule for the court.","The school's directions list its athletics center at 220 E. Sixth Street, Claremont, CA 91711, on the Pomona campus.","Not listed on the athletics site. See the school's gameday guide."),
  ("Alumni Field","Baseball","Behind the athletics center and Bridges Auditorium.","Not listed on the athletics site."),
  ("Pomona-Pitzer Soccer Field","Soccer","On the Pomona campus.","Not listed on the athletics site."),
  ("Strehle Track","Track and field","On the Pomona campus.","Not listed on the athletics site.")],
 notes=["Pomona-Pitzer and Claremont-Mudd-Scripps share the same town. Make sure your map is set to the right one."],
 src=[("Directions","https://sagehens.com/sports/2023/7/27/information-directions.aspx"),("Facilities and gameday guide","https://sagehens.com/facilities")]),
dict(slug="redlands",name="Redlands",full="University of Redlands",nick="Bulldogs",city="Redlands, CA",site="https://goredlands.com",
 venues=[("Currier Gymnasium","Basketball, volleyball","South end of campus. Campus address: 1200 E. Colton Ave, Redlands, CA 92374.","Not listed by the school. See the campus parking map linked below."),
  ("Ted Runner Stadium","Stadium events. Check the Bulldogs schedule.","On the Redlands campus.","The campus map shows a Ted Runner Stadium parking lot."),
  ("Baseball Field and Farquhar Fields","Baseball, soccer","On the Redlands campus.","Not listed by the school."),
  ("Softball Field","Softball","South end of campus, near Currier Gym.","Not listed by the school.")],
 notes=["Ontario (ONT) is the closest airport the school lists, about 30 minutes away.","Redlands publishes its own visitors guide. It is linked below."],
 src=[("Visitors guide","https://redlands.prestosports.com/Fan_Central/visitors_guide/overview"),("Facilities","https://goredlands.com/facilities/"),("Campus parking map","https://prod.w12.redlands.edu/contentassets/7de0b07b8d484181898b4982a158ccaa/uofr_campus_parking_map_2024.pdf")]),
dict(slug="whittier",name="Whittier",full="Whittier College",nick="Poets",city="Whittier, CA",site="https://wcpoets.com",
 venues=[("Dave Jacobs Court, Graham Athletic Center","Basketball. Check the Poets schedule for other indoor sports.","At the top of Earlham Drive, off Painter Avenue.","The lot by the tennis courts and the front entrance at the top of Earlham Drive, or beside the building on Canyon Drive."),
  ("Mendez Stadium, Adam Elberg Field","Baseball","On the Whittier campus.","Not listed by the school."),
  ("Palmer Field","Softball","On the Whittier campus.","Not listed by the school."),
  ("Memorial Stadium","Football","On the Whittier campus, below the Graham soccer and lacrosse field.","Not listed by the school.")],
 notes=["From the 605, the school's route is Beverly Boulevard east, right on Painter Avenue, then left on Earlham Drive to the top of the hill."],
 src=[("Directions and parking","https://wcpoets.com/sports/2023/7/20/directions.aspx"),("Athletic facilities","https://wcpoets.com/sports/2023/7/20/whittier-college-athletic-facilities.aspx")]),
dict(slug="uc-santa-cruz",name="UC Santa Cruz",full="University of California, Santa Cruz",nick="Banana Slugs",city="Santa Cruz, CA",site="https://goslugs.com",
 venues=[("East Field House complex","Check the Banana Slugs schedule for the court or field.","From the main entrance, turn left at the second light onto Hagar Drive and continue past three bus stops.","Lot 103A, just after the third bus stop. It has a pay station. A permit or mobile payment is required everywhere on campus."),
  ("Kaiser Permanente Arena","Some basketball and volleyball games, per the school. Check the schedule.","Downtown Santa Cruz, not on campus.","Not listed by the school.")],
 notes=["Some games are downtown, not on campus. Check the venue on the schedule before you drive up the hill.","Campus parking fills up on big event weekends in spring and fall."],
 src=[("Driving directions","https://goslugs.com/sports/2021/4/30/visitors-driving-directions"),("Athletic facilities","https://goslugs.com/sports/2021/4/30/x-s9e5i"),("Visitor parking","https://recreation.ucsc.edu/about/contact.html")]),
]

NL="Not listed yet. Check the school's parking page before you go."
def V(name,sport=None,where=None,park=None):
    n=name.lower()
    if sport is None:
        sport=("Baseball" if "baseball" in n else "Softball" if "softball" in n else "Soccer" if "soccer" in n and "lax" not in n else "Track and field" if "track" in n else "Indoor sports. Check the schedule for the court." if any(k in n for k in("arena","gym","pavilion","court","dome","sports center","kelp")) else "Check the schedule for which teams play here.")
    return (name,sport,where or "Named on the school's facilities page. Address not listed yet.",park or NL)
def D(slug,name,full,nick,city,conf,site,venues,notes=None,basic=True,srcpath="/facilities"):
    if not venues: venues=[("Home venues","Not added yet","The school's site lists no venues we could read. Use the schedule link below to confirm where each game is played.",NL)]
    S.append(dict(slug=slug,name=name,full=full,nick=nick,city=city,conf=conf,site=site,venues=venues,basic=basic,
      notes=notes or ["This page covers the basics for now. Confirm the venue and parking on the school's site before a long drive."],
      src=[("School athletics site" if not srcpath else "School facilities page",site+srcpath)]))
D("central-washington","Central Washington","Central Washington University","Wildcats","Ellensburg, WA","GNAC","https://wildcatsports.com",[V("Nicholson Arena"),V("Tomlinson Stadium, Steve Hertling Field"),V("CWU Baseball Field"),V("CWU Soccer Field"),V("Gary & Bobbi Frederick Field")])
D("saint-martins","Saint Martin's","Saint Martin's University","Saints","Lacey, WA","GNAC","https://smusaints.com",[V("Marcus Pavilion"),V("Saints Baseball Field"),V("Saints Softball Field"),V("Saints Soccer Field"),V("Saints Field")])
D("seattle-pacific","Seattle Pacific","Seattle Pacific University","Falcons","Seattle, WA","GNAC","https://spufalcons.com",[V("Royal Brougham Pavilion"),V("Interbay Soccer Stadium"),V("Wallace Field")],["Some Falcons venues are away from the main campus. Check the venue on the schedule.","This page covers the basics for now. Confirm parking on the school's site."])
D("western-washington","Western Washington","Western Washington University","Vikings","Bellingham, WA","GNAC","https://wwuvikings.com",[V("WECU Court at Carver Gym"),V("Harrington Field"),V("Civic Stadium")])
D("western-oregon","Western Oregon","Western Oregon University","Wolves","Monmouth, OR","GNAC","https://wouwolves.com",[V("McArthur Field"),V("Wolves Athletic Center",sport="Check the schedule for which teams play here."),V("WOU Baseball Field"),V("WOU Softball Field"),V("WOU Soccer Field")])
D("northwest-nazarene","Northwest Nazarene","Northwest Nazarene University","Nighthawks","Nampa, ID","GNAC","https://nnusports.com",[V("Johnson Sports Center"),V("Elmore W. Vail Field"),V("NNU Soccer & LAX Field",sport="Soccer, lacrosse"),V("Bobby Welch Halle Field"),V("Bohner Track")],["The school says its facility pages are still being built, so details there are thin for now.","Confirm the venue and parking on the school's site before a long drive."])
D("cal-poly-humboldt","Cal Poly Humboldt","California State Polytechnic University, Humboldt","Lumberjacks","Arcata, CA","CCAA","https://humboldtathletics.com",[V("Lumberjack Arena"),V("Redwood Bowl"),V("College Creek Field"),V("Humboldt Softball Field")])
PP="On the Cal Poly Pomona campus, about 26 miles east of downtown Los Angeles."
D("cal-poly-pomona","Cal Poly Pomona","California State Polytechnic University, Pomona","Broncos","Pomona, CA","CCAA","https://broncoathletics.com",[V("Kellogg Arena",where=PP,park="Parking Structure 2 or Lot B for basketball and volleyball."),V("Kellogg Stadium",where=PP,park="Parking Structure 2 or Lot B for soccer."),V("Scolinos Field",sport="Baseball",where=PP,park="Lot B is the nearest lot.")],["Daily parking permits are listed at $8 Monday to Friday and $5 on weekends. Confirm before you go.","Do not park in spots marked for student residents."],basic=False)
D("cal-state-dominguez-hills","Cal State Dominguez Hills","California State University, Dominguez Hills","Toros","Carson, CA","CCAA","https://gotoros.com",[V("Torodome"),V("Toro Stadium"),V("Toro Field"),V("Toro Diamond"),V("Dignity Health Sports Park")])
EB="Hayward Hills Campus, 25800 Carlos Bee Blvd, Hayward, CA 94542."
D("cal-state-east-bay","Cal State East Bay","California State University, East Bay","Pioneers","Hayward, CA","CCAA","https://www.eastbaypioneers.com",[V("Pioneer Gymnasium",where=EB+" In the Physical Education Complex. Seats 2,500."),V("Pioneer Stadium",sport="Soccer, track and field",where=EB+" Seats 5,000."),V("Pioneer Baseball Field",where=EB),V("Pioneer Softball Field",where=EB)],["No dogs or other pets inside Pioneer Stadium.","The campus is smoke and tobacco free, parking areas included.","Parking details are not on the school's facilities page. Check its parking page."])
D("cal-state-la","Cal State LA","California State University, Los Angeles","Golden Eagles","Los Angeles, CA","CCAA","https://lagoldeneagles.com",[V("University Gym",where="Campus address: 5151 State University Dr, Los Angeles, CA 90032."),V("Reeder Field"),V("University Stadium"),V("Jesse Owens Track")])
D("cal-state-monterey-bay","Cal State Monterey Bay","California State University, Monterey Bay","Otters","Seaside, CA","CCAA","https://otterathletics.com",[V("The Kelp Bed"),V("CSUMB Baseball Field"),V("CSUMB Softball Field"),V("Otter Sports Complex Soccer Field"),V("Cardinale Stadium")])
D("cal-state-san-bernardino","Cal State San Bernardino","California State University, San Bernardino","Coyotes","San Bernardino, CA","CCAA","https://csusbathletics.com",[V("Coussoulis Arena",where="Campus address: 5500 University Parkway, San Bernardino, CA 92407."),V("Premier Field"),V("Fiscalini Field"),V("CSUSB Softball Park")])
D("cal-state-san-marcos","Cal State San Marcos","California State University San Marcos","Cougars","San Marcos, CA","CCAA","https://www.csusmcougars.com",[V("The Sports Center"),V("Dennis A. Pugh Baseball Field"),V("CSUSM Softball Field"),V("Mangrum Track & Field")])
D("chico-state","Chico State","California State University, Chico","Wildcats","Chico, CA","CCAA","https://www.chicowildcats.com",[V("Art Acker Gymnasium",sport="Basketball. Check the schedule for other indoor sports."),V("Nettleton Stadium",sport="Baseball"),V("University Soccer Stadium"),V("Wildcat Softball Field")])
D("fresno-pacific","Fresno Pacific","Fresno Pacific University","Sunbirds","Fresno, CA","CCAA","https://www.fpusunbirds.com",[],["Fresno Pacific joined the CCAA for 2026-27, so older guides may list its old conference."],srcpath="")
D("menlo","Menlo","Menlo College","Oaks","Atherton, CA","CCAA","https://menloathletics.com",[],["Menlo joined the CCAA for 2026-27, so older guides may list its old conference."],srcpath="")
D("san-francisco-state","San Francisco State","San Francisco State University","Gators","San Francisco, CA","CCAA","https://www.sfstategators.com",[V("San Francisco Federal Credit Union Gymnasium"),V("Cox Stadium"),V("SFSU Softball Field")])
D("stanislaus-state","Stanislaus State","California State University, Stanislaus","Warriors","Turlock, CA","CCAA","https://www.warriorathletics.com",[],srcpath="")
D("uc-merced","UC Merced","University of California, Merced","Bobcats","Merced, CA","CCAA","https://ucmercedbobcats.com",[V("Greg and Cathie Hostetler Court",where="Campus address: 5200 North Lake Road, Merced, CA 95343."),V("Bobcat Field")])
D("biola","Biola","Biola University","Eagles","La Mirada, CA","PW","https://athletics.biola.edu",[])
D("concordia-irvine","Concordia Irvine","Concordia University Irvine","Golden Eagles","Irvine, CA","PW","https://cuigoldeneagles.com",[V("CU Arena",sport="Basketball, volleyball, stunt"),V("Golden Eagles Field",sport="Baseball"),V("Golden Eagles Stadium",sport="Softball"),V("Golden Eagles Field (soccer and track)",sport="Soccer, track and field, lacrosse"),V("OC Great Park",sport="Beach volleyball",where="Off campus in Irvine.")])
D("dominican","Dominican","Dominican University of California","Penguins","San Rafael, CA","PW","https://dominicanathletics.com",[V("Castellucci Family Tennis Center",sport="Tennis")],["The school's facilities page lists only a few venues. Use the schedule to confirm where other teams play."])
D("jessup","Jessup","Jessup University","Warriors","Rocklin, CA","PW","https://jessupathletics.com",[V("Warrior Arena",where="On campus. Campus address: 2121 University Avenue, Rocklin, CA 95765."),V("Warrior Field"),V("McBean Park",where="Off campus, per the school."),V("Foskett Regional Park")],["Jessup teams play in both Rocklin and Lincoln. Check the venue on the schedule."])
D("point-loma","Point Loma","Point Loma Nazarene University","Sea Lions","San Diego, CA","PW","https://plnusealions.com",[])
D("vanguard","Vanguard","Vanguard University","Lions","Costa Mesa, CA","PW","https://vanguardlions.com",[V("Freed Center for Leadership & Service",where="Campus address: 55 Fair Drive, Costa Mesa, CA 92626."),V("Dean Harvey Field"),V("VU Softball Field"),V("VU Soccer Complex"),V("Huntington State Beach",sport="Beach volleyball",where="On the sand at Brookhurst Street, Huntington Beach. Not on campus.")])
D("westmont","Westmont","Westmont College","Warriors","Santa Barbara, CA","PW","https://athletics.westmont.edu",[],["Campus address: 955 La Paz Road, Santa Barbara, CA 93108."],srcpath="")

def U(slug,venues=None,notes=None,basic=None,src=None):
    x=next(z for z in S if z["slug"]==slug)
    if venues is not None: x["venues"]=venues
    if notes is not None: x["notes"]=notes
    if basic is not None: x["basic"]=basic
    if src: x["src"]=x["src"]+src
NLS="Not listed by the school."
U("central-washington",[V("Nicholson Arena","Basketball, volleyball","715 E Dean Nicholson Blvd, Ellensburg, WA. Seats 3,150. The school's directions call the building Nicholson Pavilion.","The Nicholson Pavilion lot."),
 V("Tomlinson Stadium, Steve Hertling Field","Check the schedule for which teams play here.","1610 N Walnut St, immediately north of Nicholson Pavilion.",NLS),
 V("CWU Baseball Field","Baseball","Northeast of Nicholson Pavilion.","The Nicholson Pavilion lot, or E 18th Ave north of the field."),
 V("Gary & Bobbi Frederick Field","Softball","East of the baseball field.","Campus lots V18 and N22, near E 18th Ave and N Alder St."),
 V("CWU Soccer Field","Soccer","The northeast corner of the athletics complex.","Campus lots V18 and N22, near E 18th Ave and N Alder St.")],
 ["The school's directions do not mention permits or fees, so read the lot signs when you arrive."],False,
 [("Nicholson Arena","https://wildcatsports.com/facilities/nicholson-arena/3"),("Directions and parking","https://wildcatsports.com/sports/2009/12/1/GEN_1201094430.aspx")])
SMUW="On the Saint Martin's campus in Lacey. Campus address: 5000 Abbey Way SE, Lacey, WA 98503. For online maps and GPS the school gives 5300 Pacific Ave SE, Lacey, WA 98503."
SMUT="The school's visitor guide calls this the Track and Field and Soccer Complex. "+SMUW
SMUP="Lots S and R. The fan entrance is off Lot S."
U("saint-martins",[V("Marcus Pavilion","Basketball, volleyball","Hal and Inge Marcus Pavilion (Building 9 on the school's campus map), 5300 Pacific Avenue SE, Lacey, WA 98503. Seats 4,500. The main entrance is at the south end, facing Pacific Ave. Visiting teams may also use the side entrance.","Lots N, O or Q around the pavilion. Accessible parking in Lots N and P, first come first served."),
 V("Saints Baseball Field","Baseball",SMUW,"Lot R, directly off Pacific Ave. The school says parking near the field is at your own risk because of foul balls."),
 V("Saints Softball Field","Softball",SMUW,"Lots K and N, directly off Baran Drive. Accessible parking in Lots N and K."),
 V("Saints Field","Soccer","The soccer schedule lists home games at Saints Field in Lacey. The facilities page also has a separate Saints Soccer Field page, and the visitor guide calls the area the Track and Field and Soccer Complex. "+SMUW,SMUP),
 V("Track and Field Complex","Track and field",SMUT,SMUP)],
 ["Where to park depends on the sport. The school's visitor guide gives the lots for each venue, shown below, and a campus map.",
  "Buses, shuttles and other large vehicles park in Lot R near the baseball field, off Father Meinrad Gaul Drive.",
  "From Interstate 5, the school's directions page uses exit 109 (Martin Way) from the north and exit 108 (Sleater-Kinney Road / College Street) from the south, then College Street and Abbey Way.",
  "Restaurants named in the guide: Pints & Quarts, Mayan Mexican Restaurant, Meconi's Subs, Chipotle, Jimmy John's, MOD Pizza, Applebee's, O'Blarney's Pub & Restaurant and Brewery City Pizza, all in Lacey or Olympia."],False,
 [("Directions","https://smusaints.com/sports/2008/7/7/Directions?tab=directions"),("Visitor guide 2025-26 (PDF)","https://smusaints.com/documents/2025/10/3/Visitor_Guide_2025-2026.pdf"),("Soccer schedule","https://smusaints.com/sports/mens-soccer/schedule"),("Facilities","https://smusaints.com/facilities")])
U("seattle-pacific",[V("Royal Brougham Pavilion","Basketball, volleyball","3414 Third Avenue West, Seattle, WA 98119, at the corner of Third Avenue West and Nickerson Street.","Campus parking is free and open to the public after 5 p.m. on weekdays and all day on weekends."),
 V("Interbay Stadium","Soccer","3027 17th Avenue West, Seattle, WA 98119, at West Dravus Street. Not on the main campus.","Limited free parking in the stadium lot."),
 V("Wallace Field",None,None,NLS)],
 ["Box offices open 60 minutes before home events and take cash and cards.","Soccer is at Interbay, a separate site from campus. Check the venue before you set your map."],False,
 [("Game day information","https://spufalcons.com/sports/2019/8/21/gameday-information")])
U("western-washington",[V("WECU Court at Carver Gym","Volleyball. Check the schedule for other indoor sports.","On the Western Washington campus in Bellingham.","Lot 19G near the Campus Rec Center. From West College Way take Wade King Service Road to the bottom of the hill and turn right. The school lists it as free from one hour before game time."),
 V("Harrington Field","Soccer","At the south end of campus.",NLS),
 V("Civic Stadium","Track meets","A city stadium in Bellingham, not on campus. Covered seating for 4,000.",NLS)],
 ["The parking details come from a 2023 school article, which also said Lot 17G was closed. Check the campus parking map for changes.","Lot 9G behind the SMATE building is for season ticket holders."],False,
 [("Fan parking information","https://wwuvikings.com/news/2023/9/20/general-wwu-volleyball-fan-parking-information.aspx"),("Harrington Field","https://wwuvikings.com/facilities/harrington-field/4")])
U("western-oregon",[V("McArthur Field","Football, track and field","On Stadium Drive in Monmouth. Seats 3,000 in the main stands.","The McArthur Field lot. From Monmouth Ave, turn left onto the one-way street at Church St, then left into the lot. More parking is behind the stadium."),
 V("Wolves Athletic Center","Basketball, volleyball","On the western edge of campus, across the street from McArthur Field, at Stadium Drive and Church Street. Seats 2,473. The school called it the New Physical Education Building until September 2025.","The McArthur Field lot, across the street."),
 V("WOU Baseball Field","Baseball","On the west end of campus. Bleachers seat 420 behind home plate.",NLS),
 V("WOU Softball Field","Softball","In the northwest corner of campus. The grandstand seats 200.","Parking is just beyond the left-field fence."),
 V("WOU Soccer Field","Soccer","In the northwest part of campus. Bleachers seat 400.","Parking is within yards of the north end of the field."),
 V("Ash Creek Preserve","Cross country","The cross-country course. The school gives no street address.","Buses park in the stadium or student housing lots (Lots G and J). Drop-off and pick-up is near the start along Church St. Spectator parking is not listed.")],
 ["A permit is required to park on campus from 6 a.m. to 6 p.m., Monday to Friday. Short-term permits are sold at stations in Lots B, K and R, which take $1 and $5 bills or Visa and Mastercard, exact amount only. The school's 2026-27 parking brochure lists short-term rates of $2 for 2 hours, $3 for 3 hours, $5 for a full day, $15 for 3 days and $20 for a week. The permit is not needed from 6 p.m. to 6 a.m. or on weekends, and a short-term permit works in any campus lot.",
  "From Highway 99W, the school's route is Main Street, then Monmouth Ave into campus.",
],False,
 [("Directions","https://wouwolves.com/sports/2008/9/20/GEN_0920085417"),("Short-term parking permits","https://wou.edu/safety/parking-services/wou-parking-permit-stations-policies/"),("2026-27 parking brochure (PDF)","https://cdn.wou.edu/safety/files/2026/08/2026-27-Online-Brochure.pdf"),("Admissions visit page (where to stay)","https://wou.edu/admission/visit/")])
NN="623 S. University Blvd, Nampa, ID 83686. The school lists all venues on or next to campus."
U("northwest-nazarene",[V("Johnson Sports Center","Indoor sports. Check the schedule for the court.",NN,NLS),V("Elmore W. Vail Field","Baseball",NN,NLS),V("Bobby Welch Halle Field","Softball",NN,NLS),V("NNU Soccer & Lacrosse Field","Soccer, lacrosse",NN,NLS),V("Bohner Track","Track and field",NN,NLS)],
 ["The school's guide lists accessible parking on the streets and in lots at every front entrance. For other parking questions it points to Campus Safety, 208-467-8911."],False,
 [("Visiting team guide","https://nnusports.com/sports/2026/10/22/visiting-team-guide.aspx")])
HUMD="The school's drop-off address for GPS is 1951 Fieldhouse Ct, Arcata, CA 95521."
U("cal-poly-humboldt",[V("Lumberjack Arena","Basketball, volleyball, wrestling","Inside the Kinesiology Athletics building on campus. Seats 1,850. "+HUMD,"Not named by the school. See the parking notes above."),
 V("Redwood Bowl","Track and field","On campus. "+HUMD,"Parking is limited to designated stalls only, per the school's Redwood Bowl rules."),
 V("College Creek Field","Soccer","On campus, surrounded by campus housing. The school's GPS parking addresses are 1 Harpst St (main lot) and Harry Griffith Hall, B St (small lot), Arcata, CA 95521.","Team buses and vans may drop off in the turnout on LK Wood but not park there. They can use the 4-hour spots on the 14th Street bridge, paid meters, or a general lot with a paid permit. Other visitors: see the parking notes above."),
 V("Humboldt Softball Field","Softball","On campus, next to the Redwood Bowl bleachers, per the school's Redwood Bowl rules. No street address listed.",NLS),
 V("Beau Pre Golf Club","Cross country","Off campus in McKinleyville. The school's news story says the Jim Hunt Invitational here is the team's only home meet of 2026. Street address from the golf club's own website: 1777 Norton Road, McKinleyville, CA.",NLS)],
 ["The school says parking on campus is extremely limited and suggests parking off campus and walking. Visitor parking needs a paid daily permit (general lots only) or a meter, Monday to Thursday 7 a.m. to 10 p.m. and Friday 7 a.m. to 5 p.m. It is not required Friday after 5 p.m. or on weekends.",
  "Daily permits are sold at dispensers around campus, at the kiosk on Rossow Street, or in the Passport app. A daily permit is $5.00, per the visitor parking page as of December 2026. It is valid in general lots only, not at meters, and not overnight.",
  "Meters: 10-hour meters on Rossow Street, B Street, Mill Street and Plaza Avenue at $0.75 an hour, and short-term meters on Harpst Street and in the Library lot.",
  "Off-campus home events: cross country's 2026 home meet was at Beau Pre Golf Club in McKinleyville. Rowing's 2026 home regatta was at the Humboldt Bay Aquatic Center, 921 Waterfront Drive, Eureka, CA 95501, the address on the university's campus recreation page. Check each schedule for current sites."],False,
 [("Lumberjack Arena","https://humboldtathletics.com/facilities/lumberjack-arena/1"),("College Creek Field","https://humboldtathletics.com/facilities/college-creek-field/7"),("Visitor parking","https://www.humboldt.edu/transportation-parking/visitor-parking"),("Parking and drop-off addresses","https://www.humboldt.edu/conference-event-services/information-visitors"),("Track and field schedule","https://humboldtathletics.com/sports/mens-track-and-field/schedule"),("Softball schedule","https://humboldtathletics.com/sports/softball/schedule"),("Soccer schedule","https://humboldtathletics.com/sports/womens-soccer/schedule"),("Wrestling schedule","https://humboldtathletics.com/sports/mens-wrestling/schedule"),("Cross country schedule","https://humboldtathletics.com/sports/mens-cross-country/schedule"),("Rowing schedule","https://humboldtathletics.com/sports/womens-rowing/schedule"),("Cross country home meet story (2026)","https://humboldtathletics.com/news/2026/7/13/mens-cross-country-cal-poly-humboldt-cross-country-two-months-away-from-jim-hunt-invitational.aspx"),("Humboldt Bay Aquatic Center address","https://www.humboldt.edu/campus-recreation/hours-contact"),("Beau Pre Golf Club website (address)","https://beaupre.golf/contact-us/"),("Campus map (PDF)","https://humboldtathletics.com/documents/2023/12/5/campusmap.pdf")])
DH="On the Cal State Dominguez Hills campus in Carson."
U("cal-state-dominguez-hills",[V("Torodome","Basketball, volleyball",DH+" Use the east entrance. Bleachers seat about 2,800.","Lot 6 or Lot 7."),
 V("Toro Stadium","Soccer",DH+" Enter at the main gate.","Lot 6, east of the Dignity Health Sports Park main stadium."),
 V("Toro Field","Baseball",DH,"Lot 4, reached from University Drive."),V("Toro Diamond","Softball",DH,"Lot 4, reached from University Drive."),
 V("Dignity Health Sports Park","Check the schedule for which games are here.","Next to campus.",NLS)],
 ["A parking permit is required seven days a week. The daily rate is listed at $10, from the yellow dispensers in Lots 4, 6 and 7.","Tickets are listed at $12 for adults, $8 for seniors and $5 for youth and visiting students, plus a $2 fee. The venues are cashless.","Baseball and softball charge admission Friday to Sunday only, per the school."],False,
 [("Tickets and parking","https://gotoros.com/sports/2009/3/27/ABOUT_tickets.aspx")])
U("cal-state-east-bay",[V("Pioneer Gymnasium","Basketball, volleyball",EB+" In the Physical Education Complex. Seats 2,500.","Lots A, P, N and H, plus spaces along West Loop."),
 V("Pioneer Stadium","Soccer, track and field",EB+" Seats 5,000.",NLS),V("Pioneer Baseball Field","Baseball",EB,NLS),V("Pioneer Softball Field","Softball",EB,NLS)],
 ["Campus parking needs a daily permit from a kiosk. No permit is needed on weekends or after 5 p.m. on Fridays.","No dogs or other pets inside Pioneer Stadium."],False,
 [("Pioneer Gymnasium","https://eastbaypioneers.com/facilities/pioneer-gymnasium/31")])
LA="Campus address: 5151 State University Dr, Los Angeles, CA 90032."
LAP="Visitor lots and structures. On event days the university lists Structures B and E, the top level of Structure C, Lot 5 and Lot 10."
U("cal-state-la",[V("University Gym","Basketball, volleyball",LA+" Seats 3,540.",LAP),V("Reeder Field","Baseball",LA+" Seats about 600.",LAP),V("University Stadium",None,LA,LAP),V("Jesse Owens Track","Track and field",LA,LAP)],
 ["Visitor parking is listed at $13 for the day, paid by the PayByPhone app or at pay stations. Event parking is $20 a day on some weekdays and from Friday afternoon through Sunday."],False,
 [("University Gym","https://lagoldeneagles.com/facilities/university-gym/2"),("Visitor parking","https://www.calstatela.edu/parking/visitor-parking")])
MB="Daily permit dispensers are in the lots near the athletics facilities."
U("cal-state-monterey-bay",[V("Otter Sports Center","Basketball, volleyball","On the CSUMB campus.",MB),V("Otter Sports Complex","Baseball, soccer, softball","On the CSUMB campus.",MB),V("The Kelp Bed","Check the schedule for which teams play here.",None,MB),V("Cardinale Stadium","Check the schedule for which games are here.",None,NLS)],
 ["A parking permit must be displayed at all times on campus. A daily permit is listed at $5.","Tickets are listed at $12 for adults and $6 for youth, sold online."],False,
 [("Game day at CSUMB","https://otterathletics.com/sports/2021/11/7/game-day.aspx"),("Maps and directions","https://csumb.edu/about/map-directions/")])
SB="Campus address: 5500 University Parkway, San Bernardino, CA 92407."
U("cal-state-san-bernardino",[V("Coussoulis Arena","Basketball, volleyball",SB+" In the Health and Physical Education complex. About 5,000 seats.","Parking Structure East, Lot G or Lot N."),
 V("Premier Field","Check the schedule for which teams play here.",SB,"Parking Structure East."),V("CSUSB Softball Park","Softball",SB,"Lot G or Lot H."),
 V("Fiscalini Field","Check the schedule for which games are here.",None,"No parking pass is needed. The school says to park at the back of the lot because of foul balls.")],
 ["Parking permits are required at all times on campus. Buy a daily pass at a campus kiosk or with ParkMobile, zone 7001."],False,
 [("Parking by venue","https://csusbathletics.com/sports/2022/12/7/parking.aspx"),("Coussoulis Arena","https://csusbathletics.com/facilities/coussoulis-arena/1")])
U("cal-state-san-marcos",[V("The Sports Center","Basketball, volleyball","On campus at the corner of E. Barham Drive and Campus View Drive. Seats 1,400.","The school says to buy a parking pass before you arrive. It does not name a lot."),V("Dennis A. Pugh Baseball Field"),V("CSUSM Softball Field"),V("Mangrum Track & Field")],
 ["The school publishes a visitor guide and a game day guide, linked from its facilities page."],False,[("The Sports Center","https://csusmcougars.com/facilities/the-sports-center/5")])
CH="G stalls, paid by the hour. The permit dispenser is near Nettleton Stadium."
U("chico-state",[V("Art Acker Gymnasium","Basketball, volleyball","In the heart of campus. Seats 2,143. For GPS the school says to use College Dr, Chico, CA.",CH),V("Nettleton Stadium","Baseball","Off College Drive.",CH),V("University Soccer Stadium","Soccer",None,CH),V("Wildcat Softball Field","Softball",None,CH)],
 ["Permits are required Monday to Friday, 7:30 a.m. to 10 p.m. Weekends and university holidays are exempt.","G stalls are listed at $1 an hour, card only, at the dispenser or in the Passport Parking app."],False,
 [("Parking","https://chicowildcats.com/sports/2008/12/9/GEN_1209085855.aspx"),("Art Acker Gymnasium","https://chicowildcats.com/facilities/art-acker-gymnasium/4")])
FPUA="For most Sunbird events the school says to navigate to 1719 S Winery Ave, Fresno, CA 93727."
FPUS="At the Steinert Athletic Complex on the southeast side of campus, near Hamilton Ave and Winery Ave. "+FPUA
FPUP="Gameday parking on campus is free. Fans usually park in Lots E, F and H. Street parking on Heaton, Winery, Hamilton, Garden and Townsend is also free. Lot D is not open to the public."
FPUG=" Lot G, off Willow Ave, is closed to the public during soccer and baseball."
U("fresno-pacific",[V("Special Events Center","Basketball, volleyball, stunt","On the Fresno Pacific campus in southeast Fresno, at the corner of Chestnut Ave and Butler Ave. Main campus address: 1717 S. Chestnut Ave, Fresno, CA 93702. "+FPUA+" Seats 1,600.",FPUP),
 V("Dan Martin Stadium","Baseball",FPUS+" Seats about 800 in a covered grandstand.",FPUP+FPUG),
 V("Ramirez Field","Soccer",FPUS+" The school lists seating of 650 for Ramirez Field and the track together.",FPUP+FPUG),
 V("FPU Track","Track and field",FPUS,FPUP),
 V("Haak Tennis Complex","Tennis",FPUS+" Seats 200 in partly covered bleachers.",FPUP),
 V("Sanger West High School Aquatics Complex","Water polo, swimming and diving","Off campus, at 1850 S Fowler Ave, Fresno, CA 93727. Go to the east part of the Sanger West campus, behind Sanger West High School and John F Kennedy Middle School. Seats 250.","Not listed. The school says fans must follow Sanger Unified's posted rules on that campus."),
 V("Woodward Park","Cross country","In north Fresno, about 13.1 miles from campus. The school gives no street address here. Check the sport's schedule for each meet's location.",NLS)],
 ["Gameday parking on campus is free. Fans usually park in Lots E, F and H. Do not park at the Stonehaven Adult Living Community across Winery Ave, where cars are towed.",
  "Seating is general admission. Tickets are sold at the door, $10 for ages 18 and over and free for 17 and under. There are no advance or online sales, except at some events such as conference championships and NCAA regionals. Multi-day events and events FPU hosts for the CCAA or NCAA can have other prices.",
  "Not allowed at the school's events: coolers, lawn chairs, umbrellas, drones, noisemakers and alcohol. Strollers can be left on the concourse but not in the seating.",
  "Water polo, swimming and diving are at Sanger West, off campus. Cross country locations are on each schedule.",
  "Fresno Pacific joined the CCAA for 2026-27, so older guides may list its old conference."],False,
 [("School facilities page","https://www.fpusunbirds.com/facilities"),("Game day guide: directions, parking, tickets","https://www.fpusunbirds.com/sports/2026/11/17/gameday-at-fpu.aspx"),("Sanger West Aquatics Complex","https://www.fpusunbirds.com/facilities/sanger-west-high-school-aquatics-complex/321")])
ME="Campus address: 1000 El Camino Real, Atherton, CA 94027."
MEP=" The 2025-26 visiting team guide says there is no parking fee, but the college's parking page says campus parking needs a visitor pass from 8 a.m. to 10 p.m. every day. Follow the lot signs, and buy a pass if they say one is needed."
MEC="The Cartan Field lot (first right after turning onto Alejandra Avenue) or the main campus lot at 1000 El Camino Real."+MEP
U("menlo",[V("Haynes-Prim Pavilion","Basketball, volleyball, wrestling",ME+" Use the main campus entrance. Seats 500. Building 3 on the campus map.","The Visitor Lot (right) and Student Lot (left) just inside the main entrance at 1000 El Camino Real."+MEP),
 V("Cartan Field","Baseball",ME+" Natural grass.",MEC),
 V("Wunderlich Field","Softball, soccer",ME+" Artificial turf.","The Cartan Field lot, first right on Alejandra Avenue."+MEP),
 V("Cartan Tennis Courts","Tennis",ME+" The court name comes from the school's tennis schedule. The 2025-26 guide places the courts next to the bus parking across from Wunderlich Field.",MEC)],
 ["Parking needs checking. The school's 2025-26 visiting team guide says athletics parking has no fee. But the college's parking page says every car on campus needs a visitor pass or permit from 8 a.m. to 10 p.m., every day of the year, and visitors buy the pass online with the license plate as the permit. Follow the lot signs, and buy a pass if they say one is needed. The college's June 2026 campus map marks the Cartan Field Lot as special events only. A separate college conference-services page lists visitor parking at $6 a day, paid by QR code in the lots. No page says whether game spectators pay.",
  "Tickets: the 2025-26 guide lists $15 general admission and $10 for non-Menlo students, alumni and seniors 62 and over. The school's box office lists only basketball games. Both checkouts we opened, the Dec 12, 2026 women's game and the Jan 14, 2027 men's game, list $15 adult and $10 for seniors and children 5-17, each plus a $1 platform fee. Open your game's checkout for its current price.",
  "No outside food is allowed at events where concessions are sold, per the 2025-26 guide.",
  "Buses use the main entrance at 1000 El Camino Real and park in the bus spaces across from Wunderlich Field, next to the tennis courts.",
  "Restaurants named in the 2025-26 guide include Mountain Mike's, Cafe Barrone, Naomi, Su Hong, Dutch Goose, Celia's and Una Mas in Menlo Park and Palo Alto. Some listings may be out of date, so check before you go.",
  "Menlo joined the CCAA for 2026-27, so older guides may list its old conference."],False,
 [("Athletic facilities","https://menloathletics.com/sports/2023/1/4/5233_133173257191790416.aspx"),("Visiting team guide 2025-26 (PDF)","https://menloathletics.com/documents/2026/1/27/2025-26_Visiting_Team_Guide.pdf"),("Ticket box office","https://menloathletics.com/sports/2023/1/4/5312_133173257265174812.aspx"),("Example game checkout (Dec 12, 2026)","https://events.hometownticketing.com/boxoffice/menlo/L2VtYmVkL2V2ZW50Lzc1MD9zaW5nbGU9MQ%3D%3D"),("Campus parking","https://www.menlo.edu/life-at-menlo/transportation-parking/"),("Campus map (June 2026, PDF)","https://www.menlo.edu/wp-content/uploads/2026/06/2025-Menlo-College-Campus-Map-1.pdf"),("Conference services parking","https://www.menlo.edu/about/conference-services/information/"),("Tennis schedule","https://menloathletics.com/sports/mens-tennis/schedule"),("Maps and directions","https://www.menlo.edu/about/maps-directions/")])
SFW="On the SF State campus, 1600 Holloway Avenue, San Francisco, CA 94132."
SFP="The main parking garage on State Drive, entered off Lake Merced Boulevard. Lot 20 (levels 1-4) is open to the public 24/7, and Lot 19 (the garage roof and State Drive levels) opens to the public after 5 p.m. on weekdays and all day on weekends, per the school's PayByPhone page. Game ticket pages call the garage Lot 19/20. Pay with PayByPhone: $7.50 for 2 hours or $11.25 for the day in Lot 20, per the parking page as of December 2026."
U("san-francisco-state",[V("San Francisco Federal Credit Union Gymnasium","Basketball, volleyball, wrestling",SFW+" At the heart of campus, at Don Nasser Family Plaza.",SFP+" Current game ticket pages say Lot 6, near the gym and Cox Stadium, needs a special permit on weekdays before 5 p.m."),
 V("Cox Stadium","Soccer, track and field",SFW+" In the north part of campus, behind the gymnasium. Seats 5,565.",SFP+" Current game ticket pages say Lot 6, near the gym and Cox Stadium, needs a special permit on weekdays before 5 p.m."),
 V("SFSU Softball Field","Softball",SFW+" Along Font Boulevard, behind the Mashouf Wellness Center.",SFP),
 V("Speedway Meadow","Cross country","In Golden Gate Park, 371 Chain of Lakes Dr E, San Francisco, CA 94122. Not on campus. Home of the SF State Invitational. There is no sign for the meadow.","The meadow runs back from the parking lot on the east side of 41st Avenue / Chain of Lakes Boulevard, between MLK and JFK Drives. The lot is visible from the street.")],
 ["A valid daily or semester permit is needed in every campus lot at all times. After 5 p.m. and on weekends, all lots are open to the public, but you still need a paid permit. Pay stations were retired in June 2025, so pay with PayByPhone. Lot 20 is the school's public lot: $7.50 for 2 hours, $11.25 for the day, with daily permits expiring at midnight (rates as listed December 2026). Part of Level 4 and the roof are staff-only 7 a.m. to 5 p.m. on weekdays. The school's PayByPhone page also opens Lots 1, 2 and 6 to the public after 5 p.m. on weekdays and all day on weekends.",
  "The school says athletics has no control over parking, and rules are enforced every day.",
  "By transit, the Muni Metro M Ocean View line stops at San Francisco State University station (19th Avenue and Holloway).",
],False,
 [("Cox Stadium","https://sfstategators.com/facilities/cox-stadium/2"),("Gymnasium","https://sfstategators.com/facilities/san-francisco-federal-credit-union-gymnasium-at-don-nasser-family-plaza/30"),("Softball field","https://sfstategators.com/facilities/sfsu-softball-field/4"),("Speedway Meadow","https://sfstategators.com/facilities/speedway-meadow-at-golden-gate-park/21"),("Visitor parking and rates","https://www.sfsu.edu/departments/parking-and-transportation/visitors-and-maps"),("PayByPhone lots and hours","https://www.sfsu.edu/departments/parking-and-transportation/paybyphone"),("Game parking and transit (Dec 10, 2026 ticket page)","https://tickets.sfstategators.com/event/san-francisco-state-mens-basketball-vs-pacific-u-fs2d47"),("Hotels (admissions page)","https://www.sfsu.edu/departments/undergraduate-admissions-and-recruitment/admissions-welcome-center/visit-san-francisco"),("Campus maps and directions","https://www.sfsu.edu/student-experience/our-san-francisco-campus/campus-maps-directions"),("Parking and transportation","https://parking.sfsu.edu/")])
STW="On the Stanislaus State campus, One University Circle, Turlock, CA 95382."
U("stanislaus-state",[V("Ed & Bertha Fitzpatrick Arena","Basketball, volleyball",STW,"Lot 8, directly in front of the arena. Free on event days."),
 V("Warrior Stadium (Al Brenda Track)","Soccer, track and field",STW+" In the northeast corner of campus at Geer Road and Christoffersen Parkway.","Lot 8. Free on event days. Do not park in Lot 10, next to the Student Recreation Center."),
 V("Warrior Baseball Field","Baseball",STW,"Lot 7, across from the baseball complex entrance. Free on event days. Do not park in Lot 10."),
 V("Warrior Softball Field","Softball",STW+" Behind Fitzpatrick Arena and across from Warrior Stadium, in the northeast corner of campus. About 100 seats behind the backstop; the same school page lists total capacity as 300.","Lot 8. Free on event days. Do not park in Lot 10."),
 V("Stan State Tennis Courts","Tennis",STW+" Next to Residential Life Village III, across the street from the baseball field.","Lot 7, next to the courts. Free on event days."),
 V("Turlock Golf & Country Club","Golf","Off campus in Turlock. The school's facilities page lists it as the golf venue, and the 2026-27 schedule has the Hanny Stanislaus Invitational there. The school's facility page says it is just outside the Turlock city limits. Street address from the club's own website: 10532 N. Golf Link Rd., Turlock, CA 95380.",NLS)],
 ["Parking is free on event days in the lot the school names for each venue. For any event, do not park in Teague Park's lot, and for soccer, track and softball do not park in Lot 10.",
  "Team buses and vans for baseball and softball park along the curb on Merced Way in the spaces marked with blue signs.",
  "Hotels the school lists as preferred: Hampton Inn, Holiday Inn Express and Fairfield Inn, all in Turlock.",
  "Restaurants it lists as preferred: Dust Bowl Tap Room, Jimmy John's, Dean's Pizza, Starbucks, Latif's and Togo's, all in Turlock.",
  "The parking details come from the school's 2023-24 visitor guide. Check the lot signs for changes."],False,
 [("Facilities","https://warriorathletics.com/sports/2015/5/20/GEN_0520152355.aspx"),("Softball field","https://warriorathletics.com/sports/2015/5/21/GEN_0521152650.aspx"),("Golf schedule","https://warriorathletics.com/sports/mens-golf/schedule"),("Golf course page","https://warriorathletics.com/sports/2015/5/21/GEN_0521152901.aspx"),("Turlock Golf & Country Club website (address)","https://www.tgccmembers.com/"),("Visitor's guide","https://warriorathletics.com/sports/2023/6/27/2023-24-visitors-guide.aspx"),("Parking by venue (PDF)","https://warriorathletics.com/documents/2023/6/27/parking_info.pdf"),("Preferred dining and lodging","https://warriorathletics.com/sports/2023/6/27/dining-and-entertainment.aspx"),("Campus address","https://www.csustan.edu/")])
UMW="On the UC Merced campus, 5200 North Lake Road, Merced, CA 95343."
UMP="The Bellevue Lot. Athletics sends all event parking there, and permits are required on weekdays. Visitors buy an hourly permit for the Bellevue Lot Green Zone at the lot's pay stations (cards only)."
U("uc-merced",[V("Greg and Cathie Hostetler Court","Basketball, volleyball","Inside the Joseph Edward Gallo Recreation and Wellness Center. "+UMW+" Seats 600. The accessible drop-off is on Muir Pass.",UMP),
 V("Bobcat Field","Soccer",UMW+" On the west side of campus. Bleachers and lawn seating. The accessible drop-off is at the southwest entrance near Scholars Lot.",UMP+" Scholars Lot is only the landmark for the accessible drop-off, not the place to park."),
 V("Aquatics Center","Water polo",UMW+" Next to the Recreation Fields and the Health and Athletics Center. Enter between the two buildings.",UMP+" The school says the center is easily reached from the Bellevue Lot.")],
 ["Park in the Bellevue Lot for every athletic event, per the school's ticket site. Permits are required on weekdays. An hourly visitor permit covers the non-specially-marked spaces in the Bellevue Lot Green Zone. The parking office listed $2 for 2 hours, $4 for 4 hours, $6 for 6 hours and $10 for the day as of December 2026. Pay stations take cards only, and sales are final. The parking page lists the Bellevue Lot Green Zone permit hours as 7 a.m. to 6 p.m., Monday to Friday, and the ticket site requires permits on weekdays. Neither page lists a weekend fee.",
  "From Highway 99, the school's route to the main entrance is via Bellevue Road or Yosemite Avenue, then Lake Road and Scholars Lane.",
  "Entry rules in the school's 2023-24 visiting team guide: no alcohol, animals, bicycles or skateboards, drones, glass or metal containers, or noisemakers, and no strollers in the general seating. The campus animal policy allows service animals in public buildings. The guide does not mention that exception, so families with a service animal may want to confirm with athletics.",
  "The school's 2023-24 guide also lists more than 40 Merced restaurants; the guide is linked below.",
  "Cross country and track home sites: Not listed on the school's facilities page."],False,
 [("Hostetler Court","https://ucmercedbobcats.com/facilities/greg-and-cathie-hostetler-court/2"),("Bobcat Field","https://ucmercedbobcats.com/facilities/bobcat-field/5"),("Aquatics Center","https://ucmercedbobcats.com/facilities/aquatics-center/7"),("Event parking (ticket site)","https://tickets.ucmercedbobcats.com/section/mens-and-womens-basketball-pyxk"),("Visitor parking permits","https://taps.ucmerced.edu/permits/visitorsvendors"),("Parking hours by lot","https://taps.ucmerced.edu/permits"),("Accessible drop-offs","https://accessibility.ucmerced.edu/getting-around/athletics-recreation"),("Campus animal policy","https://access.ucmerced.edu/animal-policy"),("Visiting team guide 2023-24 (PDF)","https://ucmercedbobcats.com/documents/2024/1/19/Visiting_Team_Guide_2023-2024__1_.pdf")])
BW="On the Biola campus, 13800 Biola Avenue, La Mirada, CA 90639."
BRS="Lot R (below the soccer field) or Parking Structure S (behind the baseball field). Free."
U("biola",[V("Chase Gymnasium","Basketball, volleyball",BW+" Seats 2,400 for basketball and 1,400 for volleyball. Admission charged.",BRS),
 V("Al Barbour Field","Soccer, track and field",BW+" Built over a parking garage. Seats 500, with room for about 1,000 standing. Admission charged for soccer.",BRS),
 V("Eagles Diamond","Baseball",BW+" Seats 125. Admission charged.","Parking Structure S or Lots E, F or H. Free."),
 V("Freedom Field","Softball",BW+" In the southwest corner of campus. Admission charged.","Lot C. Free."),
 V("Biola Tennis Center","Tennis",BW,"Lot C. Free."),
 V("Lansing Pool","Swimming and diving",BW+" Just south of Chase Gymnasium. Some meets are also held at Splash! across La Mirada Blvd.","Lots R, E, F or H, or Parking Structure S. Free."),
 V("Splash! La Mirada Regional Aquatics Center","Water polo","13806 La Mirada Blvd, La Mirada, CA 90638, across the street from campus. Enter through the wide gate on the southwest corner of the pool deck.","Free parking at the facility.")],
 ["Visitor parking permits are free, per the university's vehicle regulations. Get a one-day pass at the Biola Avenue or La Mirada Blvd gatehouse when it is staffed. After hours, get one from the Communications Center in the Campus Safety building. The 2026-27 athletics guide adds that if the gates are down, you can use the intercom. Visitor permits work in spaces marked Visitor and in unmarked student spaces.",
  "Tickets: the school's ticket page lists ticket sales for volleyball and basketball (Chase Gymnasium), soccer (Al Barbour Field), baseball (Eagles Diamond) and softball (Freedom Field). It lists $12 general admission, $10 seniors, and free for children 12 and under. It lists no admission price for tennis, swimming, water polo or track. Buy online in advance or at the gate, and check your game's checkout for current options.",
  "The 2026-27 visiting team guide also mentions a teen price, but the Dec 14, 2026 basketball checkout shows no teen option, only general, senior, child 0-12 and Biola community tickets.",
  "Biola students, staff, faculty and alumni get in free to regular-season home games. Enter the Biola ID number when reserving online and bring the ID to the gate.",
  "Do not park in red zones or reserved spaces. Buses drop off and park in the bus zone between Lot R and Parking Structure S, alongside Lansing Pool.",
  "Restaurants named in the 2026-27 guide: Chick-fil-A, In-N-Out and The Habit in La Mirada, Panera Bread in La Mirada, and Jersey Mike's and Red Robin in La Habra.",
  "Cross country home site: Not listed on the school's facilities page."],False,
 [("Ticket information","https://athletics.biola.edu/tickets"),("Visitor parking permits (university)","https://www.biola.edu/campus-safety/vehicle"),("Example checkout (Dec 14, 2026 basketball)","https://biola.universitytickets.com/w/event.aspx?id=2152"),("Visiting team guide 2026-27 (PDF)","https://athletics.biola.edu/documents/2026/8/12/26-27_Visiting_Team_Guide.pdf"),("Chase Gymnasium","https://athletics.biola.edu/facilities/chase-gymnasium/2"),("Al Barbour Field","https://athletics.biola.edu/facilities/al-barbour-field/3"),("Splash! Aquatics Center","https://athletics.biola.edu/facilities/splash-la-mirada-regional-aquatics-center/13"),("Local accommodations (university)","https://www.biola.edu/about/accommodations")])
U("concordia-irvine",[V("CU Arena","Basketball, volleyball, stunt","On the Concordia campus in Irvine.","The Visitor/Student Lot, reached from Concordia East."),V("Golden Eagles Field","Baseball",None,"The Visitor/Student Lot."),V("Golden Eagles Stadium","Softball",None,"The Visitor/Student Lot."),V("Golden Eagles Field (soccer and track)","Soccer, track and field, lacrosse",None,"The Visitor/Student Lot."),V("OC Great Park","Beach volleyball","Off campus in Irvine.",NLS)],
 ["From the 405, the school's route is the University/Jeffrey exit south, left on Ridgeline, then right on Concordia East.","The school's visitor guide does not mention parking permits or fees, so read the lot signs."],False,
 [("Visitors guide","https://cuigoldeneagles.com/sports/2015/5/14/Visitors_Guide.aspx")])
DC="The Conlan Center lot at Grand and Acacia Avenues. The 2023-24 athletics guide says parking here is free for athletics events, and the university's September 2026 map marks this lot (Grand Ave. Lot at Forest Meadows) as unrestricted student and general parking."
DA="The lot at Grand and Belle Avenues. The 2023-24 athletics guide says parking here is free for athletics events. The university's September 2026 map shows spaces on that side marked free with time restrictions, so check the signs for limits."
DAC="At the John F. Allen Athletics Complex, 890 Belle Avenue, San Rafael, CA 94901."
U("dominican",[V("Conlan Recreation Center","Basketball, volleyball","1475 Grand Avenue, San Rafael, CA 94901. Seats over 1,000.",DC),
 V("Kennelly Field","Soccer, lacrosse",DAC+" Turf field with home and away bleachers.",DA),
 V("Penguin Field","Softball",DAC,DA),
 V("Castellucci Family Tennis Center","Tennis",DAC+" Six courts with a viewing area.",DA)],
 ["Dominican's two venue sites have different addresses and lots. Check the schedule, then set your map to the Conlan Center (1475 Grand Ave) or the Allen Complex (890 Belle Ave).",
  "Restaurants named in the guide include Sol Food, San Rafael Joe's, Celia's, Taqueria San Jose, Yet Wah and Phyllis Giant Burgers in San Rafael.",
  "Parking: the Conlan Center lot is confirmed as unrestricted general parking on the university's September 2026 map. For the Belle Avenue lot, the map marks nearby spaces free with time restrictions, and the 2023-24 athletics guide says parking is free for athletics events, so check the posted time limits.",
  "The visitor guide is dated 2023-24, so rates and listings may have changed."],False,
 [("Directions","https://dominicanathletics.com/sports/2012/12/17/GEN_1217120017"),("Special “Penguin” Hotel Rate","https://dominicanathletics.com/sports/2016/11/10/special-penguin-hotel-rate"),("Visitor guide 2023-24 (PDF)","https://dominicanathletics.com/documents/2021/8/5/visitorsGuide-2324.pdf"),("Campus parking map (Sept 2026, PDF)","https://www.dominican.edu/sites/default/files/2026-09/dominican-university-campus-map.pdf"),("Kennelly Field","https://dominicanathletics.com/facilities/kennelly-field/10"),("Penguin Field","https://dominicanathletics.com/facilities/penguin-field/128"),("Tennis center","https://dominicanathletics.com/facilities/castellucci-family-tennis-center/12")])
PLW="On the Point Loma campus, 3900 Lomaland Drive, San Diego, CA 92106. The entrance is at the top of the hill on Lomaland Drive."
PLP="Not listed for athletic events. Every car on campus needs a valid permit. The Welcome Center at the Lomaland Drive entrance issues one-day visitor permits, and an older athletics page says free passes are at the main entrance information booth, so ask there."
U("point-loma",[V("Golden Gymnasium","Basketball, volleyball",PLW+" Seats 1,750.",PLP),
 V("Carroll B. Land Stadium","Baseball",PLW+" On the ocean cliffs.",PLP),
 V("PLNU Soccer Field","Soccer",PLW,PLP),
 V("PLNU Tennis Courts","Tennis",PLW+" Six courts.",PLP),
 V("PLNU Track and Field","Track and field",PLW,PLP)],
 ["Every car on the Point Loma campus needs a valid permit, and cars without one can be cited or towed. The school's parking page gives the Welcome Center one-day permit (at the Lomaland Drive entrance) for guests visiting students or on university business. The parking page does not say how game spectators get a permit. An older athletics Visitor's Guide page says free parking passes are available at the main entrance information booth. That page is undated and its $5 admission price disagrees with the current ticket page, so ask at the Welcome Center to confirm.",
  "Bag policy for some events, such as tournament basketball games: all bags can be searched, and only bags 12 by 6 by 12 inches or smaller are allowed. No backpacks, and there is no bag check. Pets are not allowed, except trained service animals.",
  "There is no bus parking on campus. Buses must stop at the Welcome Center for directions to the loading area, then leave and come back.",
  "The city lot on Lomaland Drive is run by the City of San Diego and has a four-hour limit.",
  "From I-5 or I-8, the school's route is Rosecrans (Highway 209) south, right on Canon Street, left on Catalina Boulevard, then right on Lomaland Drive.",
  "Point Loma's admissions visit page names a partnership with Bartell Hotels for visiting families. See Staying over above."],False,
 [("Directions","https://plnusealions.com/sports/2010/8/2/GEN_0802103747.aspx"),("Parking and driving","https://www.pointloma.edu/offices/public-safety/parking-driving"),("Golden Gymnasium","https://plnusealions.com/facilities/golden-gymnasium/6"),("Tennis courts","https://plnusealions.com/facilities/plnu-tennis-courts/9"),("Event bag policy","https://www.pointloma.edu/offices/public-safety/safety-security-policies-plnu-events"),("Admissions visit page (Bartell Hotels)","https://www.pointloma.edu/undergraduate/visit"),("Athletics Visitor's Guide page (older, undated)","https://plnusealions.com/sports/2010/8/12/GEN_0812105419.aspx?tab=visitorsguidesponsors")])
JE="2121 University Ave, Rocklin, CA 95765."; JP="The back lot, past the on-campus apartments."
U("jessup",[V("Warrior Arena","Basketball, volleyball, stunt",JE,JP),V("Warrior Field",None,JE,JP),V("McBean Park","Check the schedule for which games are here.","Off campus, per the school. Lincoln, CA.",NLS),V("Foskett Regional Park","Check the schedule for which games are here.","Off campus. Lincoln, CA.",NLS)],
 ["Jessup teams play in both Rocklin and Lincoln. Check the venue on the schedule."],False,
 [("Directions","https://jessupathletics.com/sports/2015/8/26/Directions.aspx"),("Warrior Arena","https://jessupathletics.com/facilities/warrior-arena/7")])
VP="Campus lots with a $5 day pass from the Passport app. Signs at each lot show the lot number to enter."
U("vanguard",[V("Freed Center for Leadership & Service","Indoor sports, including volleyball","Campus address: 55 Fair Drive, Costa Mesa, CA 92626. Bleachers seat 1,100.",VP),V("Dean Harvey Field",None,None,VP),V("VU Softball Field","Softball",None,VP+" The school says parking near the ball fields is at your own risk."),V("VU Soccer Complex","Soccer",None,VP),V("Huntington State Beach","Beach volleyball","On the sand at Brookhurst Street, Huntington Beach. Not on campus.",NLS)],
 ["Park only in painted stalls. Visitor stalls need a visitor permit.","Parking on Vanguard Way is limited on Thursday mornings for street sweeping."],False,
 [("Parking information","https://vanguardlions.com/sports/2023/1/3/2946_133172544571745905.aspx")])
WM="Westmont campus, 955 La Paz Road, Santa Barbara, CA 93108."
WMP="Not listed by the school for athletic events."
U("westmont",[V("Hugh R. Murchison Gymnasium","Basketball, volleyball",WM,WMP),V("Thorrington Field","Soccer",WM,WMP),V("Russell Carr Field","Baseball",WM,WMP),V("Westmont Track","Track and field",WM,WMP),
 V("Abbott Tennis Courts","Tennis",WM,WMP),V("Tom and Meg Names Aquatic Center","Women's swimming",WM,WMP)],
 ["The school's vehicle rules say visitors receive a written notice on the windshield, which serves as a temporary parking pass, and that traffic officers issue temporary passes. Do not park at a red curb, on lawns or landscaping, or anywhere not marked as a parking stall.",
  "The school's directions use the Cold Springs entrance, reached from Cold Spring Road. It says the Hermosillo Road exit is not recommended for buses.",
  "Event parking is not listed on the school's pages, and its campus map shows parking lots without names.",
  "Tickets, per the school's ticket page in December 2026 (regular season, plus a processing fee): $12 general admission, $8 seniors 65 and over, $6 college and high school students with ID, and free under 12. They are sold for soccer, volleyball, basketball and baseball. Postseason prices vary.",
  "Cross country: the 2026 schedule has no home meets. Meets were away, for example the UC Santa Barbara Invitational at Mission Club Golf Course in Lompoc. Check the schedule for each meet's site."],False,
 [("Athletic facilities","https://athletics.westmont.edu/sports/2024/7/19/westmont-athletic-facilities-test.aspx"),("Directions","https://athletics.westmont.edu/sports/2016/11/22/directions.aspx"),("Vehicle regulations","https://www.westmont.edu/physical-plant/campus-safety/vehicle-regulations"),("Lodging","https://athletics.westmont.edu/sports/2016/11/23/lodging.aspx"),("Cross country schedule","https://athletics.westmont.edu/sports/mens-cross-country/schedule"),("Tickets","https://athletics.westmont.edu/sports/2021/3/10/tickets.aspx"),("Campus map (PDF)","https://athletics.westmont.edu/documents/2026/5/13/2024_Campus_Map.pdf"),("Campus address","https://www.westmont.edu/terms-and-conditions"),("Campus map","https://www.westmont.edu/westmont-campus-map")])
STN={"WA":"Washington","OR":"Oregon","ID":"Idaho","CA":"California"}
CONF={"NWC":"Northwest Conference","SCIAC":"SCIAC","C2C":"Coast-to-Coast","GNAC":"GNAC","CCAA":"CCAA","PW":"PacWest"}
DIV={"NWC":"D3","SCIAC":"D3","C2C":"D3","GNAC":"D2","CCAA":"D2","PW":"D2"}
DN={"D2":"Division II","D3":"Division III"}
for x in S:
    x["st"]=x["city"][-2:]; x.setdefault("basic",False); x.setdefault("conf","C2C" if x["slug"]=="uc-santa-cruz" else ("SCIAC" if x["st"]=="CA" else "NWC")); x["div"]=DIV[x["conf"]]
STREAM={"NWC":"Home games stream on FloCollege (paid subscription), the conference's exclusive streaming partner since fall 2025.",
"SCIAC":"SCIAC games stream through FloSports (paid subscription), the conference's exclusive media partner since 2024-25. Hosts may post free replays after 72 hours.",
"C2C":"Check the school's schedule page for the stream link for each game.",
"GNAC":"GNAC home games stream on the GNAC Network (pay per view). Check the school's schedule for the link.",
"CCAA":"Check the school's schedule page for the stream link for each game.",
"PW":"Check the school's schedule page for the stream link for each game."}
e=html.escape; q=urllib.parse.quote_plus
HERE=os.path.dirname(os.path.abspath(__file__))
CSS=open(os.path.join(HERE,'style.css')).read()
BASIC='<p class="basic"><b>Partial listing.</b> Some venues, addresses or parking details are still missing here, so check the school\'s links at the bottom before you go.</p>'
KNOWN=["Basketball","Volleyball","Football","Baseball","Softball","Soccer","Lacrosse","Track and field","Cross country","Tennis","Wrestling","Stunt","Water polo","Swimming and diving","Beach volleyball"]
def toks(sp):
    first=sp.split(".")[0]; out=[]
    for t in first.split(","):
        t=t.strip().lower().replace("women's ","").replace("men's ","")
        t={"track meets":"track and field"}.get(t,t)
        for k in KNOWN:
            if t==k.lower() and k not in out: out.append(k)
    return out
DEST={}  # optional per-venue Directions destinations (off-campus venues with a sourced street address)
DEST[("cal-poly-humboldt","Beau Pre Golf Club")]="1777 Norton Road, McKinleyville, CA"
DEST[("stanislaus-state","Turlock Golf & Country Club")]="10532 N. Golf Link Rd., Turlock, CA 95380"
DEST[("pacific-lutheran","Sparks Stadium")]="601 7th Ave SW, Puyallup, WA 98371"
DEST[("jessup","McBean Park")]="65 McBean Park Drive, Lincoln, CA 95648"
DEST[("jessup","Foskett Regional Park")]="1911 Finney Way, Lincoln, CA 95648"
DEST[("vanguard","Huntington State Beach")]="Huntington State Beach, Brookhurst Street, Huntington Beach, CA"
STAY={}  # HQ-HOTELS-1218-A private draft: per-school lodging paragraph shown in "Staying over" (trusted HTML, links included)
# HQ-CA-LINKS-1218: Booking city pages for slugs whose Booking search landed on the wrong place; all other slugs keep the search link.
# GB-63 (William approved Dec 19, 2026 11:29 PM and 11:31 PM PT): extra hotel links for the off-campus city named on 4 guides.
EXTRA_HOTELS={"cal-poly-humboldt":["McKinleyville, CA","Eureka, CA"],"jessup":["Lincoln, CA"],"pacific-lutheran":["Puyallup, WA"],"vanguard":["Huntington Beach, CA"]}
HOTEL_HREF={"menlo":"https://www.booking.com/city/us/atherton.html","biola":"https://www.booking.com/city/us/la-mirada.html"}
STAY["saint-martins"]='The school&#x27;s 2025-26 visitor guide lists these hotels in Lacey and Olympia: DoubleTree by Hilton Olympia Downtown Capitol District (the guide calls it the GNAC preferred hotel), Holiday Inn Express, Hampton Inn &amp; Suites, La Quinta Inn, Candlewood Suites, Ramada and Comfort Inn. That&#x27;s the school&#x27;s list, not ours. See the <a href="https://smusaints.com/documents/2025/10/3/Visitor_Guide_2025-2026.pdf" target="_blank" rel="noopener" style="text-decoration:underline">visitor guide 2025-26 (PDF)</a>, or search below.'
STAY["western-oregon"]='Places to stay named on the school&#x27;s admissions visit page (the school&#x27;s list, not ours): The Independence Hotel (the page gives discount code WOUFAM), The College Inn and MaMere&#x27;s Guest House, all within 10 minutes of campus. See the school&#x27;s <a href="https://wou.edu/admission/visit/" target="_blank" rel="noopener" style="text-decoration:underline">admissions visit page</a> for its links to each place, or search below.'
STAY["northwest-nazarene"]='The school&#x27;s visiting team guide names Fairfield Inn and Suites in Nampa as the GNAC preferred hotel. The same guide also lists Hampton Inn &amp; Suites, Holiday Inn Express &amp; Suites and Best Western Plus Peppertree Nampa Civic Center Inn in Nampa. That&#x27;s the school&#x27;s list, not ours. See the <a href="https://nnusports.com/sports/2026/10/22/visiting-team-guide.aspx" target="_blank" rel="noopener" style="text-decoration:underline">visiting team guide</a>, or search below.'
STAY["menlo"]='The 2025-26 guide names the Courtyard Redwood City and SpringHill Suites Belmont-Redwood Shores as the official hotels of Menlo Athletics. The guide puts Redwood City about 3 miles from campus. See the <a href="https://menloathletics.com/documents/2026/1/27/2025-26_Visiting_Team_Guide.pdf" target="_blank" rel="noopener" style="text-decoration:underline">visiting team guide 2025-26 (PDF)</a>, or search below.'
STAY["san-francisco-state"]='The school&#x27;s admissions page lists hotels near direct train lines to campus: Becks Motor Lodge, Courtyard San Francisco Union Square, Parker Guesthouse and San Francisco Proper. It also lists 11 more San Francisco hotels. The page says the list is for information only and is not an endorsement. See the school&#x27;s <a href="https://www.sfsu.edu/departments/undergraduate-admissions-and-recruitment/admissions-welcome-center/visit-san-francisco" target="_blank" rel="noopener" style="text-decoration:underline">Visit San Francisco page</a>, or search below.'
STAY["biola"]='The school&#x27;s 2026-27 visiting team guide names the Hilton Buena Park-Anaheim as its hotel. The university&#x27;s local accommodations page lists six hotels within six miles of campus, including that Hilton, plus Holiday Inn – La Mirada, Residence Inn by Marriott – La Mirada, Hampton Inn &amp; Suites – Buena Park, La Quinta Inn &amp; Suites La Habra and Sheraton Cerritos Hotel. That page says the list does not reflect an endorsement. See the <a href="https://athletics.biola.edu/documents/2026/8/12/26-27_Visiting_Team_Guide.pdf" target="_blank" rel="noopener" style="text-decoration:underline">visiting team guide 2026-27 (PDF)</a> and the university&#x27;s <a href="https://www.biola.edu/about/accommodations" target="_blank" rel="noopener" style="text-decoration:underline">local accommodations page</a>, or search below.'
STAY["dominican"]='Dominican athletics&#x27; Special “Penguin” Hotel Rate page lists hotel partners and Dominican University rates at Embassy Suites by Hilton San Rafael Marin County, Best Western PLUS Novato Oaks Inn, Corte Madera Inn, Courtyard San Francisco Larkspur Landing/Marin County and Courtyard Novato Marin/Sonoma. That&#x27;s the school&#x27;s list, not ours. Ask the hotel whether the rate still applies before you book. See the <a href="https://dominicanathletics.com/sports/2016/11/10/special-penguin-hotel-rate" target="_blank" rel="noopener" style="text-decoration:underline">Special “Penguin” Hotel Rate page</a>, or search below.'
STAY["westmont"]='The athletics lodging page names no hotels in its text, but it links to two: the Ramada by Wyndham Santa Barbara (4770 Calle Real, Santa Barbara) and Best Western hotel 05425, which Best Western lists as the Best Western Plus Carpinteria Inn in Carpinteria. See the school&#x27;s <a href="https://athletics.westmont.edu/sports/2016/11/23/lodging.aspx" target="_blank" rel="noopener" style="text-decoration:underline">lodging page</a>, or search below.'
STAY["point-loma"]='Point Loma&#x27;s admissions visit page names a partnership with Bartell Hotels for visiting families, with discounted rates and part of the room cost going to student scholarships. That&#x27;s the school&#x27;s partner, not ours. Ask the hotel about the rate before you book. See the school&#x27;s <a href="https://www.pointloma.edu/undergraduate/visit" target="_blank" rel="noopener" style="text-decoration:underline">admissions visit page</a>, or search below.'
STAY["uc-merced"]='The school&#x27;s 2023-24 visiting team guide recommends the Holiday Inn Express &amp; Suites Merced. That&#x27;s the school&#x27;s list, not ours. See the <a href="https://ucmercedbobcats.com/documents/2024/1/19/Visiting_Team_Guide_2023-2024__1_.pdf" target="_blank" rel="noopener" style="text-decoration:underline">visiting team guide 2023-24 (PDF)</a>, or search below.'
def school(s,home):
    v=""
    allsp=[]
    for n,sp,where,park in s["venues"]:
        dest=q(DEST.get((s["slug"],n), f'{n.split(",")[0]} {s["full"]} {s["city"]}'))
        tk=toks(sp); allsp+=[t for t in tk if t not in allsp]
        v+=f'<article class="venue" data-sports="{"|".join(tk)}" data-venue="{e(n)}" data-where="{e(where)}" data-park="{e(park)}" data-sport="{e(sp)}"><p class="sport">{e(sp)}</p><h3>{e(n)}</h3><dl><dt>Where</dt><dd>{e(where)}</dd><dt>Park</dt><dd>{e(park)}</dd></dl><p class="acts"><a class="go" href="https://www.google.com/maps/dir/?api=1&destination={dest}" target="_blank" rel="noopener">Directions</a><button class="share" type="button">Copy for the group chat</button><span class="copied" role="status"></span></p></article>'
    allsp=[k for k in KNOWN if k in allsp]
    picker=('<div class="pick" role="group" aria-label="Choose your sport"><span class="pl">I am going to</span><button class="sp on" type="button" data-s="">Any sport</button>'+"".join(f'<button class="sp" type="button" data-s="{k}">{k}</button>' for k in allsp)+'</div>') if len(allsp)>1 else ""
    heads=f'<p class="headsup"><b>Before you go.</b> {e(s["notes"][0])}</p>' if not s["basic"] else ""
    rest=s["notes"] if s["basic"] else s["notes"][1:]
    notes="".join(f"<li>{e(x)}</li>" for x in rest)
    gtk=f'<h2>Good to know</h2><ul class="notes">{notes}</ul>' if rest else ""
    sp=SPONSORS.get(s["slug"],[])
    spons=('<h2>Local sponsors</h2><div class="venues">'+"".join(f'<article class="venue spon"><p class="sport">Sponsored · {e(x["kind"])}</p><h3>{e(x["name"])}</h3><p>{e(x["line"])}</p><a class="go" href="{e(x["url"])}" target="_blank" rel="sponsored noopener">Visit {e(x["name"])}</a></article>' for x in sp)+'</div><p class="sponote">Sponsors pay to appear here. They do not write or change the guide.</p>') if sp else f'<p class="sponote">Own a hotel or restaurant near {e(s["name"])}? <a href="{"#advertise" if home.startswith("#") else home+"advertise/"}">Sponsor this page</a>.</p>'
    ad=f'<aside class="ad"><p class="sport">Advertisement</p>{AD_SNIPPET}</aside>' if ADS_ON else ""
    src="".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' for t,u in s["src"])
    city=q(s["city"])
    hotel_href=HOTEL_HREF.get(s["slug"], f"https://www.booking.com/searchresults.html?ss={city}")
    return f'''<div class="spg" data-school="{e(s["name"])}"><a class="back" href="{home}">All schools</a>
<header class="sh"><p class="exit">Visiting</p><h1>{e(s["name"])}</h1><p class="sub">{e(s["full"])} {e(s["nick"])}</p><p class="chips"><span class="chip st">{STN[s["st"]]}</span><span class="chip">{e(s["city"])}</span><span class="chip">{CONF[s["conf"]]}</span><span class="chip">{DN[s["div"]]}</span></p>{'<p class="stayjump" style="margin:14px 0 0"><a class="btn alt" href="#stay">Staying over: hotels</a></p>'}{BASIC if s["basic"] else ""}</header>
{heads}<h2>Venues and parking</h2>{picker}<div class="venues">{v}</div>
<div class="two"><section id="stay"><h2>Staying over</h2><p>Book close to the venue you are actually going to. Some sports play off campus.</p>{f'<p class="stay">{STAY[s["slug"]]}</p>' if s["slug"] in STAY else ""}
<p class="btns"><a class="btn hotel" data-city="{e(s["city"])}" href="{e(hotel_href)}" target="_blank" rel="noopener">Hotels in {e(s["city"].split(",")[0])}</a>
{"".join(chr(10)+f'<a class="btn hotel" data-city="{e(c)}" href="https://www.booking.com/searchresults.html?ss={q(c)}" target="_blank" rel="noopener">Hotels in {e(c.split(",")[0])}</a>' for c in EXTRA_HOTELS.get(s["slug"],[]))+(chr(10) if EXTRA_HOTELS.get(s["slug"]) else "")}<a class="btn alt" href="https://www.google.com/maps/search/?api=1&query={q("restaurants near "+s["full"]+" "+s["city"])}" target="_blank" rel="noopener">Food near campus</a></p></section>
<section><h2>Can't make the trip?</h2><p>{STREAM[s["conf"]]}</p><p class="btns">{'<a class="btn alt" href="https://www.flocollege.com" target="_blank" rel="noopener">FloCollege</a> ' if s["conf"] in("NWC","SCIAC") else ''}<a class="btn alt" href="{s["site"]}" target="_blank" rel="noopener">{e(s["nick"])} schedule</a></p></section></div>
{gtk}
{spons}{ad}
<section class="src"><h2>Where this comes from</h2><p>Checked {CHECKED} against the school's own pages. Schools change parking and prices without notice, so confirm before a long drive.</p><ul>{src}</ul></section></div>'''
def home(link):
    groups=""
    for st in ("WA","OR","ID","CA"):
        L=sorted([x for x in S if x["st"]==st],key=lambda x:x["name"])
        rows="".join(f'<a class="row" data-slug="{x["slug"]}" data-name="{e(x["name"])}" data-conf="{x["conf"]}" data-div="{x["div"]}" data-q="{e((x["name"]+" "+DN[x["div"]]+" "+x["div"]+" "+x["full"]+" "+x["nick"]+" "+x["city"]+" "+STN[st]+" "+CONF[x["conf"]]).lower())}" href="{link(x)}"><span class="n">{e(x["name"])}</span><span class="c">{e(x["city"])} · {e(x["nick"])}</span><span class="k">{CONF[x["conf"]]} · {x["div"]}</span><span class="a" aria-hidden="true">&rarr;</span></a>' for x in L)
        groups+=f'<section class="state" data-state="{st}"><h3 class="sth"><span>{STN[st]}</span><span class="cnt">{len(L)} {"school" if len(L)==1 else "schools"}</span></h3><nav class="board">{rows}</nav></section>'
    chips='<button class="fc on" type="button" data-c="">All conferences</button>'+"".join(f'<button class="fc" type="button" data-c="{k}">{v}</button>' for k,v in CONF.items())
    divs='<button class="fd on" type="button" data-d="">All divisions</button><button class="fd" type="button" data-d="D2">Division II</button><button class="fd" type="button" data-d="D3">Division III</button>'
    return f"""<header class="hero"><p class="exit">Division II and III · Washington · Oregon · Idaho · California</p><h1>Know where to park before you leave the driveway.</h1>
<p class="sub">Away-game guides for parents and fans: which gym or field, where visitors park, where to stay and how to watch from home.</p></header>
<ul class="trust"><li><b>{len(S)}</b> schools</li><li>Every fact linked to the <b>school's own page</b></li><li>Checked <b>{CHECKED}</b></li></ul>
<section class="mine"><label for="team">Which team are you following?</label><select id="team"><option value="">Pick your team to see its away trips</option>{"".join(f'<option value="{x["slug"]}">{e(x["name"])}</option>' for x in sorted(S,key=lambda x:x["name"]))}</select>
<div id="trips" hidden><h2 id="tripsh"></h2><nav class="board" id="tripsb"></nav><p class="sponote">These are the other schools in your team's conference. <button class="linkb" id="clearteam" type="button">Change team</button></p></div></section>
<div class="finder"><label class="sr" for="q">Search for a school</label><input id="q" type="search" placeholder="Search a school, city or mascot" autocomplete="off">
<div class="fcs" role="group" aria-label="Choose a division">{divs}</div><div class="fcs" role="group" aria-label="Choose a conference">{chips}</div><p class="count" id="count" role="status">{len(S)} schools</p></div>
<div id="groups">{groups}</div><p class="none" id="empty" hidden>No school matches that search. Try a city or a shorter name.</p>
<section class="why"><h2>Why this exists</h2><p>Every school posts this information somewhere different, and some pages are years old. We read each one, put the parts a visiting family needs in the same order, and link the source so you can check it.</p></section>"""
PRIVT=None
def _privt():
    t=PRIV.replace("ADSPRIV",'<h2>Advertising</h2><p>Some pages show ads from an advertising network. That network and its partners may use cookies or similar technology to show and measure ads, under their own privacy policies.</p>' if ADS_ON else "")
    if ADS_ON: t=t.replace("Nothing. The site has no accounts, no forms, no comments and no analytics, and it sets no cookies of its own.","We do not ask for or store your personal information. The site has no accounts, no forms and no comments. Ads on the site are described below.")
    return t
def foot(about,priv,terms=None):
    terms=terms or priv.replace('privacy','terms')
    return f'''<footer><p><b>The Visiting Section</b> is an independent fan guide. It is not affiliated with or endorsed by any conference, the NCAA or any school.</p><p class="aff" hidden>Some hotel links earn us a commission at no cost to you.</p><p class="fix" hidden>Spot something out of date? Email <span class="em"></span>.</p><p><a href="{priv.replace('privacy','advertise')}">Advertise</a> · <a href="{about}">About and how we earn</a> · <a href="{priv}">Privacy</a> · <a href="{terms}">Terms and disclaimer</a></p></footer>'''
ABOUT='''<a class="back" href="HOME">All schools</a><header class="sh"><p class="exit">About</p><h1>About this guide</h1></header>
<div class="prose"><h2>What it is</h2><p>The Visiting Section is a free guide for parents and fans travelling to small-college games. Each school page shows which gym or field each sport uses, where visitors park, and how to watch from home.</p>
<h2>Where the facts come from</h2><p>We read each school's own athletics and visitor pages and link them at the bottom of every guide, with the date we last checked. If a school does not publish something, the page says "Not listed" instead of guessing. Pages marked "Partial listing" are still missing some details.</p>
<h2>How we earn</h2><p>The site is free. Some hotel links are affiliate links, which means we may earn a commission if you book through them, at no extra cost to you. Local businesses can also pay for a spot on a school's page. Those spots are always labeled \"Sponsored\" and sponsors never write or change the guide. Schools and conferences do not pay to be listed, and nothing here is sponsored by them.</p>
<h2>Who runs it</h2><p>The Visiting Section is independent. It is not affiliated with or endorsed by any school, any conference or the NCAA, and it does not use their logos.</p>
<h2>Corrections</h2><p>Schools change parking, prices and venues without notice. Always confirm on the school's site before a long drive. <span class="fix" hidden>If you spot something out of date, email <span class="em"></span>.</span></p></div>'''
ADV='''<a class="back" href="HOME">All schools</a><header class="sh"><p class="exit">Advertise</p><h1>Reach visiting families</h1></header>
<div class="prose"><h2>Who reads this</h2><p>Parents and fans planning a trip to a small-college game. They are deciding where to park, where to eat and where to stay near one specific campus, usually a few days before they arrive.</p>
<h2>What a sponsor gets</h2><p>A spot on one school's page, shown under the guide, with your business name, one sentence and a link to your site. A hotel can mention a visiting-family rate. A restaurant can mention game-day hours.</p>
<h2>The rules</h2><p>Every sponsor spot is labeled "Sponsored". Sponsors do not write, change or remove anything in the guide itself, and a sponsor is never presented as the school's choice. We limit each school page to a small number of sponsors.</p>
<h2>How to start</h2><p class="fix" hidden>Email <span class="em"></span> with your business name and the school you are near, and we will send current rates.</p><p class="nofix">Sponsor sign-ups open soon.</p></div>'''
TERMS='''<a class="back" href="HOME">All schools</a><header class="sh"><p class="exit">Terms</p><h1>Terms and disclaimer</h1></header>
<div class="prose"><h2>Information only</h2><p>The Visiting Section is a free guide offered as general information. We work to keep it accurate, but venues, parking rules, prices, schedules and streams change, and some school pages we rely on are out of date. Always confirm details with the school before you travel.</p>
<h2>No guarantee</h2><p>The site is provided as it is, with no promise that it is complete, current or free of mistakes. You use it at your own risk. To the extent the law allows, The Visiting Section is not responsible for costs or problems that come from relying on it, including parking tickets, towing, missed games or travel bookings.</p>
<h2>Not official</h2><p>The Visiting Section is independent. It is not affiliated with, sponsored by or endorsed by any school, any conference or the NCAA. School, team and conference names belong to their owners and are used here only to identify them. The site does not use their logos.</p>
<h2>Links and bookings</h2><p>Links to hotels, maps, streams and school sites open other companies' websites. We do not control them and are not responsible for their content, prices or services. Any booking or purchase is between you and that company. Some hotel links are affiliate links, which may earn us a commission at no extra cost to you.</p>
<h2>Follow posted rules</h2><p>Signs, staff directions and school policies at a venue always come before anything on this site.</p>
<h2>Changes</h2><p>These terms may be updated as the site changes. Using the site means you accept the current version.</p></div>'''
PRIV='''<a class="back" href="HOME">All schools</a><header class="sh"><p class="exit">Privacy</p><h1>Privacy</h1></header>
<div class="prose"><h2>What we collect</h2><p>Nothing. The site has no accounts, no forms, no comments and no analytics, and it sets no cookies of its own. The search box works inside your browser and what you type is not sent anywhere.</p>
<h2>Services the pages use</h2><p>The pages load their fonts from Google Fonts, so Google receives a standard request from your browser. The company that hosts the site keeps ordinary server logs.</p>
<h2>Links to other sites</h2><p>Hotel, map, streaming and school links open other companies' websites, which have their own privacy policies. A hotel link may tell the booking site that you came from The Visiting Section.</p>
ADSPRIV<h2>Changes</h2><p>If the site ever adds analytics, email sign-ups or anything else that collects information, this page will be updated first.</p></div>'''
JS='''<script>
/* OWNER SETTINGS */
const CONFIG={HOTEL_AFFILIATE_ID:"",CONTACT_EMAIL:"william@riseallstar.com",SITE_URL:"__SITE_URL__"}; // affiliate id once approved; contact email; SITE_URL = the public address, added to copied messages
if(CONFIG.HOTEL_AFFILIATE_ID){document.querySelectorAll("a.hotel").forEach(a=>a.href+="&aid="+encodeURIComponent(CONFIG.HOTEL_AFFILIATE_ID));document.querySelectorAll(".aff").forEach(x=>x.hidden=false)}
if(CONFIG.CONTACT_EMAIL){document.querySelectorAll(".em").forEach(x=>x.textContent=CONFIG.CONTACT_EMAIL);document.querySelectorAll(".fix").forEach(x=>x.hidden=false);document.querySelectorAll(".nofix").forEach(x=>x.hidden=true)}

function LS(k,v){try{if(v===undefined)return localStorage.getItem(k);v===null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){return null}}
document.querySelectorAll(".spg").forEach(pg=>{const cards=[...pg.querySelectorAll(".venue")];
pg.querySelectorAll(".sp").forEach(b=>b.addEventListener("click",()=>{const k=b.dataset.s;pg.querySelectorAll(".sp").forEach(x=>{x.classList.toggle("on",x===b);x.setAttribute("aria-pressed",x===b)});const has=(c,k)=>(c.dataset.sports||"").split("|").includes(k);const any=!!k&&cards.some(c=>has(c,k));cards.forEach(c=>{c.hidden=!!k&&(any?!has(c,k):!!c.dataset.sports)})}));
cards.forEach(c=>{const btn=c.querySelector(".share");if(!btn)return;btn.addEventListener("click",async()=>{const txt=vsShare(c);const out=c.querySelector(".copied");try{await navigator.clipboard.writeText(txt);out.textContent="Copied. Paste it in your chat."}catch(e){out.textContent="Could not copy on this device."}})})});
function vsShare(c){const pg=c.closest(".spg");const sel=pg.querySelector(".sp.on");const sport=sel&&sel.dataset.s?sel.dataset.s:"";const d=c.dataset;const url=CONFIG.SITE_URL?"\\n"+CONFIG.SITE_URL:"";return pg.dataset.school+(sport?" "+sport.toLowerCase():"")+": "+d.venue+".\\nWhere: "+d.where+"\\nPark: "+d.park+"\\n(from The Visiting Section. Confirm with the school before you go.)"+url}
window.vsShare=vsShare;
const T=document.getElementById("team");if(T){const all=[...document.querySelectorAll("#groups .row")];
function trips(){const slug=LS("vs-team")||"";T.value=slug;const me=all.find(r=>r.dataset.slug===slug);const box=document.getElementById("trips");if(!me){box.hidden=true;return}
const b=document.getElementById("tripsb");b.textContent="";all.filter(r=>r.dataset.conf===me.dataset.conf&&r!==me).forEach(r=>{const c=r.cloneNode(true);c.hidden=false;b.appendChild(c)});
document.getElementById("tripsh").textContent="Away trips for "+me.dataset.name+" families";box.hidden=false}
T.addEventListener("change",()=>{LS("vs-team",T.value||null);trips()});document.getElementById("clearteam").addEventListener("click",()=>{LS("vs-team",null);trips();T.focus()});trips()}
const Q=document.getElementById("q");if(Q){let conf="",div="";const rows=[...document.querySelectorAll("#groups .row")];
function apply(){const t=Q.value.trim().toLowerCase();let n=0;rows.forEach(r=>{const ok=(!conf||r.dataset.conf===conf)&&(!div||r.dataset.div===div)&&(!t||r.dataset.q.includes(t));r.hidden=!ok;if(ok)n++});
document.querySelectorAll("#groups .state").forEach(g=>{const any=[...g.querySelectorAll(".row")].some(r=>!r.hidden);const k=[...g.querySelectorAll(".row")].filter(r=>!r.hidden).length;g.querySelector(".cnt").textContent=k+(k===1?" school":" schools");g.hidden=!any});
document.getElementById("count").textContent=n+(n===1?" school":" schools");document.getElementById("empty").hidden=n>0}
Q.addEventListener("input",apply);document.querySelectorAll(".fd").forEach(b=>b.addEventListener("click",()=>{div=b.dataset.d;document.querySelectorAll(".fd").forEach(x=>{x.classList.toggle("on",x===b);x.setAttribute("aria-pressed",x===b)});apply()}));document.querySelectorAll(".fc").forEach(b=>b.addEventListener("click",()=>{conf=b.dataset.c;document.querySelectorAll(".fc").forEach(x=>{x.classList.toggle("on",x===b);x.setAttribute("aria-pressed",x===b)});apply()}));apply()}
</script>'''
JS=JS.replace("__SITE_URL__",SITE_URL)
ICON="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%2317513B'/%3E%3Cpath d='M8 16h14M16 9l7 7-7 7' fill='none' stroke='%23F4B400' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"
def page(title,desc,body,brandhref,extra="",search="",about="about/",priv="privacy/"):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>{search}
<meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><link rel="icon" href="{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Public+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="top"><div class="wrap"><a class="brand" href="{brandhref}">The Visiting Section</a><span class="tag">Away-game guides</span></div></div>
<main class="wrap">{body}</main>{foot(about,priv)}{JS}{extra}</body></html>'''
# static multi-page site
PRIVT=_privt()
out=os.environ.get('OUT',os.path.join(HERE,'site')); os.makedirs(out,exist_ok=True)
open(f'{out}/index.html','w').write(page("The Visiting Section: away-game guides for West Coast Division II and III schools","Parking, venues, hotels and streams for visiting parents and fans at Division II and III schools in Washington, Oregon, Idaho and California.",home(lambda s:s["slug"]+"/"),"./"))
for s in S:
    os.makedirs(f'{out}/{s["slug"]}',exist_ok=True)
    open(f'{out}/{s["slug"]}/index.html','w').write(page(f'Visiting {s["name"]}: parking, venues and where to stay',f'Where visiting fans park, which gym or field each sport uses, hotels and streams for {s["full"]} in {s["city"]}.',school(s,"../"),"../",about="../about/",priv="../privacy/"))
for nm,body,t,d in(("advertise",ADV,"Advertise on The Visiting Section","Sponsor a school page and reach families travelling to small-college games."),("terms",TERMS,"Terms and disclaimer for The Visiting Section","The terms for using The Visiting Section and the limits of its information."),("about",ABOUT,"About The Visiting Section","How The Visiting Section works, where its facts come from and how it earns."),("privacy",PRIVT,"Privacy at The Visiting Section","What The Visiting Section collects, which is nothing.")):
    os.makedirs(f'{out}/{nm}',exist_ok=True); open(f'{out}/{nm}/index.html','w').write(page(t,d,body.replace("HOME","../"),"../",about="../about/",priv="../privacy/"))
base=SITE_URL if SITE_URL.endswith("/") else SITE_URL+"/"
sitemap_paths=[""]+["about/","privacy/","terms/","advertise/"]+[x["slug"]+"/" for x in S]
open(f'{out}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{html.escape(base+x)}</loc></url>\n" for x in sitemap_paths)+"</urlset>\n")
open(f'{out}/robots.txt','w').write("User-agent: *\nAllow: /\n"+("Sitemap: "+base+"sitemap.xml\n" if SITE_URL else ""))
json.dump([{k:s[k] for k in("slug","name","full","city","st","conf","div","basic","site","src")} for s in S],open(f'{out}/schools.json','w'),indent=1)
# single-file artifact with hash views
views=f'<section class="view" id="v-home">{home(lambda s:"#"+s["slug"])}</section>'+"".join(f'<section class="view" id="v-{s["slug"]}" hidden>{school(s,"#home")}</section>' for s in S)+f'<section class="view" id="v-about" hidden>{ABOUT.replace("HOME","#home")}</section><section class="view" id="v-advertise" hidden>{ADV.replace("HOME","#home")}</section><section class="view" id="v-terms" hidden>{TERMS.replace("HOME","#home")}</section><section class="view" id="v-privacy" hidden>{PRIVT.replace("HOME","#home")}</section>'
route='''<script>function show(){const h=(location.hash||"#home").slice(1);let t=document.getElementById("v-"+h)||document.getElementById("v-home");document.querySelectorAll(".view").forEach(v=>v.hidden=v!==t);window.scrollTo(0,0)}addEventListener("hashchange",show);show()</script>'''
meta='<meta name="claude:search" content="The Visiting Section is a fan guide for away games at 46 Division II and III schools in Washington, Oregon, Idaho and California. Search for a school or choose a division or conference, then pick a school to see which gym or field each sport uses, where visitors park, hotel and food links and how to watch the stream. Green highway-sign look with schools grouped by state on road-sign boards. Also called a visitor guide, away game guide or travel guide for college sports parents.">'
os.makedirs(os.path.join(HERE,'artifact'),exist_ok=True)
open(os.path.join(HERE,'artifact','index.html'),'w').write(page("The Visiting Section","Away-game guides for parents and fans of West Coast Division III teams.",views,"#home",route,meta,about="#about",priv="#privacy"))
print(len(S),[ (k,sum(1 for x in S if x["conf"]==k)) for k in CONF],sum(len(s["venues"]) for s in S))
