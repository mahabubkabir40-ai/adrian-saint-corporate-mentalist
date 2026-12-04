import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')


def sub_once(pattern, replacement, text, flags=0, label=''):
    new_text, count = re.subn(pattern, lambda _: replacement, text, count=1, flags=flags)
    if count != 1:
        raise ValueError(f"Expected 1 replacement for {label or pattern}, got {count}")
    return new_text


# Read base template from corporate-magician-aurora.html
with open('corporate-magician-aurora.html', 'r', encoding='utf-8') as f:
    base_html = f.read()

# Update cache buster to latest version
base_html = re.sub(r'css/main\.css\?v=[^"]+', 'css/main.css?v=20261107_v62', base_html)
base_html = re.sub(r'css/components\.css\?v=[^"]+', 'css/components.css?v=20261107_v62', base_html)
base_html = re.sub(r'js/app\.js\?v=[^"]+', 'js/app.js?v=20261107_v62', base_html)

GROUP_E_CITIES = [
    {
        "slug": "hartford",
        "city": "Hartford",
        "state": "CT",
        "state_region": "CT",
        "state_full": "Connecticut",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 HARTFORD & CONNECTICUT CONVENTION CENTER COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Hartford</span> for Insurance Summits, Convention Galas &amp; Executive Retreats",
        "subhead": "Delivering sophisticated psychological mentalism and interactive mind reading for Connecticut Convention Center conferences, insurance industry leadership summits, and executive banquets across Greater Hartford.",
        "lat": 41.7658,
        "lon": -72.6734,
        "areas": ["Hartford", "Hartford County", "Downtown Hartford", "Adriaen's Landing", "West Hartford", "Glastonbury", "Central Connecticut"],
        "venue_h2": "Serving Hartford's Riverfront Convention Center &amp; Insurance Capital Executive Venues",
        "venue_p": "Known as the Insurance Capital of the World and home to the 540,000-square-foot Connecticut Convention Center at Adriaen's Landing, Hartford hosts major financial, aerospace, and healthcare conferences year-round.",
        "card1": {
            "sub": "CONVENTION CENTERS & CIVIC ARENAS",
            "title": "National Conferences & Insurance Summits",
            "items": [
                "Connecticut Convention Center (540,000 sq ft riverfront facility with 40,000 sq ft Grand Ballroom)",
                "PeoplesBank Arena / XL Center (Downtown arena & exhibition complex for large corporate rallies)",
                "The Bushnell Center for the Performing Arts (Historic 2,800-seat Mortensen Hall for flagship keynotes)",
                "Connecticut Science Center (Modern riverfront atrium & glass-enclosed corporate gala spaces)"
            ]
        },
        "card2": {
            "sub": "DOWNTOWN & CORPORATE CORRIDOR HOTELS",
            "title": "Executive Summits & Awards Banquets",
            "items": [
                "Hartford Marriott Downtown (Connected directly to the Connecticut Convention Center at Adriaen's Landing)",
                "The Goodwin Hotel (Historic boutique luxury hotel in Downtown Hartford for VIP board retreats)",
                "Delamar West Hartford (Boutique luxury hotel & Artisan private dining for executive offsites)",
                "Hilton Hartford & DoubleTree by Hilton Bradley Airport (Convenient regional conference hubs)"
            ]
        },
        "card3": {
            "sub": "CULTURAL & PRIVATE CLUB VENUES",
            "title": "Black-Tie Galas & Client Receptions",
            "items": [
                "Wadsworth Atheneum Museum of Art (America's oldest public art museum & Avery Court galas)",
                "The Hartford Club (Historic 1873 private business club for insurance & financial executive dinners)",
                "Society Room of Hartford (Opulent 1920s marble bank hall with soaring 35-foot ceilings)",
                "TPC River Highlands in Cromwell (Championship PGA Tour clubhouse for corporate golf outings)"
            ]
        },
        "callout": {
            "sub": "NEW ENGLAND CORRIDOR FLY-IN EASE",
            "title": "Direct Bradley International (BDL) Access • 15 Minutes to Downtown Hartford",
            "p": "Adrian Saint flies directly into Bradley International Airport (BDL), just 15 minutes north of Downtown Hartford, or connects seamlessly via Boston and New York—delivering turnkey, stress-free production."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT THE CONNECTICUT CONVENTION CENTER IN HARTFORD?",
                "a": "Yes! Adrian regularly headlines insurance summits, corporate general sessions, and Grand Ballroom awards banquets at the Connecticut Convention Center and Hartford Marriott Downtown for audiences of 100 to 2,500+."
            },
            {
                "q": "IS ADRIAN'S SHOW A GOOD FIT FOR INSURANCE, FINANCE & AEROSPACE EXECUTIVES?",
                "a": "Absolutely. Hartford's concentration of Fortune 500 insurance, financial, and aerospace leaders appreciates Adrian's intelligent, 100% clean psychological mind reading with zero cheesy props."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR HARTFORD CORPORATE EVENTS?",
                "a": "Adrian flies directly into Bradley International Airport (BDL), located 15 minutes from Downtown Hartford. All travel arrangements are turnkey and self-managed."
            },
            {
                "q": "WHAT TECHNICAL EQUIPMENT DOES ADRIAN REQUIRE AT HARTFORD VENUES?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider works smoothly with Encore and in-house AV teams."
            },
            {
                "q": "DOES ADRIAN PERFORM FOR PRIVATE EXECUTIVE DINNERS AT THE HARTFORD CLUB OR DELAMAR?",
                "a": "Yes! Adrian frequently performs strolling close-up mentalism and intimate after-dinner parlor shows for executive boards at The Hartford Club, The Goodwin, and Delamar West Hartford."
            }
        ]
    },
    {
        "slug": "stamford",
        "city": "Stamford",
        "state": "CT",
        "state_region": "CT",
        "state_full": "Connecticut",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 STAMFORD, GREENWICH & FAIRFIELD COUNTY COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Stamford</span> for Hedge Fund Galas, Fortune 500 Summits &amp; Executive Dinners",
        "subhead": "Delivering razor-sharp psychological mentalism and interactive mind reading for private equity retreats, financial summits, and corporate banquets across Stamford, Greenwich, and Fairfield County.",
        "lat": 41.0534,
        "lon": -73.5387,
        "areas": ["Stamford", "Greenwich", "Fairfield County", "Harbor Point", "Norwalk", "Darien", "Westchester County"],
        "venue_h2": "Serving Stamford's Financial Corridor &amp; Greenwich Luxury Waterfront Venues",
        "venue_p": "As one of the nation's premier centers for hedge funds, private equity, media, and Fortune 500 headquarters along the Gold Coast, Stamford and neighboring Greenwich demand world-class, sophisticated corporate entertainment.",
        "card1": {
            "sub": "DOWNTOWN & HARBOR POINT CONFERENCE HOTELS",
            "title": "Corporate Summits & Annual Galas",
            "items": [
                "The Stamford Hotel (19,000+ sq ft of conference space & Grand Ballroom in Downtown Stamford)",
                "Hilton Stamford Hotel & Executive Meeting Center (40,000+ sq ft IACC-certified conference complex)",
                "Armon Hotel & Conference Stamford (Modernized meeting halls & corporate banquet suites)",
                "The Lloyd Stamford, Tapestry Collection by Hilton (Boutique downtown hotel for VIP executive mixers)"
            ]
        },
        "card2": {
            "sub": "GREENWICH & GOLD COAST LUXURY RETREATS",
            "title": "Hedge Fund & C-Suite Offsites",
            "items": [
                "Delamar Greenwich Harbor (Waterfront luxury boutique hotel & L'Escale private executive dining)",
                "J House Greenwich (Chic contemporary luxury retreat for private equity & leadership summits)",
                "Hyatt Regency Greenwich (34,000+ sq ft sunlit atrium & executive conference center in Old Greenwich)",
                "The Waters Edge at Giovanni's in Darien (Premier Gold Coast corporate banquet facility)"
            ]
        },
        "card3": {
            "sub": "PRIVATE WATERFRONT CLUBS & CULTURAL VENUES",
            "title": "Exclusive Board Dinners & Receptions",
            "items": [
                "The Palace Theatre Stamford (Historic 1,580-seat theater for flagship corporate keynotes)",
                "Chelsea Piers Connecticut (Unique large-scale team-building & corporate hospitality buyouts)",
                "Greenwich Country Club & Belle Haven Club (Exclusive private clubhouses for partner galas)",
                "Bruce Museum & Bartlett Arboretum (Sophisticated evening corporate receptions)"
            ]
        },
        "callout": {
            "sub": "TRI-STATE CORRIDOR ACCESS",
            "title": "Direct HPN, LGA & JFK Access • 35 Minutes From Manhattan",
            "p": "Ideally positioned 15 minutes from Westchester County Airport (HPN) and 40 minutes from LaGuardia (LGA) and JFK, Stamford is effortlessly served by Adrian Saint's turnkey, carry-on production model."
        },
        "faqs": [
            {
                "q": "IS ADRIAN'S MENTALISM SUITED FOR HEDGE FUND, PRIVATE EQUITY & WALL STREET AUDIENCES?",
                "a": "Yes! Stamford and Greenwich are global hubs for alternative investments and finance. Adrian's sharp, psychological mind reading challenges analytical minds in a 100% clean, respectful, and unforgettable way."
            },
            {
                "q": "CAN ADRIAN PERFORM AT DELAMAR GREENWICH, HYATT GREENWICH, OR HILTON STAMFORD?",
                "a": "Yes! Adrian regularly performs for executive dinners, annual partner meetings, and holiday galas across Stamford, Greenwich, and Fairfield County venues from 15 to 1,000+ guests."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR STAMFORD AND FAIRFIELD COUNTY EVENTS?",
                "a": "Adrian flies into Westchester County Airport (HPN), LaGuardia (LGA), or JFK and handles all ground transfers turnkey with guaranteed early arrival."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE FOR PRIVATE EXECUTIVE DINNERS?",
                "a": "For intimate partner dinners of 15 to 50 guests, Adrian requires zero AV or staging. For larger ballrooms, a single wireless handheld or lavalier microphone patched into house sound is all that is needed."
            },
            {
                "q": "DOES ADRIAN PERFORM STROLLING CLOSE-UP MIND READING FOR HARBOR POINT RECEPTIONS?",
                "a": "Yes! Adrian's strolling close-up mentalism is a massive hit during Harbor Point cocktail hours, waterfront yacht receptions, and VIP hospitality suites."
            }
        ]
    },
    {
        "slug": "jersey-city",
        "city": "Jersey City",
        "state": "NJ",
        "state_region": "NJ",
        "state_full": "New Jersey",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 JERSEY CITY HUDSON WATERFRONT & EXCHANGE PLACE COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Jersey City</span> for Hudson Waterfront Galas, Wall Street West Summits &amp; Banquets",
        "subhead": "Delivering unforgettable psychological mentalism and interactive mind reading for financial services summits, Hudson River waterfront galas, and executive receptions across Jersey City and Hudson County.",
        "lat": 40.7178,
        "lon": -74.0431,
        "areas": ["Jersey City", "Exchange Place", "Newport Jersey City", "Hoboken", "Weehawken", "Hudson County", "Northern New Jersey"],
        "venue_h2": "Serving Jersey City's Exchange Place Waterfront Hotels &amp; Iconic Skyline Venues",
        "venue_p": "Known as 'Wall Street West,' Jersey City's Exchange Place and Newport waterfronts feature sweeping Manhattan skyline views and major financial headquarters—hosting premier corporate conferences and black-tie galas.",
        "card1": {
            "sub": "HUDSON WATERFRONT CONFERENCE HOTELS",
            "title": "Financial Summits & Skyline Galas",
            "items": [
                "Hyatt Regency Jersey City on the Hudson (20,000+ sq ft pier-side event space & Manhattan Ballroom)",
                "The Westin Jersey City Newport (22,000+ sq ft corporate conference center & Newport Ballroom)",
                "W Hoboken (Chic Hudson waterfront hotel just minutes north with panoramic NYC skyline views)",
                "Canopy by Hilton Jersey City Arts District (Contemporary boutique space for leadership offsites)"
            ]
        },
        "card2": {
            "sub": "LANDMARK WATERFRONT & MUSEUM VENUES",
            "title": "Black-Tie Banquets & Corporate Receptions",
            "items": [
                "Liberty Science Center (40,000+ sq ft interactive museum & Jennifer Chalsty Planetarium galas)",
                "Maritime Parc at Liberty State Park (Modern waterfront glass pavilion overlooking the Statue of Liberty)",
                "Liberty House Restaurant & Events (Iconic skyline-view pavilions & manicured corporate lawns)",
                "Battello on Newport Pier (Industrial-chic waterfront dining & luxury corporate buyouts)"
            ]
        },
        "card3": {
            "sub": "HISTORIC & GOLF EVENT DESTINATIONS",
            "title": "Private Club Dinners & Client Outings",
            "items": [
                "Liberty National Golf Club (Ultra-exclusive championship PGA Tour clubhouse overlooking NY Harbor)",
                "White Eagle Hall & Landmark Loew's Jersey Theatre (Grand historic venues for large events)",
                "Envue, Autograph Collection in Weehawken (Skyline rooftop event center along the Hudson)",
                "Hudson River Private Luxury Yacht Charters (Departing Exchange Place & Lincoln Harbor)"
            ]
        },
        "callout": {
            "sub": "NYC METRO TRI-AIRPORT ACCESS",
            "title": "15 Minutes From Newark Liberty (EWR) • Direct Exchange Place PATH Access",
            "p": "Located just 15 minutes from Newark Liberty International Airport (EWR) and one PATH stop from Lower Manhattan, Jersey City receives turnkey, punctual entertainment delivery from Adrian Saint."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE GALAS AT HYATT REGENCY JERSEY CITY OR LIBERTY SCIENCE CENTER?",
                "a": "Yes! Adrian regularly headlines financial conferences, client appreciation galas, and awards dinners at Hyatt Regency Jersey City, The Westin Newport, Maritime Parc, and Liberty Science Center."
            },
            {
                "q": "IS ADRIAN'S SHOW TAILORED FOR WALL STREET WEST FINANCE & TECH TEAMS?",
                "a": "Yes! Jersey City's Exchange Place firms (banking, fintech, insurance) love Adrian's sharp, psychological mind reading—100% clean, intelligent, and HR-approved."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR JERSEY CITY AND HOBOKEN EVENTS?",
                "a": "Adrian flies directly into Newark Liberty International Airport (EWR), just 15 minutes from Exchange Place and Liberty State Park. All travel is turnkey."
            },
            {
                "q": "CAN ADRIAN PERFORM AT LIBERTY NATIONAL GOLF CLUB OR ON HUDSON YACHT CHARTERS?",
                "a": "Yes! Adrian's self-contained parlor and strolling mentalism packages require zero heavy equipment, making them ideal for Liberty National Golf Club and private NY Harbor yacht charters."
            },
            {
                "q": "WHAT AUDIOVISUAL SETUP DOES ADRIAN REQUIRE AT JERSEY CITY WATERFRONT HOTELS?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider ensures fast, effortless sound checks."
            }
        ]
    },
    {
        "slug": "newark",
        "city": "Newark",
        "state": "NJ",
        "state_region": "NJ",
        "state_full": "New Jersey",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 NEWARK METRO & NORTHERN NEW JERSEY COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Newark</span> for Corporate Summits, NJPAC Galas &amp; Executive Conferences",
        "subhead": "Delivering high-impact psychological mentalism and interactive mind reading for Fortune 500 conferences, healthcare and legal summits, and gala dinners across Newark and Northern New Jersey.",
        "lat": 40.7357,
        "lon": -74.1724,
        "areas": ["Newark", "Essex County", "Downtown Newark", "Ironbound", "Short Hills", "Morristown", "Northern New Jersey"],
        "venue_h2": "Serving Newark's Performing Arts Center, Airport Hubs &amp; Northern NJ Luxury Hotels",
        "venue_p": "Anchored by major corporate headquarters, the world-class New Jersey Performing Arts Center (NJPAC), and immediate Newark Liberty (EWR) access, Greater Newark and nearby Short Hills host premier corporate conferences.",
        "card1": {
            "sub": "PERFORMING ARTS & ARENA VENUES",
            "title": "Large-Scale Keynotes & Corporate Galas",
            "items": [
                "New Jersey Performing Arts Center (NJPAC — Prudential Hall & Victoria Theater for flagship keynotes)",
                "Prudential Center (16,500-seat arena & luxury corporate hospitality suites for national rallies)",
                "Newark Symphony Hall (Historic 2,800-seat landmark theater for major corporate assemblies)",
                "NJIT Wellness & Events Center (Modern university conference & exhibition complex)"
            ]
        },
        "card2": {
            "sub": "AIRPORT, DOWNTOWN & SHORT HILLS HOTELS",
            "title": "Executive Summits & Regional Conferences",
            "items": [
                "Hilton Short Hills (Five-Diamond suburban luxury sanctuary 15 minutes from EWR with Grand Ballroom)",
                "Newark Liberty International Airport Marriott (Premier fly-in corporate meeting hub)",
                "DoubleTree by Hilton Hotel Newark Penn Station (Downtown business district conference suites)",
                "The MC Hotel, Autograph Collection in Montclair (Boutique Essex County executive retreats)"
            ]
        },
        "card3": {
            "sub": "DISTINCTIVE CULTURAL & ESTATE VENUES",
            "title": "Private Banquets & Client Receptions",
            "items": [
                "Newark Museum of Art (Engelhard Court & Ballantine House for elegant corporate receptions)",
                "Pleasantdale Château in West Orange (Gilded Age Normandy-style estate for C-suite galas)",
                "The Park Savoy Estate & Nanina's in the Park (Iconic Northern New Jersey gala ballrooms)",
                "Baltusrol Golf Club in Springfield (Historic US Open championship clubhouse executive dinners)"
            ]
        },
        "callout": {
            "sub": "DIRECT GLOBAL GATEWAY ACCESS",
            "title": "5 Minutes From Newark Liberty International (EWR) • Zero Commute Friction",
            "p": "With nonstop flights from across the US directly into Newark Liberty International Airport (EWR)—minutes from Downtown Newark and Short Hills—Adrian Saint delivers punctual, turnkey corporate entertainment."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT NJPAC, HILTON SHORT HILLS, OR EWR MARRIOTT?",
                "a": "Yes! Adrian regularly headlines corporate general sessions, sales summits, and awards banquets at NJPAC, Hilton Short Hills, Newark Airport Marriott, and Pleasantdale Château."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR NEWARK AND NORTHERN NEW JERSEY EVENTS?",
                "a": "Adrian flies directly into Newark Liberty International Airport (EWR), located 5–15 minutes from downtown and Essex County venues. All travel is turnkey."
            },
            {
                "q": "IS ADRIAN'S SHOW 100% CLEAN AND HR-APPROVED FOR CORPORATE & LEGAL GROUPS?",
                "a": "Yes, 100%. Adrian's corporate show is completely clean, polished, and HR-safe—making your planning team look brilliant without ever embarrassing a guest."
            },
            {
                "q": "WHAT TECHNICAL REQUIREMENTS DOES ADRIAN HAVE AT NEWARK VENUES?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist footprint makes sound checks quick and effortless."
            },
            {
                "q": "DOES ADRIAN PERFORM STROLLING MENTALISM FOR COCKTAIL RECEPTIONS IN ESSEX COUNTY?",
                "a": "Yes! Adrian's strolling close-up mind reading requires zero AV and is a favorite for cocktail hours at Newark Museum of Art, Baltusrol Golf Club, and Ironbound executive dinners."
            }
        ]
    },
    {
        "slug": "buffalo",
        "city": "Buffalo",
        "state": "NY",
        "state_region": "NY",
        "state_full": "New York",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 BUFFALO CONVENTION CENTER & NIAGARA REGION COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Buffalo</span> for Convention Center Summits, Queen City Galas &amp; Banquets",
        "subhead": "Delivering unforgettable psychological mentalism and interactive mind reading for Buffalo Convention Center conferences, corporate awards banquets, and executive retreats across Western New York.",
        "lat": 42.8864,
        "lon": -78.8784,
        "areas": ["Buffalo", "Erie County", "Downtown Buffalo", "Canalside", "Amherst", "Williamsville", "Niagara Falls NY", "Western New York"],
        "venue_h2": "Serving Buffalo's Convention Center, Historic Landmarks &amp; Niagara Resorts",
        "venue_p": "From the Buffalo Convention Center and revitalized Canalside waterfront to architectural icons by Louis Sullivan and Frank Lloyd Wright, Buffalo delivers memorable settings for regional and national corporate events.",
        "card1": {
            "sub": "CONVENTION CENTERS & CIVIC VENUES",
            "title": "Statewide Conventions & Flagship Galas",
            "items": [
                "Buffalo Convention Center (110,000+ sq ft downtown convention complex & Grand Ballroom)",
                "Shea's Performing Arts Center (Historic 3,000-seat theater for flagship corporate keynotes)",
                "KeyBank Center Club Suites & HarborCenter (Canalside waterfront corporate hospitality)",
                "Niagara Falls Convention Center (Nearby 116,000 sq ft international border meeting complex)"
            ]
        },
        "card2": {
            "sub": "DOWNTOWN LUXURY & RESORT HOTELS",
            "title": "Executive Summits & Corporate Banquets",
            "items": [
                "Curtiss Hotel, Ascend Hotel Collection (Restored Beaux-Arts luxury boutique hotel & VUE rooftop)",
                "Hyatt Regency Buffalo Hotel & Conference Center (Connected directly to Buffalo Convention Center)",
                "The Westin Buffalo (Modern downtown luxury hotel in the Delaware North corporate headquarters)",
                "Seneca Niagara Resort & Casino (Grand Event Center & luxury resort conference halls)"
            ]
        },
        "card3": {
            "sub": "ARCHITECTURAL & CULTURAL LANDMARKS",
            "title": "Private Banquets & VIP Receptions",
            "items": [
                "The Statler Buffalo (Historic 1923 grand ballroom landmark in Niagara Square)",
                "Buffalo AKG Art Museum (Newly expanded world-class modern art campus for black-tie galas)",
                "Hotel @ The Lafayette (Restored 1904 French Renaissance landmark with Lafayette Ballroom)",
                "Salvatore's Hospitality & The Mansion on Delaware Avenue (Boutique executive dinners)"
            ]
        },
        "callout": {
            "sub": "WESTERN NEW YORK FLY-IN EASE",
            "title": "Direct Buffalo Niagara (BUF) Access • 15 Minutes to Downtown",
            "p": "Adrian Saint flies directly into Buffalo Niagara International Airport (BUF), just 15 minutes from Downtown Buffalo and 25 minutes from Niagara Falls, ensuring effortless, punctual production delivery."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT BUFFALO CONVENTION CENTER OR HYATT REGENCY BUFFALO?",
                "a": "Yes! Adrian regularly headlines association conferences, financial banquets, and corporate general sessions at the Buffalo Convention Center, Hyatt Regency Buffalo, and The Statler for crowds of 100 to 2,500+."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR BUFFALO AND NIAGARA FALLS EVENTS?",
                "a": "Adrian flies directly into Buffalo Niagara International Airport (BUF), just 15 minutes from Downtown Buffalo. All travel is turnkey with early arrival built in."
            },
            {
                "q": "IS ADRIAN'S SHOW 100% CLEAN AND HR-SAFE FOR CORPORATE AUDIENCES?",
                "a": "Yes, 100%. Adrian's corporate show is completely clean, engaging, and respectful—delivering genuine amazement and laughter without ever embarrassing volunteers."
            },
            {
                "q": "WHAT AUDIOVISUAL SETUP DOES ADRIAN REQUIRE AT BUFFALO HOTELS?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider integrates smoothly with venue AV teams."
            },
            {
                "q": "DOES ADRIAN PERFORM STROLLING MIND READING FOR RECEPTIONS AT BUFFALO AKG OR CANALSIDE?",
                "a": "Yes! Adrian's strolling close-up mentalism requires zero AV and is a favorite for cocktail receptions at Buffalo AKG Art Museum, The Mansion on Delaware, and Curtiss Hotel."
            }
        ]
    },
    {
        "slug": "albany",
        "city": "Albany",
        "state": "NY",
        "state_region": "NY",
        "state_full": "New York",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 ALBANY CAPITAL CENTER & SARATOGA COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Albany</span> for Capital Center Summits, Association Galas &amp; Banquets",
        "subhead": "Delivering sophisticated psychological mentalism and interactive mind reading for Empire State Plaza conventions, semiconductor and tech summits, and association banquets across New York's Capital Region.",
        "lat": 42.6526,
        "lon": -73.7562,
        "areas": ["Albany", "Albany County", "Empire State Plaza", "Saratoga Springs", "Troy", "Schenectady", "Capital Region New York"],
        "venue_h2": "Serving Albany Capital Center, Empire State Plaza &amp; Saratoga Springs Resorts",
        "venue_p": "As New York's state capital and a booming semiconductor and nanotechnology hub, the Capital Region pairs the modern Albany Capital Center and Empire State Plaza with historic luxury retreats in Saratoga Springs.",
        "card1": {
            "sub": "CAPITAL REGION CONVENTION COMPLEX",
            "title": "Statewide Conventions & Association Galas",
            "items": [
                "Albany Capital Center (82,000 sq ft modern convention facility connected to Empire State Plaza)",
                "Empire State Plaza Convention Center & The Egg (Iconic Capital Region convention & theater hub)",
                "MVP Arena (15,000-seat downtown arena & corporate hospitality suites)",
                "Saratoga Springs City Center (Nearby 58,000 sq ft convention complex for regional summits)"
            ]
        },
        "card2": {
            "sub": "DOWNTOWN & SARATOGA CONFERENCE HOTELS",
            "title": "Executive Summits & Corporate Banquets",
            "items": [
                "Renaissance Albany Hotel (Connected directly to Albany Capital Center via enclosed skywalk)",
                "Hilton Albany (Spacious downtown convention hotel & Governors Ballroom)",
                "The Adelphi Hotel in Saratoga Springs (Historic 1877 Five-Star style luxury boutique retreat)",
                "Gideon Putnam Resort & Spa (Classic Georgian resort inside Saratoga Spa State Park)"
            ]
        },
        "card3": {
            "sub": "HISTORIC & CULTURAL CAPITAL VENUES",
            "title": "Private Banquets & VIP Receptions",
            "items": [
                "New York State Museum & Cultural Education Center (Grand museum gallery corporate galas)",
                "60 State Place & The Kenmore Ballroom (Restored historic architectural ballrooms in Downtown Albany)",
                "Canfield Casino in Saratoga Springs (Gilded Age historic ballroom for black-tie galas)",
                "Wolferts Roost Country Club & Schuyler Meadows Club (Private executive golf banquets)"
            ]
        },
        "callout": {
            "sub": "CAPITAL REGION FLY-IN CONVENIENCE",
            "title": "Direct Albany International (ALB) Access • 15 Minutes to Downtown",
            "p": "Adrian Saint flies directly into Albany International Airport (ALB), just 15 minutes from Albany Capital Center and 30 minutes from Saratoga Springs, ensuring punctual, turnkey entertainment delivery."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE ASSOCIATION CONFERENCES AT ALBANY CAPITAL CENTER OR EMPIRE STATE PLAZA?",
                "a": "Yes! Adrian regularly headlines New York statewide association conferences, tech summits, and awards banquets at Albany Capital Center, Renaissance Albany, and Empire State Plaza."
            },
            {
                "q": "IS ADRIAN'S SHOW APPROPRIATE FOR GOVERNMENT, ASSOCIATION & TECH AUDIENCES?",
                "a": "Yes, 100%! Adrian's corporate show is completely clean, intelligent, and HR-safe—making him a trusted choice for state associations, healthcare organizations, and semiconductor leaders."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR ALBANY AND SARATOGA SPRINGS EVENTS?",
                "a": "Adrian flies directly into Albany International Airport (ALB), located 15 minutes from Downtown Albany. All travel is turnkey and self-managed."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT ALBANY CAPITAL CENTER?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider allows rapid sound checks."
            },
            {
                "q": "DOES ADRIAN PERFORM AT SARATOGA SPRINGS VENUES LIKE THE ADELPHI HOTEL OR CANFIELD CASINO?",
                "a": "Yes! Adrian frequently performs both stage shows and strolling close-up mentalism for corporate retreats and summer galas in nearby Saratoga Springs."
            }
        ]
    },
    {
        "slug": "norfolk",
        "city": "Norfolk",
        "state": "VA",
        "state_region": "VA",
        "state_full": "Virginia",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 NORFOLK WATERSIDE & HAMPTON ROADS COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Norfolk</span> for Waterside Summits, Defense Galas &amp; Executive Banquets",
        "subhead": "Delivering world-class psychological mentalism and interactive mind reading for maritime and defense conferences, waterfront galas at The Main, and executive banquets across Norfolk and Hampton Roads.",
        "lat": 36.8508,
        "lon": -76.2859,
        "areas": ["Norfolk", "Downtown Norfolk", "Waterside District", "Ghent", "Chesapeake", "Portsmouth", "Hampton Roads"],
        "venue_h2": "Serving Norfolk's Waterside Convention Hotels &amp; Iconic Harborfront Venues",
        "venue_p": "Centered along the bustling Elizabeth River waterfront, Norfolk combines the acclaimed Hilton Norfolk The Main conference complex with historic theaters and maritime landmarks across Hampton Roads.",
        "card1": {
            "sub": "WATERSIDE CONFERENCE HOTELS & CIVIC HUBS",
            "title": "Regional Conventions & Defense Summits",
            "items": [
                "Hilton Norfolk The Main (60,000+ sq ft state-of-the-art waterfront convention center & Granby Ballroom)",
                "Norfolk Waterside Marriott & Waterside Convention Center (Connected 60,000+ sq ft meeting hub)",
                "Scope Arena & Chrysler Hall (2,500-seat performing arts hall for major corporate keynotes)",
                "Sheraton Norfolk Waterside Hotel (Waterfront conference rooms & Riverwalk event terraces)"
            ]
        },
        "card2": {
            "sub": "BOUTIQUE HOTELS & REGIONAL CENTERS",
            "title": "Executive Summits & Corporate Banquets",
            "items": [
                "Glass Light Hotel & Gallery, Autograph Collection (Boutique luxury hotel in Downtown Norfolk)",
                "The Norfolk Yacht & Country Club (Prestigious Elizabeth River private clubhouse banquets)",
                "Chesapeake Conference Center (Nearby 37,000 sq ft regional meeting & banquet complex)",
                "Hampton Roads Convention Center (Nearby 344,000 sq ft peninsula convention campus)"
            ]
        },
        "card3": {
            "sub": "MARITIME & CULTURAL LANDMARK VENUES",
            "title": "Private Banquets & Harbor Receptions",
            "items": [
                "Nauticus & Battleship Wisconsin (Iconic harborfront maritime museum & Half Moone Cruise Terminal galas)",
                "Chrysler Museum of Art (Huber Court Italianate glass courtyard for black-tie corporate galas)",
                "Norfolk Botanical Garden (Rose Garden & Baker Hall scenic corporate receptions)",
                "City Cruises Norfolk & Spirit of Norfolk (Private Elizabeth River dinner yacht charters)"
            ]
        },
        "callout": {
            "sub": "COASTAL VIRGINIA FLY-IN EASE",
            "title": "Direct Norfolk International (ORF) Access • 15 Minutes to Waterside",
            "p": "Adrian Saint flies directly into Norfolk International Airport (ORF), located just 15 minutes from Hilton The Main and the Waterside District—delivering punctual, turnkey corporate entertainment across Hampton Roads."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT HILTON NORFOLK THE MAIN OR WATERSIDE MARRIOTT?",
                "a": "Yes! Adrian regularly headlines corporate general sessions, maritime and defense industry summits, and awards banquets at Hilton Norfolk The Main and Norfolk Waterside Marriott."
            },
            {
                "q": "IS ADRIAN'S SHOW APPROPRIATE FOR DEFENSE, MARITIME & GOVERNMENT CONTRACTOR GROUPS?",
                "a": "Yes, 100%! Adrian has performed for the U.S. Navy, Dept. of Homeland Security, and Fortune 500 contractors. His show is 100% clean, respectful, and HR-approved."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR NORFOLK AND HAMPTON ROADS EVENTS?",
                "a": "Adrian flies directly into Norfolk International Airport (ORF), just 15 minutes from Downtown Norfolk. All travel is turnkey and self-managed."
            },
            {
                "q": "WHAT AUDIOVISUAL SETUP DOES ADRIAN REQUIRE AT NORFOLK VENUES?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider works smoothly with in-house hotel AV teams."
            },
            {
                "q": "DOES ADRIAN PERFORM STROLLING MIND READING AT CHRYSLER MUSEUM OR ABOARD YACHT CHARTERS?",
                "a": "Yes! Adrian's strolling close-up mentalism requires zero AV and is a favorite for cocktail receptions at the Chrysler Museum of Art, Nauticus, and private harbor charters."
            }
        ]
    },
    {
        "slug": "greenville",
        "city": "Greenville",
        "state": "SC",
        "state_region": "SC",
        "state_full": "South Carolina",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 GREENVILLE UPSTATE & CONVENTION CENTER COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Greenville</span> for Convention Center Summits, Upstate Galas &amp; Executive Banquets",
        "subhead": "Delivering unforgettable psychological mentalism and interactive mind reading for Greenville Convention Center conferences, automotive and manufacturing summits, and executive dinners across Upstate South Carolina.",
        "lat": 34.8526,
        "lon": -82.3940,
        "areas": ["Greenville", "Greenville County", "Downtown Greenville", "Falls Park", "Spartanburg", "Greer", "Upstate South Carolina"],
        "venue_h2": "Serving Greenville's Convention Center &amp; Award-Winning Downtown Event Venues",
        "venue_p": "One of the Southeast's fastest-growing business hubs—anchored by BMW, Michelin North America, and a vibrant Main Street downtown—Greenville offers major convention capacity alongside premier boutique luxury hotels.",
        "card1": {
            "sub": "CONVENTION CENTERS & PERFORMING ARTS",
            "title": "Regional Conventions & Manufacturing Summits",
            "items": [
                "Greenville Convention Center (280,000 sq ft exhibition hall & 30,000 sq ft conference ballroom)",
                "Peace Center Concert Hall & Gunter Theatre (Flagship downtown performing arts venue)",
                "Bon Secours Wellness Arena (15,000-seat arena & VIP corporate hospitality lounges)",
                "Clemson University ICAR & CU-ICAR Events (Automotive & engineering leadership symposia)"
            ]
        },
        "card2": {
            "sub": "DOWNTOWN LUXURY & CONFERENCE HOTELS",
            "title": "Executive Summits & Awards Banquets",
            "items": [
                "Grand Bohemian Lodge Greenville, Autograph Collection (Luxury Falls Park lodge overlooking Reedy River)",
                "The Westin Poinsett, Greenville (Historic 1925 Four-Diamond Main Street landmark & Gold Ballroom)",
                "Hyatt Regency Greenville (35,000+ sq ft NOMA Square downtown conference & convention hotel)",
                "Hotel Hartness (Upscale 444-acre luxury retreat & Patterson Kitchen + Bar executive suites)"
            ]
        },
        "card3": {
            "sub": "PRIVATE CLUBS & UPSTATE LANDMARKS",
            "title": "Private Banquets & Client Receptions",
            "items": [
                "The Poinsett Club & Commerce Club Greenville (Prestigious private business clubs for C-suite dinners)",
                "Fluor Field Champions Club & 500 Club (Overlooking Downtown Greenville's ballpark)",
                "Greenville Country Club & Thornblade Club (Championship golf clubhouses for corporate retreats)",
                "BMW Performance Center in Greer (Corporate driving events paired with evening mentalism)"
            ]
        },
        "callout": {
            "sub": "UPSTATE SOUTH CAROLINA FLY-IN ACCESS",
            "title": "Direct Greenville-Spartanburg (GSP) Access • 20 Minutes to Main Street",
            "p": "Adrian Saint flies directly into Greenville-Spartanburg International Airport (GSP), located just 20 minutes from Downtown Greenville and the Convention Center, ensuring seamless, punctual delivery."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT GREENVILLE CONVENTION CENTER OR HYATT REGENCY?",
                "a": "Yes! Adrian regularly headlines corporate general sessions, automotive and manufacturing summits, and awards banquets at Greenville Convention Center, Hyatt Regency Greenville, and The Westin Poinsett."
            },
            {
                "q": "IS ADRIAN'S SHOW SUITED FOR INTERNATIONAL AUTOMOTIVE & ENGINEERING TEAMS?",
                "a": "Absolutely. Greenville hosts global teams from BMW, Michelin, and GE. Adrian's visual, interactive psychological mind reading resonates across cultures while remaining 100% clean and HR-approved."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR GREENVILLE AND SPARTANBURG EVENTS?",
                "a": "Adrian flies directly into Greenville-Spartanburg International Airport (GSP), 20 minutes from Downtown Greenville. All travel is turnkey and self-managed."
            },
            {
                "q": "WHAT TECHNICAL REQUIREMENTS DOES ADRIAN HAVE AT GREENVILLE HOTELS?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist setup works smoothly with in-house AV teams."
            },
            {
                "q": "DOES ADRIAN PERFORM FOR EXECUTIVE DINNERS AT GRAND BOHEMIAN LODGE OR HOTEL HARTNESS?",
                "a": "Yes! Adrian excels at intimate parlor mind reading and strolling close-up mentalism for executive retreats of 15 to 80 guests at Grand Bohemian Lodge, Hotel Hartness, and The Poinsett Club."
            }
        ]
    },
    {
        "slug": "jacksonville",
        "city": "Jacksonville",
        "state": "FL",
        "state_region": "FL",
        "state_full": "Florida",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 JACKSONVILLE & PONTE VEDRA BEACH RESORT COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Jacksonville</span> for Convention Summits, Sawgrass Retreats &amp; Riverfront Galas",
        "subhead": "Delivering world-class psychological mentalism and interactive mind reading for corporate conventions, championship golf retreats at TPC Sawgrass, and executive galas across Jacksonville and Ponte Vedra Beach.",
        "lat": 30.3322,
        "lon": -81.6557,
        "areas": ["Jacksonville", "Duval County", "Downtown Jacksonville", "Southbank", "Ponte Vedra Beach", "St. Johns County", "Northeast Florida"],
        "venue_h2": "Serving Jacksonville's Riverfront Convention Hubs &amp; Five-Diamond Ponte Vedra Resorts",
        "venue_p": "Combining major downtown riverfront convention hotels with world-renowned oceanfront and PGA Tour golf resorts in Ponte Vedra Beach, Greater Jacksonville is a powerhouse for Florida corporate meetings.",
        "card1": {
            "sub": "DOWNTOWN CONVENTION & PERFORMING ARTS",
            "title": "National Conventions & Corporate Rallies",
            "items": [
                "Prime F. Osborn III Convention Center (265,000 sq ft historic Beaux-Arts train terminal & exhibit hall)",
                "Jacksonville Center for the Performing Arts (2,900-seat Moran Theater for flagship keynotes)",
                "EverBank Stadium Club Suites & Daily's Place (VIP corporate hospitality & large-scale events)",
                "UNF Adam W. Herbert University Center (41,000 sq ft Southside IACC corporate conference center)"
            ]
        },
        "card2": {
            "sub": "PONTE VEDRA BEACH & RIVERFRONT RESORTS",
            "title": "Executive Retreats & Incentive Galas",
            "items": [
                "Ponte Vedra Inn & Club (AAA Five-Diamond oceanfront landmark with 25,000+ sq ft conference space)",
                "Sawgrass Marriott Golf Resort & Spa (90,000+ sq ft adjacent to TPC Sawgrass Stadium Course)",
                "Hyatt Regency Jacksonville Riverfront (118,000 sq ft premier downtown riverfront convention hotel)",
                "Marriott Jacksonville Downtown & Southbank Hotel (Prime St. Johns River corporate ballrooms)"
            ]
        },
        "card3": {
            "sub": "DISTINCTIVE NORTHEAST FLORIDA VENUES",
            "title": "Private Banquets & Cultural Receptions",
            "items": [
                "TPC Sawgrass Clubhouse (Iconic 77,000 sq ft Mediterranean Revival clubhouse for VIP golf galas)",
                "Cummer Museum of Art & Gardens (Historic riverfront gardens & Tudor-style corporate receptions)",
                "The River Club of Jacksonville (35th-floor panoramic downtown private business club)",
                "World Golf Village Renaissance St. Augustine Resort (Nearby 86,000 sq ft convention campus)"
            ]
        },
        "callout": {
            "sub": "FIRST COAST FLY-IN CONVENIENCE",
            "title": "Direct Jacksonville International (JAX) Access • Seamless Resort Delivery",
            "p": "Adrian Saint flies directly into Jacksonville International Airport (JAX), just 20 minutes from Downtown Jacksonville and 35 minutes from Ponte Vedra Beach, delivering turnkey, zero-stress production."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT HYATT REGENCY JACKSONVILLE OR SAWGRASS MARRIOTT?",
                "a": "Yes! Adrian regularly headlines corporate general sessions, finance and logistics summits, and awards galas at Hyatt Regency Jacksonville Riverfront, Sawgrass Marriott, and Ponte Vedra Inn & Club."
            },
            {
                "q": "DOES ADRIAN PERFORM AT GOLF OUTINGS AT TPC SAWGRASS?",
                "a": "Yes! Adrian's interactive mind reading is a huge hit for post-tournament dinners inside the TPC Sawgrass Clubhouse, turning golf retreats into unforgettable evenings."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR JACKSONVILLE AND PONTE VEDRA EVENTS?",
                "a": "Adrian flies directly into Jacksonville International Airport (JAX), 20 minutes from downtown and 35 minutes from Ponte Vedra Beach. All travel is turnkey."
            },
            {
                "q": "IS ADRIAN'S SHOW 100% CLEAN AND HR-APPROVED FOR CORPORATE GROUPS?",
                "a": "Yes, 100%. Adrian's corporate show is completely clean, intelligent, and respectful—keeping executives and guests amazed without ever embarrassing anyone."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT JACKSONVILLE RESORTS?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. For cocktail hours at The River Club or Cummer Gardens, strolling mentalism requires zero AV."
            }
        ]
    },
    {
        "slug": "albuquerque",
        "city": "Albuquerque",
        "state": "NM",
        "state_region": "NM",
        "state_full": "New Mexico",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 ALBUQUERQUE CONVENTION CENTER & RESORT COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Albuquerque</span> for Convention Summits, Resort Galas &amp; Executive Banquets",
        "subhead": "Delivering unforgettable psychological mentalism and interactive mind reading for Albuquerque Convention Center conferences, aerospace and national lab summits, and resort galas across Central New Mexico.",
        "lat": 35.0844,
        "lon": -106.6504,
        "areas": ["Albuquerque", "Bernalillo County", "Downtown Albuquerque", "Old Town", "Uptown Albuquerque", "Rio Rancho", "Central New Mexico"],
        "venue_h2": "Serving Albuquerque's Modernized Convention Center &amp; Scenic Sandia Foothills Resorts",
        "venue_p": "Framed by the Sandia Mountains and anchored by the 600,000-square-foot Albuquerque Convention Center and luxury Pueblo resorts, Albuquerque is New Mexico's premier hub for conferences and scientific summits.",
        "card1": {
            "sub": "CONVENTION CENTERS & PERFORMING ARTS",
            "title": "Statewide Conventions & National Expos",
            "items": [
                "Albuquerque Convention Center (600,000 sq ft facility with 167,000 sq ft exhibit space & Kiva Auditorium)",
                "Kiva Auditorium at ACC (2,300-seat tiered hall for flagship corporate keynotes & assemblies)",
                "Popejoy Hall at UNM (1,985-seat performing arts hall for major corporate & institutional events)",
                "National Hispanic Cultural Center (Unique architectural theater & Plaza Mayor gala spaces)"
            ]
        },
        "card2": {
            "sub": "DOWNTOWN & LUXURY PUEBLO RESORTS",
            "title": "Executive Summits & Resort Galas",
            "items": [
                "Hyatt Regency Tamaya Resort & Spa (500-acre Pueblo resort along the Rio Grande with 29,000 sq ft space)",
                "Sandia Resort & Casino (35,000+ sq ft conference center with panoramic Sandia Mountain views)",
                "Clyde Hotel / DoubleTree by Hilton Downtown (Adjacent to Albuquerque Convention Center)",
                "Hotel Chaco & Hotel Albuquerque at Old Town (Boutique luxury retreats & rooftop Level 5 views)"
            ]
        },
        "card3": {
            "sub": "DISTINCTIVE SOUTHWEST EVENT VENUES",
            "title": "Private Banquets & Cultural Receptions",
            "items": [
                "Albuquerque Museum & Old Town Courtyard (Sculpture garden & gallery corporate receptions)",
                "Anderson Abruzzo International Balloon Museum (Dramatic glass atrium overlooking Balloon Fiesta Park)",
                "Tanoan Country Club & Sandia Golf Club (Championship golf clubhouses for executive dinners)",
                "El Pinto Restaurant & Cantina (Iconic North Valley patio & private hacienda corporate banquets)"
            ]
        },
        "callout": {
            "sub": "SOUTHWEST REGIONAL FLY-IN EASE",
            "title": "Direct Albuquerque International Sunport (ABQ) Access • 10 Minutes to Downtown",
            "p": "Adrian Saint flies directly into Albuquerque International Sunport (ABQ), just 10 minutes from Downtown Albuquerque and 25 minutes from Tamaya and Sandia Resorts, ensuring effortless, punctual production."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT ALBUQUERQUE CONVENTION CENTER OR SANDIA RESORT?",
                "a": "Yes! Adrian regularly headlines corporate general sessions, scientific and engineering conferences, and awards banquets at the Albuquerque Convention Center, Sandia Resort, and Hyatt Regency Tamaya."
            },
            {
                "q": "IS ADRIAN'S SHOW SUITED FOR AEROSPACE, ENERGY & NATIONAL LAB AUDIENCES?",
                "a": "Absolutely. With Sandia National Laboratories and major aerospace contractors in town, Albuquerque audiences appreciate intelligent, analytical psychological mind reading—100% clean and HR-approved."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR ALBUQUERQUE CORPORATE EVENTS?",
                "a": "Adrian flies directly into Albuquerque International Sunport (ABQ), 10 minutes from downtown. All travel is turnkey with zero bulky shipping crates."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT ALBUQUERQUE RESORTS?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider makes sound checks fast and effortless."
            },
            {
                "q": "DOES ADRIAN PERFORM STROLLING MIND READING FOR OLD TOWN OR TAMAYA PATIO MIXERS?",
                "a": "Yes! Adrian's strolling close-up mentalism requires zero AV and is a favorite for sunset cocktail receptions at Hyatt Regency Tamaya, Hotel Chaco, and the Balloon Museum."
            }
        ]
    },
    {
        "slug": "spokane",
        "city": "Spokane",
        "state": "WA",
        "state_region": "WA",
        "state_full": "Washington",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 SPOKANE CONVENTION CENTER & INLAND NORTHWEST COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Spokane</span> for Convention Center Summits, Davenport Galas &amp; Banquets",
        "subhead": "Delivering unforgettable psychological mentalism and interactive mind reading for Spokane Convention Center conferences, Inland Northwest association summits, and historic Davenport galas.",
        "lat": 47.6588,
        "lon": -117.4260,
        "areas": ["Spokane", "Spokane County", "Downtown Spokane", "Riverfront Park", "Spokane Valley", "Coeur d'Alene", "Inland Northwest"],
        "venue_h2": "Serving Spokane's Riverfront Convention Campus &amp; Historic Davenport Collection",
        "venue_p": "Anchored by the scenic Spokane Convention Center along Riverfront Park and the legendary Historic Davenport Hotel Collection, Spokane is the premier convention capital of the Inland Northwest.",
        "card1": {
            "sub": "RIVERFRONT CONVENTION & PERFORMING ARTS",
            "title": "Regional Conventions & Association Summits",
            "items": [
                "Spokane Convention Center (380,000+ sq ft riverfront complex with 120,000 sq ft exhibit hall)",
                "First Interstate Center for the Arts (2,700-seat riverfront theater for flagship corporate keynotes)",
                "Spokane Arena & The Podium (Major regional sports & large-scale corporate assembly venues)",
                "Riverfront Park Pavilion (Iconic illuminated architectural pavilion for outdoor corporate galas)"
            ]
        },
        "card2": {
            "sub": "THE DAVENPORT COLLECTION & RIVERFRONT HOTELS",
            "title": "Executive Summits & Historic Galas",
            "items": [
                "The Historic Davenport, Autograph Collection (1914 landmark with Hall of Doges & Isabella Ballroom)",
                "The Davenport Grand, Autograph Collection (Connected directly to Spokane Convention Center)",
                "The Davenport Tower & Centennial Hotel Spokane (Premier Riverfront Park conference hubs)",
                "The Coeur d'Alene Resort (Nearby luxury lakefront golf & conference resort 35 minutes east)"
            ]
        },
        "card3": {
            "sub": "DISTINCTIVE INLAND NORTHWEST VENUES",
            "title": "Private Banquets & Cultural Receptions",
            "items": [
                "Fox Theater / Martin Woldson Theater (Restored 1931 Art Deco theater for VIP keynote shows)",
                "Northwest Museum of Arts and Culture (MAC) & Campbell House (Historic cultural receptions)",
                "Manito Golf and Country Club & Kalispel Golf and Country Club (Private executive dinners)",
                "Northern Quest Resort & Casino (Kalispel Ballroom & Pend Oreille Pavilion corporate galas)"
            ]
        },
        "callout": {
            "sub": "PACIFIC TIME ZONE FLY-IN EASE",
            "title": "Direct Spokane International (GEG) Access • 12 Minutes to Downtown",
            "p": "Based in the Pacific Time Zone, Adrian Saint flies seamlessly into Spokane International Airport (GEG) just 12 minutes from Downtown Spokane and The Davenport Grand—delivering punctual, turnkey production."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT SPOKANE CONVENTION CENTER OR THE DAVENPORT GRAND?",
                "a": "Yes! Adrian regularly headlines regional association conventions, healthcare and agriculture summits, and awards banquets at the Spokane Convention Center, The Davenport Grand, and The Historic Davenport."
            },
            {
                "q": "DOES ADRIAN ALSO COVER NEARBY COEUR D'ALENE RESORT EVENTS?",
                "a": "Yes! Located just 35 minutes east of Downtown Spokane, The Coeur d'Alene Resort is seamlessly covered under Adrian's Inland Northwest travel routing."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR SPOKANE CORPORATE EVENTS?",
                "a": "Adrian flies directly into Spokane International Airport (GEG), 12 minutes from downtown hotels, in the same Pacific Time Zone. All travel is turnkey."
            },
            {
                "q": "IS ADRIAN'S SHOW 100% CLEAN AND HR-APPROVED FOR CORPORATE GROUPS?",
                "a": "Yes, 100%. Adrian's corporate show is completely clean, engaging, and respectful—making your event committee look brilliant without ever embarrassing anyone."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT SPOKANE VENUES?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist footprint works smoothly with in-house AV teams."
            }
        ]
    },
    {
        "slug": "madison",
        "city": "Madison",
        "state": "WI",
        "state_region": "WI",
        "state_full": "Wisconsin",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 MADISON MONONA TERRACE & CAPITOL SQUARE COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Madison</span> for Monona Terrace Summits, Biotech Galas &amp; Executive Banquets",
        "subhead": "Delivering intelligent psychological mentalism and interactive mind reading for Monona Terrace conventions, biotech and healthcare summits, and lakefront galas across Madison and South Central Wisconsin.",
        "lat": 43.0731,
        "lon": -89.4012,
        "areas": ["Madison", "Dane County", "Capitol Square", "Lake Monona", "Lake Mendota", "Middleton", "Verona", "South Central Wisconsin"],
        "venue_h2": "Serving Frank Lloyd Wright's Monona Terrace &amp; Capitol Square Executive Venues",
        "venue_p": "Built on an isthmus between Lakes Mendota and Monona—and anchored by Frank Lloyd Wright's iconic Monona Terrace, Epic Systems, and UW-Madison research leaders—Madison is a thriving hub for biotech, tech, and association conferences.",
        "card1": {
            "sub": "LAKEFRONT CONVENTION & CIVIC HUBS",
            "title": "Statewide Conventions & Biotech Summits",
            "items": [
                "Monona Terrace Community and Convention Center (Frank Lloyd Wright-designed 250,000 sq ft hub)",
                "Exhibition Hall & Grand Terrace at Monona Terrace (Panoramic Lake Monona rooftop galas)",
                "Alliant Energy Center (Exhibition Hall & Veterans Memorial Coliseum for large regional expos)",
                "Overture Center for the Arts (2,250-seat Overture Hall & Capitol Theater corporate keynotes)"
            ]
        },
        "card2": {
            "sub": "CAPITOL SQUARE & LAKEFRONT LUXURY HOTELS",
            "title": "Executive Summits & Awards Banquets",
            "items": [
                "The Edgewater (Iconic Lake Mendota luxury hotel with Grand Ballroom & waterfront Plaza)",
                "Hilton Madison Monona Terrace (Connected directly via skywalk to Monona Terrace)",
                "The Concourse Hotel and Governor's Club (Capitol Square premier executive conference hub)",
                "AC Hotel Madison Downtown & Hotel Indigo Madison (Boutique leadership offsites)"
            ]
        },
        "card3": {
            "sub": "ACADEMIC, CULTURAL & GOLF VENUES",
            "title": "Private Banquets & VIP Receptions",
            "items": [
                "Memorial Union & Union South at UW-Madison (Iconic Lake Mendota terrace & Varsity Hall)",
                "Garver Feed Mill & Olbrich Botanical Gardens (Architectural & conservatory corporate galas)",
                "Bishops Bay Country Club & Nakoma Golf Club (Private Lake Mendota executive dinners)",
                "Madison Museum of Contemporary Art (MMoCA) & Discovery Building (Science & biotech mixers)"
            ]
        },
        "callout": {
            "sub": "SOUTH CENTRAL WISCONSIN FLY-IN EASE",
            "title": "Direct Dane County Regional (MSN) Access • 12 Minutes to Capitol Square",
            "p": "Adrian Saint flies directly into Dane County Regional Airport (MSN) just 12 minutes from Monona Terrace and Capitol Square—or connects seamlessly via Milwaukee (MKE) and Chicago—delivering turnkey production."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT MONONA TERRACE OR THE EDGEWATER IN MADISON?",
                "a": "Yes! Adrian regularly headlines corporate general sessions, biotech and healthcare summits, and awards banquets at Monona Terrace, Hilton Madison, The Edgewater, and The Concourse Hotel."
            },
            {
                "q": "IS ADRIAN'S SHOW SUITED FOR HEALTHCARE IT, BIOTECH & ACADEMIC AUDIENCES?",
                "a": "Absolutely. With Madison's high concentration of healthcare IT, biotech, and university leaders, Adrian's sharp, psychological mind reading captivates analytical minds while staying 100% clean and HR-approved."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR MADISON CORPORATE EVENTS?",
                "a": "Adrian flies directly into Dane County Regional Airport (MSN), located 12 minutes from Capitol Square. All travel is turnkey and self-managed."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT MONONA TERRACE?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider works smoothly with in-house AV teams."
            },
            {
                "q": "DOES ADRIAN PERFORM STROLLING MIND READING ON THE EDGEWATER PLAZA OR MONONA ROOFTOP?",
                "a": "Yes! Adrian's strolling close-up mentalism requires zero AV and is a favorite for sunset lakefront cocktail receptions at The Edgewater, Monona Terrace rooftop, and Memorial Union."
            }
        ]
    },
    {
        "slug": "lexington",
        "city": "Lexington",
        "state": "KY",
        "state_region": "KY",
        "state_full": "Kentucky",
        "country": "US",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 LEXINGTON CENTRAL BANK CENTER & BLUEGRASS COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Lexington</span> for Central Bank Center Summits, Bluegrass Galas &amp; Banquets",
        "subhead": "Delivering unforgettable psychological mentalism and interactive mind reading for Central Bank Center conventions, equine and bourbon executive retreats, and awards banquets across Lexington and the Bluegrass Region.",
        "lat": 38.0406,
        "lon": -84.5037,
        "areas": ["Lexington", "Fayette County", "Downtown Lexington", "Distillery District", "Georgetown", "Keeneland", "Bluegrass Region Kentucky"],
        "venue_h2": "Serving Lexington's Expanded Central Bank Center &amp; Iconic Bluegrass Estates",
        "venue_p": "Anchored by the newly expanded $310M Central Bank Center, historic Keeneland hospitality venues, and luxury downtown hotels, Lexington delivers signature Southern corporate hospitality in the heart of the Bluegrass.",
        "card1": {
            "sub": "EXPANDED CONVENTION & ARENA COMPLEX",
            "title": "Statewide Conventions & Flagship Galas",
            "items": [
                "Central Bank Center (Expanded 200,000+ sq ft convention complex, 100,000 sq ft exhibit hall & 24,000 sq ft ballroom)",
                "Rupp Arena at Central Bank Center (Flagship 20,000-seat arena & VIP corporate hospitality suites)",
                "Lexington Opera House (Historic 1886 Victorian theater for distinguished corporate keynotes)",
                "University of Kentucky Gatton Student Center (Modern campus conference & grand ballroom complex)"
            ]
        },
        "card2": {
            "sub": "DOWNTOWN & BLUEGRASS RESORT HOTELS",
            "title": "Executive Summits & Corporate Banquets",
            "items": [
                "Lexington Marriott City Center (Modern luxury downtown hotel steps from Central Bank Center)",
                "21c Museum Hotel Lexington (Boutique contemporary art hotel in the historic Fayette National Bank)",
                "Hyatt Regency Lexington (Connected directly via indoor walkway to Central Bank Center)",
                "The Campbell House Lexington, Curio Collection (Classic Bluegrass hospitality & Barn Ballroom)"
            ]
        },
        "card3": {
            "sub": "EQUINE, BOURBON & COUNTRY CLUB VENUES",
            "title": "VIP Retreats & Signature Bluegrass Galas",
            "items": [
                "Keeneland Race Course Hospitality Suites (Entertainment Pavilion & Keene Barn private corporate galas)",
                "Castle & Key Distillery & Woodford Reserve (Iconic Bourbon Trail private estate executive dinners)",
                "The Kentucky Castle in Versailles (Unique limestone castle venue for memorable corporate galas)",
                "Idle Hour Country Club & Griffin Gate Golf Club (Championship golf & private club banquets)"
            ]
        },
        "callout": {
            "sub": "BLUEGRASS REGION FLY-IN EASE",
            "title": "Direct Blue Grass Airport (LEX) Access • 12 Minutes to Downtown",
            "p": "Adrian Saint flies directly into Blue Grass Airport (LEX) just 12 minutes from Downtown Lexington and Keeneland, with Cincinnati (CVG) and Louisville (SDF) nearby—delivering punctual, turnkey corporate entertainment."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONFERENCES AT CENTRAL BANK CENTER OR HYATT REGENCY LEXINGTON?",
                "a": "Yes! Adrian regularly headlines corporate general sessions, regional association conventions, and awards banquets at Central Bank Center, Hyatt Regency Lexington, and Lexington Marriott City Center."
            },
            {
                "q": "DOES ADRIAN PERFORM AT KEENELAND OR BOURBON TRAIL CORPORATE RETREATS?",
                "a": "Yes! Adrian's self-contained parlor and strolling mentalism packages require zero bulky equipment, making them ideal for private corporate dinners at Keeneland, The Kentucky Castle, and historic distilleries."
            },
            {
                "q": "HOW DO TRAVEL LOGISTICS WORK FOR LEXINGTON CORPORATE EVENTS?",
                "a": "Adrian flies directly into Blue Grass Airport (LEX), located 12 minutes from Downtown Lexington. All travel is turnkey and self-managed."
            },
            {
                "q": "IS ADRIAN'S SHOW 100% CLEAN AND HR-APPROVED FOR CORPORATE GROUPS?",
                "a": "Yes, 100%. Adrian's corporate show is completely clean, warm, and respectful—celebrating your team and guests without ever embarrassing anyone."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT LEXINGTON VENUES?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. His minimalist rider ensures fast, effortless sound checks."
            }
        ]
    },
    {
        "slug": "montreal",
        "city": "Montreal",
        "state": "QC",
        "state_region": "QC",
        "state_full": "Quebec",
        "country": "CA",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 MONTREAL PALAIS DES CONGRÈS & OLD MONTREAL COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Montreal</span> for Palais des Congrès Summits, International Galas &amp; Retreats",
        "subhead": "Delivering world-class psychological mentalism and interactive mind reading for international conventions at Palais des Congrès, Old Montreal executive galas, and aerospace and AI summits across Greater Montreal.",
        "lat": 45.5017,
        "lon": -73.5673,
        "areas": ["Montreal", "Downtown Montreal", "Old Montreal", "Quartier International", "Griffintown", "Westmount", "Greater Montreal"],
        "venue_h2": "Serving Montreal's Palais des Congrès &amp; Iconic Five-Star Downtown Landmarks",
        "venue_p": "One of North America's premier international convention destinations—renowned for AI, aerospace, gaming, and life sciences—Montreal pairs the iconic Palais des Congrès with world-class luxury hotels and Old Montreal heritage venues.",
        "card1": {
            "sub": "INTERNATIONAL CONVENTION CAMPUS",
            "title": "Global Conventions & Flagship Keynotes",
            "items": [
                "Palais des Congrès de Montréal (550,000+ sq ft iconic glass-facade international convention center)",
                "Place des Arts — Salle Wilfrid-Pelletier & Théâtre Maisonneuve (Major international keynote halls)",
                "Centre Sheraton Montreal (47,000+ sq ft downtown convention hotel & Ballroom)",
                "Le Westin Montréal (Directly connected to Palais des Congrès via the Underground City)"
            ]
        },
        "card2": {
            "sub": "FIVE-STAR & HISTORIC LUXURY HOTELS",
            "title": "Executive Summits & Black-Tie Banquets",
            "items": [
                "Fairmont The Queen Elizabeth (Iconic landmark with 45,000+ sq ft & Espace C2 innovation hub)",
                "The Ritz-Carlton, Montreal (Five-Diamond Golden Square Mile icon & Oval Room)",
                "Four Seasons Hotel Montreal (Ultra-luxury Golden Square Mile sanctuary & ballroom suites)",
                "Hotel William Gray & Auberge Saint-Antoine Style Boutique Venues in Old Montreal"
            ]
        },
        "card3": {
            "sub": "OLD MONTREAL & CULTURAL LANDMARKS",
            "title": "Private Galas & VIP Receptions",
            "items": [
                "Windsor Station — Salle des Pas Perdus & Le Windsor Ballrooms (Historic gilded Victorian elegance)",
                "Marché Bonsecours & Montreal Science Centre (Old Port waterfront convention & gala halls)",
                "Montreal Museum of Fine Arts (MBAM — sophisticated gallery & Bourgie Hall corporate receptions)",
                "Mount Stephen Club & Saint James's Club of Montreal (Prestigious private executive dining)"
            ]
        },
        "callout": {
            "sub": "INTERNATIONAL CROSS-BORDER EASE",
            "title": "Direct Montréal-Trudeau (YUL) Access • Zero Freight Customs Carnet",
            "p": "Adrian Saint performs internationally across North America. Because his psychological mentalism requires zero heavy stage crates, flying into Montréal-Pierre Elliott Trudeau International Airport (YUL) involves zero freight customs delays."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE INTERNATIONAL CONVENTIONS AT PALAIS DES CONGRÈS DE MONTRÉAL?",
                "a": "Yes! Adrian regularly headlines international association conventions, AI and tech summits, and gala banquets at Palais des Congrès, Fairmont The Queen Elizabeth, and Le Windsor Ballrooms for crowds of 100 to 3,000+."
            },
            {
                "q": "HOW DO CROSS-BORDER TRAVEL AND CUSTOMS WORK FOR MONTREAL EVENTS?",
                "a": "Because Adrian Saint performs psychological mentalism with zero bulky stage props or merchandise, there are zero customs freight headaches. He flies into Montréal-Trudeau (YUL) with turnkey, carry-on production."
            },
            {
                "q": "IS ADRIAN'S SHOW CULTURALLY ADAPTABLE FOR INTERNATIONAL & BILINGUAL AUDIENCES?",
                "a": "Yes! Adrian's visual, interactive psychological demonstrations engage international attendees from across Canada, the US, and Europe—100% clean, polished, and HR-approved."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT MONTREAL LUXURY HOTELS?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. He coordinates smoothly with Encore Canada and in-house AV engineers."
            },
            {
                "q": "DOES ADRIAN PERFORM STROLLING MIND READING FOR OLD MONTREAL COCKTAIL RECEPTIONS?",
                "a": "Yes! Adrian's strolling close-up mentalism requires zero AV and is a huge hit for Old Montreal cocktail hours, Ritz-Carlton Oval Room dinners, and Golden Square Mile VIP receptions."
            }
        ]
    },
    {
        "slug": "calgary",
        "city": "Calgary",
        "state": "AB",
        "state_region": "AB",
        "state_full": "Alberta",
        "country": "CA",
        "phone": "(833) 570-5966",
        "phone_clean": "18335705966",
        "phone_e164": "+18335705966",
        "badge": "📍 CALGARY BMO CENTRE & TELUS CONVENTION COVERAGE",
        "h1": "Corporate Magician &amp; Mentalist in <span class=\"hero-headline-highlight\">Calgary</span> for BMO Centre Conventions, Energy Summits &amp; Executive Galas",
        "subhead": "Delivering world-class psychological mentalism and interactive mind reading for expanded BMO Centre expos, TELUS Convention Centre summits, and energy and finance galas across Calgary and Southern Alberta.",
        "lat": 51.0447,
        "lon": -114.0719,
        "areas": ["Calgary", "Downtown Calgary", "Stampede Park", "Stephen Avenue", "Eau Claire", "Kananaskis", "Southern Alberta"],
        "venue_h2": "Serving Calgary's Newly Expanded BMO Centre, TELUS Convention Centre &amp; Luxury Hotels",
        "venue_p": "Anchored by the brand-new 1-million-square-foot BMO Centre expansion at Stampede Park, the TELUS Convention Centre, and Canada's corporate energy headquarters, Calgary is Western Canada's premier convention hub.",
        "card1": {
            "sub": "TIER-1 CONVENTION & EXHIBITION CENTERS",
            "title": "International Conventions & Energy Summits",
            "items": [
                "BMO Centre at Stampede Park (Newly expanded 1M+ sq ft Tier-1 convention facility & Champions Ballroom)",
                "Calgary TELUS Convention Centre (122,000+ sq ft downtown complex connected via +15 Skywalk)",
                "Arts Commons — Jack Singer Concert Hall (2,000-seat flagship downtown keynote theater)",
                "BMO Centre Pavilion & Palomino Room (Premier large-scale corporate gala & Stampede hospitality)"
            ]
        },
        "card2": {
            "sub": "DOWNTOWN FIVE-STAR & SKYWALK HOTELS",
            "title": "Executive Summits & Corporate Banquets",
            "items": [
                "Fairmont Palliser (Historic 1914 luxury landmark with Crystal Ballroom & Oak Room)",
                "Hyatt Regency Calgary (Directly connected to TELUS Convention Centre with 33,000 sq ft event space)",
                "Calgary Marriott Downtown Hotel & The Westin Calgary (+15 Skywalk corporate meeting hubs)",
                "Hotel Arts & The Dorian, Autograph Collection (Chic boutique hotels for executive retreats)"
            ]
        },
        "card3": {
            "sub": "ICONIC ALBERTA & ROCKIES VENUES",
            "title": "Private Galas & VIP Receptions",
            "items": [
                "Studio Bell, Home of the National Music Centre (Architectural landmark for upscale corporate galas)",
                "The Calgary Petroleum Club & Ranchmen's Club (Prestigious private business clubs on Stephen Ave)",
                "WinSport Canada Olympic Park — Markin MacPhail Centre (Panoramic corporate summit halls)",
                "Pomeroy Kananaskis Mountain Lodge (Nearby Canadian Rockies corporate retreat sanctuary)"
            ]
        },
        "callout": {
            "sub": "WESTERN CANADA FLY-IN EASE",
            "title": "Direct Calgary International (YYC) Access • Zero Freight Customs Delays",
            "p": "With direct flights into Calgary International Airport (YYC) just 20 minutes from Downtown Calgary and Stampede Park—and zero heavy props requiring customs carnet—Adrian Saint delivers seamless cross-border entertainment."
        },
        "faqs": [
            {
                "q": "CAN ADRIAN HEADLINE CONVENTIONS AT THE EXPANDED BMO CENTRE OR TELUS CONVENTION CENTRE?",
                "a": "Yes! Adrian regularly headlines international conventions, energy and finance summits, and gala banquets at BMO Centre at Stampede Park, Calgary TELUS Convention Centre, and Fairmont Palliser for crowds of 100 to 3,500+."
            },
            {
                "q": "HOW DO CROSS-BORDER TRAVEL AND CUSTOMS WORK FOR CALGARY EVENTS?",
                "a": "Because Adrian Saint performs psychological mentalism with zero bulky stage props or merchandise, there are zero customs freight headaches. He flies directly into Calgary International Airport (YYC) with turnkey carry-on production."
            },
            {
                "q": "IS ADRIAN'S SHOW SUITED FOR ENERGY, FINANCE & ENGINEERING EXECUTIVES IN CALGARY?",
                "a": "Absolutely. Calgary's executive and engineering leaders love Adrian's intelligent, analytical approach to mind reading—100% clean, respectful, and HR-approved."
            },
            {
                "q": "WHAT TECHNICAL SETUP DOES ADRIAN REQUIRE AT CALGARY HOTELS & CONVENTION CENTERS?",
                "a": "Adrian requires only a wireless handheld or lavalier microphone connected to house sound. He coordinates smoothly with Encore Canada and in-house AV teams."
            },
            {
                "q": "DOES ADRIAN PERFORM FOR PRIVATE DINNERS AT THE CALGARY PETROLEUM CLUB OR KANANASKIS?",
                "a": "Yes! Adrian frequently performs strolling close-up mentalism and intimate after-dinner shows for executive retreats at the Calgary Petroleum Club, Studio Bell, and Kananaskis."
            }
        ]
    }
]

created_files = []

for c in GROUP_E_CITIES:
    slug = c["slug"]
    city = c["city"]
    state = c["state"]
    state_region = c["state_region"]
    state_full = c["state_full"]
    country = c["country"]
    phone = c["phone"]
    phone_clean = c["phone_clean"]
    phone_e164 = c["phone_e164"]
    canon_url = f"https://adriansaintmentalist.com/corporate-magician-{slug}"
    title_str = f"Corporate Magician &amp; Mentalist {city}, {state} | Adrian Saint"
    desc_str = f"Book the top Corporate Magician & Mentalist in {city}, {state}. Adrian Saint delivers interactive mind reading for corporate conventions, leadership summits, and executive galas."
    keywords_str = f"Corporate Magician & Mentalist {city}, {city} Corporate Entertainment, Mind Reader {city} {state}, {c['areas'][1]} Magician, {state_full} Corporate Magician, Adrian Saint Mentalist"

    html = base_html

    # 1. Title and Canonical
    html = sub_once(r'<title>.*?</title>', f'<title>{title_str}</title>', html, label=f'{slug} title')
    html = sub_once(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{canon_url}"', html, label=f'{slug} canonical')

    # 2. Meta Tags
    html = sub_once(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{canon_url}"', html, label=f'{slug} og:url')
    html = sub_once(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{title_str}"', html, label=f'{slug} og:title')
    html = sub_once(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{desc_str}"', html, label=f'{slug} og:description')
    html = sub_once(r'<meta name="twitter:title" content="[^"]*"', f'<meta name="twitter:title" content="{title_str}"', html, label=f'{slug} twitter:title')
    html = sub_once(r'<meta name="twitter:description" content="[^"]*"', f'<meta name="twitter:description" content="{desc_str}"', html, label=f'{slug} twitter:description')
    html = sub_once(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{desc_str}"', html, label=f'{slug} description')
    html = sub_once(r'<meta name="keywords" content="[^"]*"', f'<meta name="keywords" content="{keywords_str}"', html, label=f'{slug} keywords')

    # 3. JSON-LD Schema (All 10 FAQ items use valid acceptedAnswer format)
    faq_entities = []
    for f_item in c["faqs"]:
        faq_entities.append({
            "@type": "Question",
            "name": f_item["q"],
            "acceptedAnswer": {
                "@type": "Answer",
                "text": f_item["a"]
            }
        })
    standard_faqs = [
        (
            "HOW FAR IN ADVANCE SHOULD WE HOLD OUR EVENT DATE?",
            "Peak dates during spring and fall convention seasons (March through June, September through November) and December holiday banquets book 6 to 12 months in advance. Early holds are recommended to lock in date exclusivity."
        ),
        (
            "WHAT TYPES OF CORPORATE AUDIENCES ENJOY ADRIAN'S SHOW THE MOST?",
            "Adrian's performance is designed specifically for sophisticated adult corporate groups including tech summits, finance and insurance conferences, healthcare and pharma banquets, executive retreats, and national franchise meetings."
        ),
        (
            "WHAT IS THE DIFFERENCE BETWEEN CLOSE-UP STROLLING AND THE STAGE SHOW?",
            "Strolling mind reading takes place during cocktail hours or networking mixers where Adrian moves among small groups, performing intimate miracles inches away. The stage show is a unified theatrical presentation for the entire room from 30 to 60 minutes."
        ),
        (
            "CAN ADRIAN CUSTOMIZE HIS ROUTINES TO FEATURE OUR COMPANY THEME OR PRODUCT?",
            "Yes! Adrian collaborates with corporate event planners to seamlessly incorporate company milestones, key branding messaging, CEO predictions, or customized reveals into the mentalism demonstrations."
        ),
        (
            "HOW DO WE RECEIVE A CUSTOM FEE PROPOSAL FOR OUR EVENT?",
            "Simply submit the availability hold form on this page or call our direct booking office. You will receive a transparent, all-inclusive proposal within 24 to 48 hours."
        )
    ]
    for q_text, a_text in standard_faqs:
        faq_entities.append({
            "@type": "Question",
            "name": q_text,
            "acceptedAnswer": {
                "@type": "Answer",
                "text": a_text
            }
        })

    area_entities = []
    for a_name in c["areas"]:
        is_admin = any(k in a_name for k in ("County", "Metro", "Area", "District", "Region", "Connecticut", "New Jersey", "New York", "Roads", "Carolina", "Florida", "Mexico", "Northwest", "Wisconsin", "Kentucky", "Alberta", "Montreal"))
        area_entities.append({
            "@type": "AdministrativeArea" if is_admin else "City",
            "name": a_name
        })

    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": [
                    "EntertainmentBusiness",
                    "ProfessionalService"
                ],
                "@id": f"{canon_url}#service",
                "name": f"Adrian Saint - Corporate Magician & Mentalist {city}",
                "url": canon_url,
                "telephone": phone_e164,
                "email": "adrian@saintmentalist.com",
                "priceRange": "$$$",
                "image": "https://adriansaintmentalist.com/images/adrian_saint_about_portrait.jpg",
                "description": f"Adrian Saint is the premier corporate mentalist and mind reader in {city}, {state_full}, delivering interactive psychological entertainment for convention expos, corporate leadership summits, and national galas.",
                "address": {
                    "@type": "PostalAddress",
                    "addressLocality": city,
                    "addressRegion": state_region,
                    "addressCountry": country
                },
                "geo": {
                    "@type": "GeoCoordinates",
                    "latitude": c["lat"],
                    "longitude": c["lon"]
                },
                "areaServed": area_entities,
                "sameAs": [
                    "https://www.linkedin.com/in/adriansaintmentalist/",
                    "https://www.instagram.com/ocmentalist/",
                    "https://www.youtube.com/@ocmentalist",
                    "https://www.facebook.com/ocmentalist/",
                    "https://x.com/sainttwins",
                    "https://www.yelp.com/biz/adrian-and-john-the-saint-twins-irvine",
                    "https://www.ocmentalist.com"
                ]
            },
            {
                "@type": "Person",
                "@id": "https://adriansaintmentalist.com/#adrian",
                "name": "Adrian Saint",
                "jobTitle": "Corporate Mentalist & Mind Reader",
                "url": "https://adriansaintmentalist.com",
                "email": "adrian@saintmentalist.com",
                "telephone": phone_e164,
                "sameAs": [
                    "https://www.linkedin.com/in/adriansaintmentalist/",
                    "https://www.instagram.com/ocmentalist/",
                    "https://www.youtube.com/@ocmentalist",
                    "https://www.facebook.com/ocmentalist/",
                    "https://x.com/sainttwins",
                    "https://www.yelp.com/biz/adrian-and-john-the-saint-twins-irvine",
                    "https://www.ocmentalist.com"
                ]
            },
            {
                "@type": "FAQPage",
                "@id": f"{canon_url}#faq",
                "mainEntity": faq_entities
            }
        ]
    }
    json_ld_str = json.dumps(json_ld, indent=2)
    html = sub_once(
        r'<script id="geo-jsonld-script".*?</script>',
        f'<script id="geo-jsonld-script" type="application/ld+json">\n{json_ld_str}\n  </script>',
        html,
        flags=re.DOTALL,
        label=f'{slug} json-ld'
    )

    # 4. Hero Section
    html = sub_once(
        r'<div class="section-badge">\s*<span>📍.*?</span>\s*</div>',
        f'<div class="section-badge">\n              <span>{c["badge"]}</span>\n            </div>',
        html,
        label=f'{slug} hero badge'
    )

    html = sub_once(
        r'<h1 class="hero-headline">.*?</h1>',
        f'<h1 class="hero-headline">\n              {c["h1"]}\n            </h1>',
        html,
        flags=re.DOTALL,
        label=f'{slug} hero h1'
    )

    html = sub_once(
        r'<p class="hero-subheadline">.*?</p>',
        f'<p class="hero-subheadline">\n              {c["subhead"]}\n            </p>',
        html,
        flags=re.DOTALL,
        label=f'{slug} hero subhead'
    )

    # Hero Form Values
    html = sub_once(
        r'name="_subject" value="[^"]*"',
        f'name="_subject" value="New Fast-Track Date Hold Request - {city} - Adrian Saint"',
        html,
        label=f'{slug} form subject'
    )
    html = sub_once(
        r'name="event_city" value="[^"]*"',
        f'name="event_city" value="{city}, {state}"',
        html,
        label=f'{slug} form city'
    )

    # 5. Ticker Title
    html = sub_once(
        r'<div class="ticker-title">Trusted by Top Global Brands & Aurora Event Producers</div>',
        f'<div class="ticker-title">Trusted by Top Global Brands &amp; {city} Event Producers</div>',
        html,
        label=f'{slug} ticker title'
    )

    # 6. Venue Section
    c1 = c["card1"]
    c2 = c["card2"]
    c3 = c["card3"]
    callout = c["callout"]

    def build_bullets(items):
        return "\n              ".join([f"<li>{it}</li>" for it in items])

    venue_section_html = f'''<!-- 5.5 {city.upper()} PREMIER VENUES & LOCAL COVERAGE -->
    <section id="{slug}-venues" class="section-padding section-divider" style="background-color: var(--bg-card);">
      <div class="container">
        <div class="section-header">
          <div class="section-badge">{c["badge"]}</div>
          <h2 class="text-gradient-gold">{c["venue_h2"]}</h2>
          <p>{c["venue_p"]}</p>
        </div>

        <div class="grid-3" style="gap: 2rem; margin-bottom: 3.5rem;">
          <!-- Venue Card 1 -->
          <div class="service-card-interactive gold-glow-card" style="padding: 2.25rem 2rem;">
            <div style="font-size: 0.8rem; font-weight: 700; color: var(--accent-gold); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.75rem;">
              {c1["sub"]}
            </div>
            <h3 style="font-size: 1.35rem; color: #FFFFFF; margin-bottom: 1rem; font-weight: 700;">{c1["title"]}</h3>
            <ul class="service-features" style="margin-bottom: 0;">
              {build_bullets(c1["items"])}
            </ul>
          </div>

          <!-- Venue Card 2 -->
          <div class="service-card-interactive gold-glow-card" style="padding: 2.25rem 2rem;">
            <div style="font-size: 0.8rem; font-weight: 700; color: var(--accent-gold); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.75rem;">
              {c2["sub"]}
            </div>
            <h3 style="font-size: 1.35rem; color: #FFFFFF; margin-bottom: 1rem; font-weight: 700;">{c2["title"]}</h3>
            <ul class="service-features" style="margin-bottom: 0;">
              {build_bullets(c2["items"])}
            </ul>
          </div>

          <!-- Venue Card 3 -->
          <div class="service-card-interactive gold-glow-card" style="padding: 2.25rem 2rem;">
            <div style="font-size: 0.8rem; font-weight: 700; color: var(--accent-gold); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.75rem;">
              {c3["sub"]}
            </div>
            <h3 style="font-size: 1.35rem; color: #FFFFFF; margin-bottom: 1rem; font-weight: 700;">{c3["title"]}</h3>
            <ul class="service-features" style="margin-bottom: 0;">
              {build_bullets(c3["items"])}
            </ul>
          </div>

        </div>

        <!-- Local Logistics Advantage Callout Box -->
        <div class="concierge-box gold-glow-card" style="background: rgba(17,19,28,0.95); border: 1px solid var(--border-gold-glow); border-radius: 18px; padding: 2.25rem; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1.5rem;">
          <div style="max-width: 650px;">
            <div style="font-size: 0.8rem; font-weight: 700; color: var(--accent-gold); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.5rem;">
              {callout["sub"]}
            </div>
            <h4 style="font-size: 1.25rem; color: #FFFFFF; margin-bottom: 0.5rem; font-weight: 700;">{callout["title"]}</h4>
            <p style="color: var(--text-silver); font-size: 0.95rem; line-height: 1.6; margin: 0;">
              {callout["p"]}
            </p>
          </div>
          <a href="tel:{phone_clean}" class="btn btn-gold" style="white-space: nowrap; text-decoration: none;">
            <span>Speak With Booking Office</span>
          </a>
        </div>

      </div>
    </section>'''

    html = sub_once(
        r'<!-- 5\.5 AURORA PREMIER VENUES & LOCAL COVERAGE -->\s*<section id="aurora-venues".*?</section>',
        venue_section_html,
        html,
        flags=re.DOTALL,
        label=f'{slug} venue section'
    )

    # 7. Localized FAQs (Replace first 5 FAQs)
    faq_items_html = []
    for i, f_it in enumerate(c["faqs"]):
        is_active = ' active' if i == 0 else ''
        faq_items_html.append(f'''          <!-- Location Question {i+1} -->
          <div class="faq-item{is_active}">
            <div class="faq-question">
              <div class="faq-question-content">
                <span class="faq-question-title">{f_it["q"]}</span>
              </div>
              <svg class="faq-chevron" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                <path d="M6 9l6 6 6-6"/>
              </svg>
            </div>
            <div class="faq-answer">
              <p>{f_it["a"]}</p>
            </div>
          </div>''')

    new_faqs_str = "\n\n".join(faq_items_html)

    html = sub_once(
        r'<!-- Location Question 1 -->.*?<!-- Question 6 -->',
        f'{new_faqs_str}\n\n          <!-- Question 6 -->',
        html,
        flags=re.DOTALL,
        label=f'{slug} faqs'
    )

    # 8. Bottom Booking Card Availability Badge
    html = sub_once(
        r"<span>Check Adrian's Availability For Your Next Aurora Event</span>",
        f"<span>Check Adrian's Availability For Your Next {city} Event</span>",
        html,
        label=f'{slug} bottom badge'
    )

    # 9. Phone Replacements
    if phone_clean != "18335705966":
        html = html.replace("tel:18335705966", f"tel:{phone_clean}")
        html = html.replace("+18335705966", phone_e164)
        html = html.replace("1 (833) 570-5966", f"1 {phone}")
        html = html.replace("(833) 570-5966", phone)

    out_filename = f"corporate-magician-{slug}.html"
    with open(out_filename, 'w', encoding='utf-8') as out_f:
        out_f.write(html)

    created_files.append(out_filename)
    print(f"Generated {out_filename} ({len(html)} bytes)")

print(f"\nSuccessfully generated all {len(created_files)} Group E location pages!")
