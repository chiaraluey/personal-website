"""Essays, research notes, and open questions for chiaraluey.com.

Edit or add entries here and run `python3 src/build.py` to regenerate
writing.html and every individual essay page under writing/<slug>.html.
"""

ESSAYS = [
    {
        'slug': 'clean-energy-rooms',
        'title': 'Why Most Clean-Energy Arguments Miss the Room',
        'subtitle': 'What passing Electric-First resolutions in four school districts taught me about persuasion, incentives, and local climate work.',
        'date': 'Dec 2026',
        'read_time': '5 min read',
        'topic': 'energy',
        'topic_label': 'Energy & Policy',
        'kind': 'Field Note',
        'featured': True,
        'body': [
            ('p', 'The first time I walked into a school-board meeting to talk about building electrification, I brought a spreadsheet. I had kilograms of avoided CO₂, heat-pump payback curves, and state incentive tables ready to go. Ten minutes in, I realized almost nobody in the room was making their decision on the spreadsheet.'),
            ('p', 'They weren’t against clean energy. They were worried about whether a contractor would delay a summer construction window, whether teachers would complain if classrooms ran cold in January, and whether the district facilities director had ever maintained an all-electric boiler before. Carbon math is necessary to know a solution is real, but it is almost never the reason a local institution says yes.'),
            ('h2', 'Translation beats urgency'),
            ('p', 'Working on Electric-First campaigns across four Peninsula school districts — eventually mobilizing more than 9,000 students and cutting an estimated two million kilograms of CO₂ a year — forced me to unlearn the habit of leading with urgency. Everyone on a school board already knows climate change is serious. What they lack is a low-risk path from a resolution on paper to a capital plan their facilities team actually trusts.'),
            ('p', 'Once we stopped arguing in megatons and started showing up with specific grant funding, peer districts that had already done the retrofit, and students who could explain why their own classrooms mattered, the tone of the room shifted completely. The technical case didn’t disappear; it just moved into the background where it belonged — as proof that the practical plan held up.'),
            ('quote', '“There’s something that happens when a peer stands up and talks about clean energy — it stops sounding like a policy memo and starts sounding like the future of their own school.”'),
            ('h2', 'Start earlier than you think'),
            ('p', 'That same lesson showed up in miniature when I started Energizing Youth. Teaching a third-grader how a paper circuit or a pinwheel works isn’t really about turning eight-year-olds into policy advocates. It’s about making energy physical before it becomes abstract. When a kid builds a circuit with copper tape and watches an LED light up, electricity stops being something invisible that comes out of a wall and becomes a system they can reason about.'),
            ('p', 'Whether you’re talking to a nine-year-old or a district superintendent, the gap is rarely intelligence or care. It’s whether the thing you’re proposing feels tangible enough to touch. Most clean-energy arguments fail not because the physics is wrong, but because the delivery forgets who is sitting across the table.'),
        ],
    },
    {
        'slug': 'tailpipe-co2-thermodynamics',
        'title': 'Notes on Turning Tailpipe CO₂ into Fuel (and Where the Thermodynamics Bite)',
        'subtitle': 'What a 91% Faradaic efficiency result actually means — and the hard engineering gap between a good catalytic pathway and a real device.',
        'date': 'Nov 2026',
        'read_time': '6 min read',
        'topic': 'research',
        'topic_label': 'Catalysis & Materials',
        'kind': 'Research Note',
        'featured': True,
        'body': [
            ('p', 'When people hear about my high-school catalysis research — simulating copper metal–organic framework (Cu-MOF) pathways that convert exhaust CO₂ into ethanol at 91% Faradaic efficiency — the first question is almost always the same: “So when can we bolt this onto every car?”'),
            ('p', 'The honest engineering answer is: not soon, and understanding why is the most interesting part of the entire problem.'),
            ('h2', 'Selectivity is only half the battle'),
            ('p', 'CO₂ is an annoyingly stable molecule. Breaking its carbon–oxygen bonds and coupling two carbons together to form ethanol (a C₂ product) instead of carbon monoxide, formate, or methane requires careful control of intermediate binding energies on the catalyst surface. Copper sits in a rare sweet spot on the Sabatier volcano, and confining copper sites inside a porous MOF framework helps steer C–C coupling while suppressing the competing hydrogen evolution reaction.'),
            ('p', 'Reaching 91% Faradaic efficiency means that nine out of ten electrons you push into the electrochemical cell go toward the product you actually want. That’s a genuinely exciting number for selectivity. What it does not hide is the overpotential you had to pay to drive that current, the energy cost of separating dilute CO₂ from hot, dirty exhaust gas, or the stability of the framework after thousands of thermal cycles.'),
            ('note', 'A good rule of thumb in energy research: whenever a single headline metric looks almost solved, ask which conservation law moved the difficulty somewhere else in the system.'),
            ('h2', 'Why physical constraints are the best teacher'),
            ('p', 'I ran into a similar wall on my earlier thermoelectric air-conditioning prototype using a Peltier tile and an LTC3108 energy harvester. You can absolutely get measurable cooling without chemical refrigerants — we logged a 5°F drop at ten minutes and a 7°F peak — but you immediately feel the Carnot ceiling and parasitic heat conduction fighting back in real time.'),
            ('p', 'That friction is why I chose Environmental Engineering at Cornell instead of staying purely abstract. Simulations and benchtop experiments are where you learn how nature actually bills you for every shortcut. The goal isn’t to pretend the hard parts don’t exist; it’s to map exactly where the thermodynamics bite so you know which bottleneck is actually worth attacking next.'),
        ],
    },
    {
        'slug': 'engineering-benchmarks-for-ai',
        'title': 'What Actually Makes a Good Engineering Benchmark for AI',
        'subtitle': 'Why static multiple-choice tests saturate — and what changes when you grade models against deterministic physics and hidden stress cases.',
        'date': 'Oct 2026',
        'read_time': '5 min read',
        'topic': 'ai',
        'topic_label': 'AI & Systems',
        'kind': 'Essay',
        'featured': True,
        'body': [
            ('p', 'Spend enough time reading AI-infrastructure pitches or testing frontier models on technical problems and you start noticing a strange split: models can score in the top percentile on textbook exams while still making brittle, unphysical mistakes the moment you ask them to size a real battery or design a bracket that won’t snap under load.'),
            ('p', 'The problem usually isn’t that the model “doesn’t know the formula.” It’s that most benchmarks grade the explanation instead of grading the artifact against reality.'),
            ('h2', 'Grade the physics, not the prose'),
            ('p', 'In engineering, a design either survives the load case or it yields. A battery storage system either captures real merchant arbitrage in ERCOT without degrading past its warranty or it loses money when price spreads compress. When you build an evaluation around a deterministic simulator — a plane-stress finite-element solver for a 3D-printable part, or a linear-program dispatch oracle over real grid pricing and weather outages — the model can’t talk its way past a bad assumption.'),
            ('p', 'The single biggest design principle I’ve learned from building physical and energy evals is to hold out unseen stress scenarios. If a model knows the exact nominal load in advance, it will over-optimize to the narrowest possible margin. When you test its output against off-axis tugs, elevated operating temperatures, or grid-outage reliability runs it never saw in the prompt, you immediately separate pattern-matching from real engineering margin.'),
            ('quote', '“A model that writes a confident paragraph about safety factors and still outputs a part that snaps at 1.2× load didn’t solve the problem.”'),
            ('h2', 'Why this matters beyond benchmarks'),
            ('p', 'Through Cornell Venture Capital I’ve spent a lot of time looking at early-stage AI-infrastructure startups — companies trying to put agents into workflows where errors actually cost money or break hardware. The teams that stand out almost never treat evaluation as an afterthought. They build tight, verifiable feedback loops where code, physics, or market data tells the system immediately whether it was right.'),
            ('p', 'As models get better at sounding plausible, the value of ground-truth environments only goes up. The most interesting AI work right now isn’t just making models larger — it’s building the simulators and test benches that keep them honest.'),
        ],
    },
    {
        'slug': 'circles-and-small-things',
        'title': 'Circles, Margin Notes, and Building Small Things That Last',
        'subtitle': 'On sketching waves in notebook margins, shipping small tools for campus, and why curiosity works better than a five-year plan.',
        'date': 'Sep 2026',
        'read_time': '4 min read',
        'topic': 'personal',
        'topic_label': 'Craft & Personal',
        'kind': 'Personal Essay',
        'featured': True,
        'body': [
            ('p', 'Almost everything I’ve ended up caring about started as something small enough to look slightly unserious at the beginning. Chiara Malia started as the same curling wave sketched over and over in the margins of my high-school notebooks until it turned into the Onda cuff. Cornell Nutrition started because I was tired of clicking through clunky dining menus just to see what was open and what the macros were. Energizing Youth started as one afternoon lesson in a single classroom.'),
            ('h2', 'Small things have honest feedback loops'),
            ('p', 'When you try to design a grand, impressive project from scratch, it’s easy to spend months polishing slides and never find out whether anyone actually wants it. When you build something small and concrete — a single piece of jewelry you’d actually wear, a faster dining browser your friends open before lunch, a ten-minute hands-on circuit lesson — you find out immediately whether it works.'),
            ('p', 'In my TEDx talk “Circles,” I talked about how interests rarely move in straight lines. They loop back around in unexpected ways. The eye for layout and proportion I picked up designing jewelry spreads and posters made my research posters and web tools clearer. The quantitative modeling I learned for solar finance and energy storage made me a sharper investor on diligence calls. Nothing you genuinely get curious about is wasted.'),
            ('note', 'If a project feels slightly too small to brag about but genuinely useful or fun to make, that’s usually the exact right size to start.'),
            ('h2', 'Keeping room to learn'),
            ('p', 'Being a freshman at Cornell has made me even more protective of that habit. It’s easy in college to optimize every hour for a resume line and accidentally squeeze out the weird side quests that actually make you good at solving problems. I want this site — and this writing section in particular — to be a place for the real work in progress: the questions I don’t have clean answers to yet, the experiments that only half-worked, and the ideas I’m still turning over.'),
        ],
    },
]

# Short notebook thoughts & open questions shown on writing.html and about.html
OPEN_QUESTIONS = [
    ('Grid & storage', 'Where does merchant battery storage economics break first as ERCOT and CAISO midday spreads compress — chemistry degradation, interconnection queues, or financing cost?'),
    ('Physical AI evals', 'How do we design verifiable engineering benchmarks that test real-world robustness (tolerances, thermal drift, off-nominal loads) without overfitting to one simulator?'),
    ('Local climate policy', 'What makes a municipal or school-district clean-energy resolution turn into actual completed retrofits two years later instead of sitting in a binder?'),
    ('Materials & catalysis', 'Which electrochemical carbon-utilization pathways actually clear full-system energy and separation economics once you leave the idealized benchtop cell?'),
]

READING_LIST = [
    ('The Grid', 'Gretchen Bakke', 'Still one of the clearest books on why America’s electric grid is a social and institutional system as much as an engineering one.'),
    ('The Making of Prince of Persia / Design essays', 'Various', 'Primary journals and build logs — I always learn more from watching someone work through real constraints than reading polished retrospectives.'),
    ('Sustainable Energy — Without the Hot Air', 'David J.C. MacKay', 'The gold standard for back-of-the-envelope energy math: refuse hand-waving, check the units, add up the watts.'),
    ('NREL & DOE Grid Storage Reports', 'Technical literature', 'Current benchmarks on LFP cycling, capital cost curves, and distribution-level electrification.'),
]
