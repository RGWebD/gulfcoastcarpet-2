# facts.py: the ONLY file you fill per client. Every value must come from a real source
# (Google profile, their site, Facebook). Unknown? Use None / [] and the section disappears.
# Sources go in ../notes.md (private), never here as on-page text.

NAME   = "Gulf Coast Carpet and Upholstery Cleaning"
SHORT  = "Gulf Coast Carpet"
REPO   = "gulfcoastcarpet-2"
BASE   = f"https://rgwebd.github.io/{REPO}/"
TYPE   = "HomeAndConstructionBusiness"
TRADE  = "carpet and upholstery cleaning"
KICKER = "Family owned in Fort Myers, FL"
H1     = "Carpets, couches and tile|that look new again."
LEDE   = "When you call us, you get the owner or a family member. Truck-mounted hot water extraction for homes and businesses across Fort Myers, Lee and Collier Counties."
PHONE  = "(239) 482-6663"
EMAIL  = "gulfcoastcarpetcleaning@comcast.net"
ADDRESS = dict(street="13300 S Cleveland Ave", city="Fort Myers", region="FL", zip="33907")
CITY, REGION = "Fort Myers", "FL"
AREAS  = ["Fort Myers", "Lee County", "Collier County"]
CID    = "17704487993703747143"
GEO    = (26.548929, -81.8751273)
TZ     = "America/New_York"
HOURS  = None
RATING, RCOUNT = 4.8, None
SAMEAS = ["https://www.facebook.com/pages/Gulf-Coast-Carpet-and-Upholstery-Cleaning/122451767808587"]
OWNER  = "Chris & Kelly Hildenbrand"

PALETTE = dict(bg="#06304f", ink="#f4fbff", paper="#f2f9fc", text="#0b2a40", brand="#1f9bd1", accent="#ffd21f", muted="#5b7688")
FONTS   = dict(display="Lilita One", body="Nunito Sans")
LOGO_SVG = None

HERO    = "p01"
ABOUT_PHOTO = "p01"
GALLERY = ["p02", "p04", "p05", "p06"]

SERVICE_PAGES = False
SERVICES = [
  dict(name="Carpet & Rug Cleaning", slug="carpet-cleaning", short="Hot water extraction that leaves carpet barely damp, with free deodorizer.", photo="p05",
       body=["Our hot water extraction cleaning method is the most effective way to completely and safely clean your carpets and remove stains. It is safe on all types of carpet, including wool and nylon blends, and our powerful truck mounted machines leave your carpet barely damp.",
             "We clean all types of carpets, mattresses, and area rugs, including throw rugs. Free deodorizer comes with every cleaning."],
       includes=["Hot water extraction", "Area and throw rugs", "Free deodorizer", "Wax and gum removal"]),
  dict(name="Upholstery & Fabric Cleaning", slug="upholstery-cleaning", short="Every seat cleaned front, back and sides, with both sides of reversible cushions.", photo="p04",
       body=["We start upholstery cleaning by pre-spraying the entire area to be cleaned and then allowing it to penetrate, focusing on any marks or stains. We clean the entire seat, front, back and sides, paying particular attention to the head rests, arm rests and where your feet knock at the bottom.",
             "If the cushions turn over we will clean both sides of the cushions for you as well. As with our carpet cleaning we deodorize all upholstery."],
       includes=["Sofas, sectionals and chairs", "Both sides of reversible cushions", "Mattress cleaning", "Deodorized upholstery"]),
  dict(name="Tile & Grout Cleaning", slug="tile-grout-cleaning", short="Ceramic, porcelain, natural stone and marble restored, with grout sealing available.", photo="p02",
       body=["Even beautiful, expensive tile can appear dingy over time due to build up of grit and grime in the grout lines. We are well trained in grout cleaning and can help restore your tile back to its original beauty.",
             "We clean ceramic, porcelain, natural stone and marble. After cleaning, we recommend sealing your grout with a high quality sealer that acts as a barrier against dirt, grime and possible staining agents."],
       includes=["Ceramic and porcelain", "Natural stone and marble", "Grout sealing"]),
  dict(name="Stain & Pet Odor Removal", slug="stain-pet-odor-removal", short="Tough stains and pet odors handled with a complete line of pet-odor elimination steps.", photo="p06",
       body=["We can remove those seemingly permanent stains and offensive pet odors. In mild cases, normal carpet cleaning or light deodorizing may be all that is needed. Older, deeper stains may require a more extensive, thorough removal process.",
             "When it comes to those tough stains, don't keep trying to scrub them out; you could permanently damage the carpet fibers. Let us take care of those problem areas for you."],
       includes=["Stain removal", "Pet odor elimination", "Deodorizing"]),
  dict(name="Fabric Protection", slug="fabric-protection", short="Scotchguarding for carpets and upholstery so they stay cleaner, fresher and brighter longer.", photo="p03",
       body=["Scotch Guarding carpets and upholstery in your home will keep it looking cleaner, fresher, and brighter, longer."],
       includes=["Protects against oil and water stains", "Spills blot up before they become stains", "Stains release more easily", "Improves vacuuming"]),
]
WHY   = [("Family owned and operated", "When you call us, you get the owner or a family member, not an employee hired a week ago."),
         ("Truck-mounted steam cleaning", "Our powerful truck mounted machines leave your carpet barely damp."),
         ("Safe for kids and pets", "Chemicals used are all environmentally friendly and safe for your children and pets."),
         ("Built on referrals", "Most of our business comes through referrals, so customer satisfaction is our top priority.")]
STATS = [(2004, "", "Carpet cleaning since"), (24, "", "Hour appointment scheduling"), (2, "", "Counties served: Lee & Collier")]
ABOUT = ["Chris & Kelly Hildenbrand are the owners of Gulf Coast Carpet and Upholstery Cleaning. Their company has served Fort Myers and surrounding counties for over 15 years.",
         "We are family owned and operated. When you call us, you get the owner or a family member, not an employee hired a week ago, who's heart isn't in the job.",
         "We specialize in carpet and upholstery cleaning, for both residential and commercial customers. We also specialize in tile and grout cleaning. Our cleaning process utilizes a truck mounted steam cleaning system.",
         "We want you to be a repeat customer. We will assist you with any question or information on services regarding your flooring needs."]
REVIEWS = [("Customer review", "What a phenomenal job Gulf Coast Carpet and Upholstery Cleaning did with our tile and grout today. We love that it's a family business. They were organized, tidy through their process, knowledgeable, did the work in an appropriate amount of time, pricing was great and finished with another happy customer. We highly recommend them!"),
           ("Customer review", "Used Gulf Coast Carpet and Upholstery Cleaning for the first time today We are extremely pleased, our couches are as clean as new and the carpet is beautiful. Best carpet cleaning we’ve ever experienced. They took lots of time to do an excellent job. Very friendly and professional and the price was great. We highly recommend their services and will definitely use their services in the future."),
           ("Customer review", "Worth the wait! Kelly scheduled me for three weeks out, and Chris took his time and made my 11 year old couches look brand new! My area rug is clean , even the fringe on the edges!! Professional job from start to finish!"),
           ("Repeat customer", "We have a house in the Cape and are repeat customers of Gulf Coast Carpet and Upholstery Cleaning. Chris is friendly, courteous and knows his work. Our carpets always look brand new when he's finished. We've had him clean our tile and seal the grout. We couldn't believe the difference. I wouldn't hesitate to recommend GCCUP and do often.")]
FAQ   = [("How do you clean carpets?", "We use a hot water extraction cleaning method with truck mounted machines. It is safe on all types of carpet, including wool and nylon blends, and leaves carpet barely damp."),
         ("Are your cleaning products safe for children and pets?", "Yes. The chemicals we use are all environmentally friendly and safe for your children and pets."),
         ("Is deodorizer included?", "Free deodorizer comes with every carpet cleaning, and we deodorize all upholstery too."),
         ("What kinds of tile do you clean?", "We clean ceramic, porcelain, natural stone and marble, and recommend sealing the grout after cleaning."),
         ("Can I schedule outside business hours?", "Yes. We offer 24-hour appointment scheduling, so you can call anytime day or night to schedule a time convenient for you."),
         ("Do you offer a Home Watch service?", "Yes. Our Home Watch service regularly checks vacant homes for water leaks, vandalism, power outages, air conditioning and appliance failures while you are away.")]
MARQUEE = ["Carpet Cleaning", "Upholstery Cleaning", "Tile & Grout", "Grout Sealing", "Pet Odor Removal", "Area Rugs", "Mattress Cleaning", "Fabric Protection", "Home Watch"]
SIGNATURE_HTML = "<section class=\"sec sig\" id=\"wand-pass\"><div class=\"wrap sig-grid\">\n<div class=\"sig-copy rv\"><p class=\"kicker\">Hot water extraction</p><h2>Watch the wand<br>do its work</h2>\n<p class=\"lede\">Drag the wand across the carpet. Our truck-mounted hot water extraction pre-sprays, works the spots, then vacuums and steam extracts in one pass, leaving carpet barely damp.</p>\n<ul class=\"sig-steps\"><li><b>1</b> Inspect &amp; pre-spray</li><li><b>2</b> Work the spots</li><li><b>3</b> Steam extraction</li><li><b>4</b> Free deodorizer</li></ul>\n<div class=\"row\"><a class=\"btn\" href=\"tel:+12394826663\"><span class=\"lbl\">Call (239) 482-6663</span></a></div></div>\n<div class=\"wand rv\" data-wand style=\"--x:18%\">\n<div class=\"wand-dirty\" aria-hidden=\"true\"></div>\n<div class=\"wand-clean\" aria-hidden=\"true\"></div>\n<div class=\"wand-head\" aria-hidden=\"true\"><span></span></div>\n<label class=\"sr-only\" for=\"wandRange\">Move the cleaning wand</label>\n<input id=\"wandRange\" class=\"wand-range\" type=\"range\" min=\"0\" max=\"100\" value=\"18\" aria-label=\"Move the cleaning wand across the carpet\">\n</div></div></section>\n<script>(function(){var w=document.querySelector('[data-wand]');if(!w)return;var r=w.querySelector('.wand-range');\nfunction set(v){w.style.setProperty('--x',v+'%')}r.addEventListener('input',function(){w.dataset.touched=1;set(r.value)});\nif(!matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.disconnect();var t0=null;\nfunction step(ts){if(w.dataset.touched)return;if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/2600),v=18+74*(0.5-0.5*Math.cos(p*Math.PI));r.value=v;set(v);if(p<1)requestAnimationFrame(step)}requestAnimationFrame(step)})},{threshold:.45});io.observe(w)}})();<\\/script>"
FORM_MODE = "preview" # "preview" sends nothing (demo default); "mailto" only when the client approves
INTRO  = "lights"   # opening animation on Home (once per session, click/Esc skips): "curtain" | "shutter" | "lights" | None
PROCESS = [("Inspect", "On arrival we inspect your carpets or upholstery for any stains or marks you may be concerned about."),
           ("Pre-spray & work spots", "We pre-spray and work spots, offering advice on future care and protection of your carpet."),
           ("Vacuum & steam extract", "The last step is a simultaneous vacuum and steam extraction process with our truck mounted machines."),
           ("Deodorize", "Free deodorizer comes with every cleaning, leaving your home fresh.")]
OLD_SITES = ["gulfcoastcarpetcleaning.net"]
