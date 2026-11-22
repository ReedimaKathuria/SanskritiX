"""Curated introductory learning notes and quizzes.

Eight of these traditions (gond, kalighat, kangra, kerala, madhubani,
mandana, pichwai, warli) are also the image classifier's trained labels —
see data/README.md and sankritix/train.py. The remaining entries are
study-only topics (no training images) added to align the Explore/Quiz
tabs with the CBSE Class 11 and 12 "An Introduction to Indian Art"
syllabus, so learners can use this content for exam revision even for
traditions the model cannot visually identify. Each tradition's "syllabus"
field records its approximate NCERT chapter; always confirm chapter
numbers/titles against your own textbook edition, since these can change
between print runs.
"""

TRADITIONS = {
    "gond": {
        "title": "Gond painting",
        "syllabus": {
            "class": "Enrichment",
            "chapter": (
                "Not a core NCERT 'History of Indian Art' chapter; useful "
                "background reading alongside the folk/tribal art discussed "
                "in class."
            ),
        },
        "region": "Central India, associated with Gond communities.",
        "history": (
            "Gond artists have carried visual practices across generations. "
            "Contemporary Gond painting is also made for paper and canvas, "
            "extending practices associated with homes and community life."
        ),
        "materials": (
            "Materials vary by artist and period. Contemporary works may use "
            "paper or canvas with paint, ink, or other studio materials."
        ),
        "visual_language": (
            "Look for rhythmic line patterns, repeated marks, and lively "
            "figures drawn from animals, plants, stories, and everyday life."
        ),
        "cultural_context": (
            "Gond is a broad community identity, not a single uniform style. "
            "Artists and families have individual approaches; do not treat "
            "one image as representative of every Gond community."
        ),
        "reflection": "What repeated marks or lines guide your eye around the image?",
        "sources": [
            ("Sahapedia: Gond art", "https://www.sahapedia.org/gond-art"),
            (
                "Google Arts & Culture: Gond art collection search",
                "https://artsandculture.google.com/search?q=Gond%20painting",
            ),
        ],
        "question": {
            "prompt": "Which visual clue is often explored when looking closely at Gond painting?",
            "options": [
                "Rhythmic repeated lines and marks",
                "Only single-color geometric floor borders",
                "A painted cloth hung behind a temple image",
            ],
            "answer": "Rhythmic repeated lines and marks",
            "explanation": (
                "Repeated line patterns are a useful visual feature to notice, "
                "though artists' styles vary."
            ),
        },
    },
    "kalighat": {
        "title": "Kalighat painting",
        "syllabus": {
            "class": "Enrichment",
            "chapter": (
                "Not a core NCERT 'History of Indian Art' chapter; useful "
                "background reading on 19th-century urban/colonial-period "
                "visual culture."
            ),
        },
        "region": "Kalighat, Kolkata, in West Bengal.",
        "history": (
            "The style developed around the Kalighat temple area in "
            "nineteenth-century Kolkata. Patua painters made portable works "
            "for visitors and a growing urban audience. Subject matter "
            "included religious figures as well as scenes of contemporary life."
        ),
        "materials": (
            "Many surviving works are watercolour or opaque colour on paper. "
            "The medium and production methods changed over time."
        ),
        "visual_language": (
            "Look for bold, sweeping outlines, simplified forms, strong areas "
            "of colour, and relatively open backgrounds."
        ),
        "cultural_context": (
            "Kalighat paintings are both devotional images and records of "
            "urban visual culture; some works used humour or social commentary."
        ),
        "reflection": "How does the open background affect the way you read the central figure?",
        "sources": [
            (
                "Victoria and Albert Museum: Kalighat collection search",
                "https://collections.vam.ac.uk/search/?q=Kalighat",
            ),
            (
                "Kalighat painting overview",
                "https://en.wikipedia.org/wiki/Kalighat_painting",
            ),
        ],
        "question": {
            "prompt": "Where did Kalighat painting develop?",
            "options": [
                "Around Kalighat in Kolkata",
                "In the Nathdwara temple tradition",
                "In the Himalayan hill courts",
            ],
            "answer": "Around Kalighat in Kolkata",
            "explanation": (
                "The tradition is named for the Kalighat area of Kolkata, "
                "where painters made works for local audiences and visitors."
            ),
        },
    },
    "kangra": {
        "title": "Kangra painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Paintings of the Pahari Schools (Class 11, 'An Introduction "
                "to Indian Art – Part 1'). Verify the exact chapter number "
                "against your own textbook edition."
            ),
        },
        "region": "Kangra and neighbouring hill states of the western Himalayas.",
        "history": (
            "Kangra painting is part of the broader Pahari miniature tradition. "
            "It flourished in the eighteenth and nineteenth centuries under "
            "hill-state patronage; the court of Sansar Chand was an important "
            "centre."
        ),
        "materials": (
            "Traditional miniatures were painted on paper with fine brushes "
            "and carefully layered colour."
        ),
        "visual_language": (
            "Look for delicate lines, lyrical figures, carefully observed "
            "landscapes, and narrative scenes, often drawn from devotional "
            "poetry and stories of Krishna."
        ),
        "cultural_context": (
            "Kangra is one regional school within the diverse Pahari painting "
            "world; neighbouring courts and workshops developed related but "
            "distinct styles."
        ),
        "reflection": "What details in the landscape help set the mood of the scene?",
        "sources": [
            (
                "The Metropolitan Museum of Art: Pahari painting",
                "https://www.metmuseum.org/toah/hd/pahi/hd_pahi.htm",
            ),
            (
                "Kangra painting overview",
                "https://en.wikipedia.org/wiki/Kangra_painting",
            ),
        ],
        "question": {
            "prompt": "Kangra painting belongs to which broader tradition?",
            "options": [
                "Pahari miniature painting",
                "Kalighat pata painting",
                "Kerala temple mural painting",
            ],
            "answer": "Pahari miniature painting",
            "explanation": (
                "Kangra is a regional school within the larger Pahari "
                "miniature-painting tradition."
            ),
        },
    },
    "kerala": {
        "title": "Kerala mural painting",
        "syllabus": {
            "class": "Enrichment",
            "chapter": (
                "Not a standalone NCERT chapter; relevant alongside the "
                "discussion of South Indian temple art and regional mural "
                "traditions."
            ),
        },
        "region": "Kerala, especially mural sites in temples and palaces.",
        "history": (
            "Kerala has a long mural tradition visible in religious and "
            "historic buildings. Surviving murals belong to different periods; "
            "each site has its own history and should be studied in context."
        ),
        "materials": (
            "Traditional wall painting used prepared plaster and mineral or "
            "plant-based colours. Materials and conservation conditions differ "
            "between sites."
        ),
        "visual_language": (
            "Look for narrative figures, emphatic outlines, patterned "
            "ornament, and compositions arranged across architectural walls."
        ),
        "cultural_context": (
            "Many murals draw on religious narratives and iconographic "
            "traditions. They are part of a living architectural and ritual "
            "setting, not simply detached pictures."
        ),
        "reflection": "How might the wall, room, or building change the meaning of a mural?",
        "sources": [
            (
                "Kerala Tourism: Kerala mural painting",
                "https://www.keralatourism.org/artforms/kerala-mural-painting/15/",
            ),
            (
                "Kerala mural painting overview",
                "https://en.wikipedia.org/wiki/Kerala_mural_painting",
            ),
        ],
        "question": {
            "prompt": "Where are many historic Kerala murals found?",
            "options": [
                "On walls in temples and palaces",
                "Only on small paper sheets sold at a city shrine",
                "Only on cloth hangings behind a deity",
            ],
            "answer": "On walls in temples and palaces",
            "explanation": (
                "Historic Kerala murals are closely connected with the "
                "architecture of temples, palaces, and other sites."
            ),
        },
    },
    "madhubani": {
        "title": "Madhubani (Mithila) painting",
        "syllabus": {
            "class": "Enrichment",
            "chapter": (
                "Not a core NCERT 'History of Indian Art' chapter; useful "
                "background reading alongside the folk painting traditions "
                "mentioned in class."
            ),
        },
        "region": "The Mithila region, especially Bihar in India and adjoining areas.",
        "history": (
            "Mithila painting has been practised in domestic and ceremonial "
            "settings, with knowledge passed through families and communities. "
            "Artists later developed work on paper and other portable surfaces "
            "alongside wall and floor painting."
        ),
        "materials": (
            "Traditional surfaces included prepared walls and floors. Artists "
            "have used locally available pigments and tools; contemporary "
            "materials vary."
        ),
        "visual_language": (
            "Look for dense patterning, strong contours, filled backgrounds, "
            "and subjects that may include nature, religious narratives, and "
            "community life."
        ),
        "cultural_context": (
            "Mithila painting includes multiple communities, artists, and "
            "styles. It should not be reduced to one motif or treated as a "
            "single unchanging practice."
        ),
        "reflection": "Which parts of the composition are left unpainted, and which are filled with pattern?",
        "sources": [
            (
                "Madhubani art overview",
                "https://en.wikipedia.org/wiki/Madhubani_art",
            ),
            (
                "Sahapedia: Mithila painting",
                "https://www.sahapedia.org/mithila-painting",
            ),
        ],
        "question": {
            "prompt": "Madhubani painting is also commonly known by what regional name?",
            "options": ["Mithila painting", "Pahari painting", "Pichhwai painting"],
            "answer": "Mithila painting",
            "explanation": (
                "Madhubani painting is also known as Mithila painting, after "
                "the region where the tradition developed."
            ),
        },
    },
    "mandana": {
        "title": "Mandana art",
        "syllabus": {
            "class": "Enrichment",
            "chapter": (
                "Not a core NCERT 'History of Indian Art' chapter; useful "
                "background reading on living folk/decorative practices."
            ),
        },
        "region": "Rajasthan and parts of neighbouring central India.",
        "history": (
            "Mandana is a community-based decorative practice associated with "
            "homes and auspicious occasions. Designs and meanings vary by "
            "place, maker, and event."
        ),
        "materials": (
            "Traditional examples use locally prepared surfaces and contrasting "
            "materials such as white pigment on an earth-coloured ground; exact "
            "materials differ across communities."
        ),
        "visual_language": (
            "Look for repeated geometric borders and motifs drawn on floors or "
            "walls. The design is often understood together with the space and "
            "occasion for which it was made."
        ),
        "cultural_context": (
            "Mandana is a living practice, not merely a fixed catalogue of "
            "motifs. Ask who made a design, where it appears, and what its "
            "community says it means."
        ),
        "reflection": "How does the design relate to the doorway, floor, or other place where it appears?",
        "sources": [
            (
                "Google Arts & Culture: Mandana art collection search",
                "https://artsandculture.google.com/search?q=Mandana%20art%20India",
            ),
            (
                "Sahapedia: Indian visual arts",
                "https://www.sahapedia.org/visual-arts",
            ),
        ],
        "question": {
            "prompt": "What is a useful way to interpret a Mandana design?",
            "options": [
                "Consider its place, maker, and occasion",
                "Assume every motif has one universal meaning",
                "Ignore the surface on which it was made",
            ],
            "answer": "Consider its place, maker, and occasion",
            "explanation": (
                "Mandana designs are best understood in their local and "
                "situational context; meanings can vary."
            ),
        },
    },
    "pichwai": {
        "title": "Pichhwai painting",
        "syllabus": {
            "class": "Enrichment",
            "chapter": (
                "Not a core NCERT 'History of Indian Art' chapter; useful "
                "background reading alongside Rajasthani painting and "
                "devotional art traditions."
            ),
        },
        "region": "Strongly associated with Nathdwara in Rajasthan and the Pushtimarg tradition.",
        "history": (
            "Pichhwais developed as devotional paintings used in temple "
            "settings, especially in connection with Shrinathji worship at "
            "Nathdwara. Images may change with festivals, seasons, and ritual "
            "occasions."
        ),
        "materials": (
            "Many pichhwais are painted on cloth, though materials and "
            "techniques differ among artists and periods."
        ),
        "visual_language": (
            "Look for a central devotional figure, carefully arranged "
            "attendants or landscape details, and intricate decoration that "
            "supports the ritual scene."
        ),
        "cultural_context": (
            "A pichhwai is made for a devotional setting as well as for visual "
            "appreciation. Its placement and occasion can be important to "
            "understanding it."
        ),
        "reflection": "What might change in a temple's visual setting from one festival or season to another?",
        "sources": [
            (
                "Pichhwai overview",
                "https://en.wikipedia.org/wiki/Pichhwai",
            ),
            (
                "The Metropolitan Museum of Art: Indian paintings collection",
                "https://www.metmuseum.org/art/collection/search?q=pichhwai",
            ),
        ],
        "question": {
            "prompt": "What is a traditional use of a pichhwai?",
            "options": [
                "A devotional painted hanging used in a temple setting",
                "A small illustrated court manuscript only",
                "A geometric floor design made for a doorway",
            ],
            "answer": "A devotional painted hanging used in a temple setting",
            "explanation": (
                "Pichhwais are devotional paintings, often on cloth, associated "
                "with temple settings and Shrinathji worship."
            ),
        },
    },
    "warli": {
        "title": "Warli painting",
        "syllabus": {
            "class": "Enrichment",
            "chapter": (
                "Not a core NCERT 'History of Indian Art' chapter; useful "
                "background reading alongside the folk/tribal art discussed "
                "in class."
            ),
        },
        "region": "Maharashtra, including communities in the state's northern Sahyadri region.",
        "history": (
            "Warli painting is associated with Warli communities and has been "
            "practised in domestic and ceremonial settings. Contemporary "
            "artists also make works on paper and other surfaces."
        ),
        "materials": (
            "Traditional wall paintings use an earth-coloured surface and a "
            "light pigment, often described as rice-paste based. Contemporary "
            "materials vary."
        ),
        "visual_language": (
            "Look for human and animal figures built from simple geometric "
            "shapes, often arranged in scenes of work, dance, or community life."
        ),
        "cultural_context": (
            "Warli is connected with living communities. A visual motif alone "
            "cannot tell you the maker's identity or the full meaning of a work."
        ),
        "reflection": "What kinds of relationships or activities are shown by the figures?",
        "sources": [
            (
                "Warli painting overview",
                "https://en.wikipedia.org/wiki/Warli_painting",
            ),
            (
                "Google Arts & Culture: Warli art collection search",
                "https://artsandculture.google.com/search?q=Warli%20painting",
            ),
        ],
        "question": {
            "prompt": "Which shapes are commonly used to build figures in Warli painting?",
            "options": [
                "Simple geometric forms such as circles and triangles",
                "Only realistic shaded portraits",
                "Calligraphic lettering alone",
            ],
            "answer": "Simple geometric forms such as circles and triangles",
            "explanation": (
                "Geometric forms are a well-known visual feature, but each "
                "artist's work and meaning should be considered individually."
            ),
        },
    },
    "bhimbetka": {
        "title": "Bhimbetka rock paintings (prehistoric art)",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Art of the Prehistoric Period (Class 11, 'An Introduction "
                "to Indian Art – Part 1'). Verify the exact chapter number "
                "against your own textbook edition."
            ),
        },
        "region": "Bhimbetka rock shelters, Raisen district, Madhya Pradesh.",
        "history": (
            "The Bhimbetka rock shelters contain paintings spanning a very "
            "long period, from the Mesolithic era through later historical "
            "times, with layers of imagery added over generations. The site "
            "was recognised as a UNESCO World Heritage Site in 2003 and is a "
            "key reference point for the earliest evidence of artistic "
            "activity on the Indian subcontinent."
        ),
        "materials": (
            "Painters used naturally available mineral pigments such as red "
            "ochre (geru), white, and green, applied directly onto the rock "
            "shelter walls."
        ),
        "visual_language": (
            "Look for hunting scenes, animals such as bison and deer, group "
            "and dance scenes, and overlapping layers of imagery from "
            "different periods on the same rock surface."
        ),
        "cultural_context": (
            "Bhimbetka shows a long continuity of human habitation and "
            "artistic activity in one place. Different panels and layers "
            "can belong to very different periods, so dating individual "
            "images needs care."
        ),
        "reflection": "What might overlapping layers of painting at one rock shelter tell you about how long the site was in use?",
        "sources": [
            (
                "UNESCO World Heritage: Rock Shelters of Bhimbetka",
                "https://whc.unesco.org/en/list/925/",
            ),
            (
                "Bhimbetka rock shelters overview",
                "https://en.wikipedia.org/wiki/Bhimbetka_rock_shelters",
            ),
        ],
        "question": {
            "prompt": "Where are the Bhimbetka rock shelters located?",
            "options": ["Madhya Pradesh", "Himachal Pradesh", "Tamil Nadu"],
            "answer": "Madhya Pradesh",
            "explanation": (
                "The Bhimbetka rock shelters are in Raisen district, Madhya "
                "Pradesh, and are a UNESCO World Heritage Site."
            ),
        },
    },
    "ajanta": {
        "title": "Ajanta cave murals (Gupta and Vakataka period)",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Art of the Gupta Period (Class 11, 'An Introduction to "
                "Indian Art – Part 1'). Verify the exact chapter number "
                "against your own textbook edition."
            ),
        },
        "region": "Ajanta Caves, Aurangabad district, Maharashtra.",
        "history": (
            "The Ajanta cave complex is a Buddhist monastic site whose "
            "surviving murals are mainly dated across the Gupta and "
            "Vakataka period, roughly the fifth and sixth centuries CE, with "
            "some earlier phases too. The caves were largely forgotten "
            "outside the local area until their rediscovery in 1819."
        ),
        "materials": (
            "Murals were painted onto a specially prepared mud, cow-dung, "
            "and rice-husk plaster ground using mineral and plant-based "
            "pigments, a technique often loosely called 'Indian fresco' "
            "though it differs from true European fresco."
        ),
        "visual_language": (
            "Look for Jataka tales and scenes from the Buddha's life, "
            "graceful figures, rich ornamentation, continuous narrative "
            "technique (several moments of a story shown in one panel), and "
            "shading used to suggest volume."
        ),
        "cultural_context": (
            "Ajanta is one of the most important surviving sources for "
            "studying ancient Indian painting and Buddhist narrative art, "
            "and is a UNESCO World Heritage Site."
        ),
        "reflection": "Look closely at how one painted panel narrates several moments of a story at once.",
        "sources": [
            (
                "UNESCO World Heritage: Ajanta Caves",
                "https://whc.unesco.org/en/list/242/",
            ),
            (
                "Ajanta Caves overview",
                "https://en.wikipedia.org/wiki/Ajanta_Caves",
            ),
        ],
        "question": {
            "prompt": "Which religion's narratives mainly decorate the Ajanta caves?",
            "options": ["Buddhism", "Jainism", "Shaivism"],
            "answer": "Buddhism",
            "explanation": (
                "Ajanta is a Buddhist monastic site, and its murals mainly "
                "illustrate Jataka tales and the life of the Buddha."
            ),
        },
    },
    "pala": {
        "title": "Pala school of painting (Eastern Indian manuscript painting)",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Art of the Medieval Period (Class 11, 'An Introduction to "
                "Indian Art – Part 1'), in the section on Eastern Indian/"
                "Pala manuscript painting. Verify the exact chapter number "
                "against your own textbook edition."
            ),
        },
        "region": "Bengal and Bihar, under the Pala dynasty (roughly 8th-12th century CE).",
        "history": (
            "The Pala school produced some of the earliest surviving "
            "Indian manuscript illustrations, closely connected to "
            "Buddhist monastic centres such as Nalanda and Vikramashila. "
            "Illustrated texts such as the Ashtasahasrika Prajnaparamita "
            "survive from this period."
        ),
        "materials": (
            "Paintings were made on palm-leaf manuscripts using fine "
            "line work and natural pigments, at a small, intimate scale "
            "suited to a bound book format."
        ),
        "visual_language": (
            "Look for miniature-scale Buddhist iconography, careful linear "
            "stylisation related to the mural tradition seen at Ajanta, but "
            "rendered much smaller and more linear."
        ),
        "cultural_context": (
            "As Buddhist monks carried manuscripts with them, Pala painting "
            "is thought to have influenced later Nepalese and Tibetan "
            "painting; it is often described as a bridge between the older "
            "mural tradition and later manuscript and miniature painting."
        ),
        "reflection": "How might a small palm-leaf format change the way a story can be told, compared with a large cave wall?",
        "sources": [
            (
                "Pala art overview",
                "https://en.wikipedia.org/wiki/Pala_art",
            ),
            (
                "Victoria and Albert Museum: Pala manuscript collection search",
                "https://collections.vam.ac.uk/search/?q=Pala%20manuscript",
            ),
        ],
        "question": {
            "prompt": "Pala painting survives mainly in which kind of object?",
            "options": [
                "Illustrated palm-leaf manuscripts",
                "Large temple murals",
                "Painted cotton scrolls",
            ],
            "answer": "Illustrated palm-leaf manuscripts",
            "explanation": (
                "Pala painting is chiefly known through small, illustrated "
                "palm-leaf Buddhist manuscripts rather than wall murals."
            ),
        },
    },
    "western_indian_jain": {
        "title": "Western Indian (Jain) manuscript painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Art of the Medieval Period (Class 11, 'An Introduction to "
                "Indian Art – Part 1'), in the section on the Western "
                "Indian/Jain painting style. Verify the exact chapter number "
                "against your own textbook edition."
            ),
        },
        "region": "Gujarat and Rajasthan, roughly 11th-16th century.",
        "history": (
            "This tradition illustrates Jain religious texts, notably the "
            "Kalpasutra and Kalakacharyakatha, first on palm leaf and later "
            "on paper. It is often discussed as an influence on the later "
            "development of Rajasthani miniature painting."
        ),
        "materials": (
            "Palm-leaf and later paper manuscripts were painted with "
            "mineral pigments; later examples made increasing use of gold "
            "and ultramarine (lapis lazuli) blue, with red backgrounds "
            "becoming common."
        ),
        "visual_language": (
            "Look for angular profile faces with a distinctive further eye "
            "projecting beyond the outline of the face, bright flat colour, "
            "and stylised drapery."
        ),
        "cultural_context": (
            "Manuscripts were commonly commissioned by Jain merchant and "
            "monastic communities, often donated as an act of religious "
            "merit."
        ),
        "reflection": "Look at how the stylised 'protruding eye' convention differs from a naturalistic portrait.",
        "sources": [
            (
                "The Metropolitan Museum of Art: Jain manuscript painting",
                "https://www.metmuseum.org/toah/hd/jain/hd_jain.htm",
            ),
            (
                "Kalpasutra overview",
                "https://en.wikipedia.org/wiki/Kalpa_S%C5%ABtra",
            ),
        ],
        "question": {
            "prompt": "Which text is frequently illustrated in Western Indian Jain manuscript painting?",
            "options": ["Kalpasutra", "Ramayana only", "Akbarnama"],
            "answer": "Kalpasutra",
            "explanation": (
                "The Kalpasutra is one of the most frequently illustrated "
                "texts in this tradition, alongside works like the "
                "Kalakacharyakatha."
            ),
        },
    },
    "mughal": {
        "title": "Mughal painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "The Mughal School of Painting (Class 11, 'An Introduction "
                "to Indian Art – Part 1'). Verify the exact chapter number "
                "against your own textbook edition."
            ),
        },
        "region": "Mughal court workshops (karkhanas), chiefly Delhi, Agra, and Lahore.",
        "history": (
            "Mughal painting flourished from the mid-16th to 18th century, "
            "from Humayun's invitation of Persian master painters to his "
            "court, through Akbar, Jahangir, and Shah Jahan, with activity "
            "declining under Aurangzeb and later rulers. Major illustrated "
            "manuscripts include the Hamzanama and Akbarnama; Jahangir's "
            "reign is especially associated with individual portrait and "
            "natural-history studies."
        ),
        "materials": (
            "Painters used paper, fine squirrel-hair brushes, opaque "
            "watercolour, burnishing for a smooth finish, and gold."
        ),
        "visual_language": (
            "Look for naturalistic portraiture, fine detail, a blend of "
            "Persian compositional conventions with Indian colour and "
            "subject matter, and, in later work, closely observed "
            "individual likeness and natural history."
        ),
        "cultural_context": (
            "Paintings were typically produced collaboratively in court "
            "workshops (karkhanas), with specialised roles such as outline "
            "drawing, colouring, and portrait work divided among artists."
        ),
        "reflection": "Compare an early Mughal manuscript illustration with a later Jahangir-period portrait: what changes in the emphasis on individual likeness?",
        "sources": [
            (
                "The Metropolitan Museum of Art: Mughal Painting",
                "https://www.metmuseum.org/toah/hd/mugh/hd_mugh.htm",
            ),
            (
                "Mughal painting overview",
                "https://en.wikipedia.org/wiki/Mughal_painting",
            ),
        ],
        "question": {
            "prompt": "Which Mughal emperor's reign is particularly associated with detailed natural-history and portrait studies?",
            "options": ["Jahangir", "Ashoka", "Aurangzeb"],
            "answer": "Jahangir",
            "explanation": (
                "Jahangir's court is especially known for closely observed "
                "portraits and natural-history studies by painters such as "
                "Ustad Mansur."
            ),
        },
    },
    "deccani": {
        "title": "Deccani painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Regional Kingdoms and Their Culture / the Deccan Sultanates "
                "(Class 11, 'An Introduction to Indian Art – Part 1'). "
                "Verify the exact chapter number against your own textbook "
                "edition."
            ),
        },
        "region": "Deccan Sultanates — Bijapur, Golconda, and Ahmadnagar (present-day Karnataka/Telangana/Maharashtra).",
        "history": (
            "Deccani painting flourished in the 16th and 17th centuries "
            "under the patronage of the independent Deccan Sultanates, "
            "developing alongside, and in dialogue with, Mughal painting, "
            "while absorbing Persian, Turkish, and local influences, with "
            "Golconda's trade links also bringing in wider artistic ideas."
        ),
        "materials": (
            "Paintings were made on paper as manuscript illustrations and "
            "album pages, using mineral and vegetable pigments and lavish "
            "gold work."
        ),
        "visual_language": (
            "Look for a rich, often dark jewel-toned palette, elongated "
            "figures, dense surface pattern, and a more lyrical, sometimes "
            "fantastical mood than the more documentary Mughal style."
        ),
        "cultural_context": (
            "The Deccan Sultanates were significant, independent centres of "
            "art patronage before their eventual absorption into the "
            "Mughal empire."
        ),
        "reflection": "Notice the palette and mood of a Deccani work compared with a Mughal painting from a similar period.",
        "sources": [
            (
                "The Metropolitan Museum of Art: The Deccan Sultanates",
                "https://www.metmuseum.org/toah/hd/dsul/hd_dsul.htm",
            ),
            (
                "Deccani painting overview",
                "https://en.wikipedia.org/wiki/Deccani_painting",
            ),
        ],
        "question": {
            "prompt": "Deccani painting developed mainly under the patronage of which courts?",
            "options": [
                "The Deccan Sultanates, such as Bijapur and Golconda",
                "Only the Mughal imperial court",
                "Only the Vijayanagara empire",
            ],
            "answer": "The Deccan Sultanates, such as Bijapur and Golconda",
            "explanation": (
                "Deccani painting is named for its development under the "
                "independent Deccan Sultanate courts, distinct from, though "
                "in contact with, the Mughal court."
            ),
        },
    },
    "mewar": {
        "title": "Mewar school of Rajasthani painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Paintings of the Rajasthan School (Class 11, 'An "
                "Introduction to Indian Art – Part 1'). Verify the exact "
                "chapter number against your own textbook edition."
            ),
        },
        "region": "Mewar (Udaipur/Chittorgarh region), Rajasthan.",
        "history": (
            "Mewar is one of the earliest and most prolific Rajasthani "
            "miniature schools, with activity from at least the early 17th "
            "century, including illustrated works such as the Chawand "
            "Ragamala (1605) and Bhagavata Purana series."
        ),
        "materials": (
            "Painters used paper and opaque watercolour, with bold mineral "
            "pigments."
        ),
        "visual_language": (
            "Look for bold, flat fields of strong colour (notably reds and "
            "yellows), direct emotional expression, court scenes, and "
            "devotional Krishna-Radha and Ragamala (musical-mode) themes."
        ),
        "cultural_context": (
            "Mewar painting is closely tied to Rajput court identity and "
            "Vaishnava devotional culture."
        ),
        "reflection": "Compare the flat, bold colour use here with the more naturalistic shading of Mughal painting.",
        "sources": [
            (
                "Mewar painting overview",
                "https://en.wikipedia.org/wiki/Mewar_painting",
            ),
            (
                "The Metropolitan Museum of Art: Rajput Painting",
                "https://www.metmuseum.org/toah/hd/rajp/hd_rajp.htm",
            ),
        ],
        "question": {
            "prompt": "The Mewar school is a regional painting style associated with which part of India?",
            "options": ["Rajasthan", "Bengal", "Kerala"],
            "answer": "Rajasthan",
            "explanation": (
                "Mewar is a kingdom in Rajasthan, and its painting school "
                "is one of the major Rajasthani miniature traditions."
            ),
        },
    },
    "bundi_kota": {
        "title": "Bundi-Kota school of Rajasthani painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Paintings of the Rajasthan School (Class 11, 'An "
                "Introduction to Indian Art – Part 1'). Verify the exact "
                "chapter number against your own textbook edition."
            ),
        },
        "region": "Bundi and Kota (Hadoti region), Rajasthan.",
        "history": (
            "The Bundi school developed from the 17th century, with Kota "
            "later emerging as an offshoot particularly known for dramatic "
            "hunting scenes."
        ),
        "materials": (
            "Painters used paper and opaque watercolour with fine, detailed "
            "brushwork."
        ),
        "visual_language": (
            "Look for lush landscape backgrounds, dense foliage rendered in "
            "rich greens, and dramatic court or hunting scenes, especially "
            "in Kota work."
        ),
        "cultural_context": (
            "Among the Rajasthani schools, Bundi-Kota painting is "
            "particularly noted for the prominent role given to landscape "
            "and dynamic action."
        ),
        "reflection": "Look at how landscape plays a larger role here than in some other Rajasthani court schools.",
        "sources": [
            (
                "Bundi painting overview",
                "https://en.wikipedia.org/wiki/Bundi_painting",
            ),
            (
                "Google Arts & Culture: Bundi-Kota painting collection search",
                "https://artsandculture.google.com/search?q=Bundi%20Kota%20painting",
            ),
        ],
        "question": {
            "prompt": "Bundi-Kota painting is particularly noted for depicting which subject?",
            "options": [
                "Lush landscapes and hunting scenes",
                "Abstract geometric floor designs only",
                "Calligraphic text alone",
            ],
            "answer": "Lush landscapes and hunting scenes",
            "explanation": (
                "Bundi-Kota painting is distinguished among Rajasthani "
                "schools for its rich landscape settings and dramatic "
                "hunting scenes, especially in later Kota work."
            ),
        },
    },
    "kishangarh": {
        "title": "Kishangarh school of painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Paintings of the Rajasthan School (Class 11, 'An "
                "Introduction to Indian Art – Part 1'). Verify the exact "
                "chapter number against your own textbook edition."
            ),
        },
        "region": "Kishangarh, Rajasthan.",
        "history": (
            "The Kishangarh school flourished in the mid-18th century, "
            "especially under Raja Sawant Singh, and is closely associated "
            "with the painter Nihal Chand and the celebrated 'Bani Thani' "
            "portrait."
        ),
        "materials": (
            "Painters used paper and fine opaque watercolour with delicate "
            "line work."
        ),
        "visual_language": (
            "Look for elongated eyes and facial features, and a lyrical, "
            "romantic treatment of Krishna-Radha devotional themes."
        ),
        "cultural_context": (
            "Bani Thani is sometimes popularly called the 'Indian Mona "
            "Lisa', though such comparisons can oversimplify what is a "
            "distinct Indian painting tradition in its own right."
        ),
        "reflection": "Consider why comparing Bani Thani to a European painting might miss what is distinct about the Kishangarh style.",
        "sources": [
            (
                "Bani Thani overview",
                "https://en.wikipedia.org/wiki/Bani_Thani",
            ),
            (
                "Kishangarh painting overview",
                "https://en.wikipedia.org/wiki/Kishangarh_painting",
            ),
        ],
        "question": {
            "prompt": "The Kishangarh school is especially famous for which painted portrait?",
            "options": ["Bani Thani", "Begum Samru", "Rani of Jhansi"],
            "answer": "Bani Thani",
            "explanation": (
                "Bani Thani, attributed to the painter Nihal Chand, is the "
                "best-known work associated with the Kishangarh school."
            ),
        },
    },
    "basohli": {
        "title": "Basohli painting (early Pahari school)",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Paintings of the Pahari Schools (Class 11, 'An "
                "Introduction to Indian Art – Part 1'). Verify the exact "
                "chapter number against your own textbook edition."
            ),
        },
        "region": "Basohli, in the Jammu region foothills of the Himalayas.",
        "history": (
            "Basohli is one of the earliest Pahari (hill) painting schools, "
            "flourishing in the late 17th and early 18th century, and "
            "predates the more naturalistic Kangra style. The illustrated "
            "Rasamanjari series is especially notable."
        ),
        "materials": (
            "Painters used paper and bold mineral pigments; a distinctive "
            "technique used beetle-wing cases to represent jewellery."
        ),
        "visual_language": (
            "Look for intense, bold colour contrasts (strong reds and "
            "yellows), angular, stylised figures with large eyes, and "
            "strong emotional intensity."
        ),
        "cultural_context": (
            "Basohli represents an earlier, bolder, and less naturalistic "
            "phase of Pahari painting compared with the later Kangra "
            "school."
        ),
        "reflection": "Compare Basohli's bold intensity with the softer, more naturalistic mood of Kangra painting (also covered in this app).",
        "sources": [
            (
                "Basohli painting overview",
                "https://en.wikipedia.org/wiki/Basohli_painting",
            ),
            (
                "The Metropolitan Museum of Art: Pahari Painting",
                "https://www.metmuseum.org/toah/hd/pahi/hd_pahi.htm",
            ),
        ],
        "question": {
            "prompt": "Basohli painting is considered an early phase of which broader tradition?",
            "options": ["Pahari painting", "Deccani painting", "Company School painting"],
            "answer": "Pahari painting",
            "explanation": (
                "Basohli is one of the earliest schools within the broader "
                "Pahari (hill) painting tradition."
            ),
        },
    },
    "guler": {
        "title": "Guler painting (Pahari school)",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Paintings of the Pahari Schools (Class 11, 'An "
                "Introduction to Indian Art – Part 1'). Verify the exact "
                "chapter number against your own textbook edition."
            ),
        },
        "region": "Guler, in the Himalayan foothills (present-day Himachal Pradesh).",
        "history": (
            "The Guler style emerged in the mid-18th century and is often "
            "described as introducing a more naturalistic, refined "
            "approach to Pahari painting that directly influenced the "
            "later Kangra school. It is associated with a family of "
            "painters linked to the Mughal-trained artist Pandit Seu and "
            "his sons Manaku and Nainsukh."
        ),
        "materials": (
            "Painters used paper, fine brushwork, and delicate, "
            "naturalistic colour."
        ),
        "visual_language": (
            "Look for softer modelling of the face and form than Basohli, "
            "delicate naturalism, and refined portraiture alongside "
            "devotional narrative scenes."
        ),
        "cultural_context": (
            "Guler painting is often described as a bridge between the "
            "bold Basohli style and the lyrical naturalism of the later "
            "Kangra school."
        ),
        "reflection": "Look for soft shading around the cheeks and chin as a sign of the naturalism associated with Guler and later Kangra painting.",
        "sources": [
            (
                "Guler painting overview",
                "https://en.wikipedia.org/wiki/Guler_painting",
            ),
            (
                "Nainsukh overview",
                "https://en.wikipedia.org/wiki/Nainsukh",
            ),
        ],
        "question": {
            "prompt": "Guler painting is often described in relation to which two Pahari styles?",
            "options": [
                "As a bridge between Basohli and Kangra",
                "As a bridge between Mughal and Deccani painting",
                "As unrelated to any other Pahari school",
            ],
            "answer": "As a bridge between Basohli and Kangra",
            "explanation": (
                "Guler's more naturalistic style is commonly described as "
                "connecting the earlier, bolder Basohli style with the "
                "later, lyrical Kangra style."
            ),
        },
    },
    "company_school": {
        "title": "Company School painting",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Art of the Colonial Period (Class 11, 'An Introduction to "
                "Indian Art – Part 1'), in the section on Company School "
                "painting. Verify the exact chapter number against your "
                "own textbook edition."
            ),
        },
        "region": "Produced across colonial India, including Calcutta, Delhi, Lucknow, Madras, Patna, and Tanjore.",
        "history": (
            "Company School painting developed from the mid-18th through "
            "19th century as Indian artists adapted traditional miniature "
            "techniques to meet the tastes of British East India Company "
            "patrons, often documenting natural history, local trades, "
            "monuments, and festivals."
        ),
        "materials": (
            "Artists used watercolour and gouache on paper, and sometimes "
            "on mica or ivory, frequently combining European-style "
            "perspective and shading with Indian miniature technique."
        ),
        "visual_language": (
            "Look for detailed documentary illustration, such as botanical "
            "and natural-history studies, 'trades and castes' figure "
            "studies, and topographical views of monuments."
        ),
        "cultural_context": (
            "Company School work sits between Indian painting traditions "
            "and European patronage and taste, and is often studied as a "
            "record of colonial-era visual documentation as much as an "
            "independent art movement."
        ),
        "reflection": "Think about how a patron's interests, such as cataloguing nature or trades, can shape what an artist chooses to paint.",
        "sources": [
            (
                "Company painting overview",
                "https://en.wikipedia.org/wiki/Company_painting",
            ),
            (
                "Victoria and Albert Museum: Company School collection search",
                "https://collections.vam.ac.uk/search/?q=Company%20School%20painting",
            ),
        ],
        "question": {
            "prompt": "Company School painting mainly developed to meet the interests of which patrons?",
            "options": [
                "British East India Company officials",
                "Mughal emperors exclusively",
                "Chola temple authorities",
            ],
            "answer": "British East India Company officials",
            "explanation": (
                "The style is named for its development under East India "
                "Company patronage, combining Indian technique with "
                "European tastes and documentary interests."
            ),
        },
    },
    "bengal_school": {
        "title": "Bengal School of Art",
        "syllabus": {
            "class": 11,
            "chapter": (
                "Art of the Colonial Period (Class 11, 'An Introduction to "
                "Indian Art – Part 1'), in the section on the Bengal School "
                "revival. Verify the exact chapter number against your own "
                "textbook edition."
            ),
        },
        "region": "Calcutta (Kolkata), early 20th century, with influence spreading across colonial India.",
        "history": (
            "The Bengal School was an early 20th-century revivalist "
            "movement led by Abanindranath Tagore, with support from E.B. "
            "Havell, reacting against both academic European realism and "
            "mechanical Company-style work. Artists drew instead on Ajanta "
            "murals, Mughal and Rajput miniatures, and East Asian wash "
            "techniques."
        ),
        "materials": (
            "Painters often used a wash technique, associated with East "
            "Asian methods introduced through contact with Japanese "
            "artists, applied in watercolour on paper."
        ),
        "visual_language": (
            "Look for soft, atmospheric wash effects, muted tones, and "
            "themes drawn from Indian mythology, history, and literature, "
            "deliberately distinct from Western academic realism."
        ),
        "cultural_context": (
            "The movement is closely tied to the Swadeshi movement and a "
            "search for a distinctly 'Indian' modern art identity in the "
            "lead-up to independence. Abanindranath Tagore's 'Bharat Mata' "
            "is a well-known example."
        ),
        "reflection": "Consider why reviving older Indian painting conventions mattered to artists working under colonial rule.",
        "sources": [
            (
                "Bengal School of Art overview",
                "https://en.wikipedia.org/wiki/Bengal_School_of_Art",
            ),
            (
                "Abanindranath Tagore overview",
                "https://en.wikipedia.org/wiki/Abanindranath_Tagore",
            ),
        ],
        "question": {
            "prompt": "Who is considered the leading figure of the Bengal School of Art?",
            "options": ["Abanindranath Tagore", "Raja Ravi Varma", "Jamini Roy"],
            "answer": "Abanindranath Tagore",
            "explanation": (
                "Abanindranath Tagore led the Bengal School revivalist "
                "movement, supported by E.B. Havell."
            ),
        },
    },
    "modern_indian_art": {
        "title": "Modern Indian art (late 19th-20th century painters)",
        "syllabus": {
            "class": 12,
            "chapter": (
                "Modern Indian Art (Class 12, 'An Introduction to Indian "
                "Art – Part 2'), covering painters from Raja Ravi Varma to "
                "the Progressive Artists' Group. Verify the exact chapter "
                "number against your own textbook edition."
            ),
        },
        "region": "Across India, including Kerala/Travancore, Bengal, and Bombay.",
        "history": (
            "This period spans Raja Ravi Varma's academic oil-painting "
            "style blending European technique with Indian mythological "
            "subjects (late 19th century), Amrita Sher-Gil's modernist "
            "engagement with Indian rural life in the 1930s, Jamini Roy's "
            "deliberate turn to Bengali folk (patua) idioms, and the "
            "Progressive Artists' Group formed in Bombay in 1947 by artists "
            "including F.N. Souza, M.F. Husain, and S.H. Raza, who sought a "
            "modern Indian visual language independent of both colonial "
            "academicism and revivalist nationalism."
        ),
        "materials": (
            "Oil on canvas was common for Ravi Varma, Sher-Gil, and the "
            "Progressive Artists' Group; Jamini Roy used tempera and flat "
            "poster colours influenced by folk art."
        ),
        "visual_language": (
            "Approaches vary widely: Ravi Varma's illusionistic realism, "
            "Sher-Gil's expressive, simplified figuration, Roy's flat, bold "
            "patua-inspired forms, and the Progressive Artists' varied "
            "modernist experiments."
        ),
        "cultural_context": (
            "This period reflects debates about what a modern, independent "
            "Indian art should look like, in dialogue with both Western "
            "modernism and indigenous folk and classical traditions."
        ),
        "reflection": "Compare the visual approach of two artists from this period: how does each respond differently to the question of what makes art 'Indian' or 'modern'?",
        "sources": [
            (
                "Progressive Artists' Group overview",
                "https://en.wikipedia.org/wiki/Progressive_Artists%27_Group",
            ),
            (
                "Amrita Sher-Gil overview",
                "https://en.wikipedia.org/wiki/Amrita_Sher-Gil",
            ),
        ],
        "question": {
            "prompt": "Which group of artists, founded in 1947, is associated with modern Indian art after independence?",
            "options": [
                "The Progressive Artists' Group",
                "The Bengal School",
                "The Company School",
            ],
            "answer": "The Progressive Artists' Group",
            "explanation": (
                "The Progressive Artists' Group, founded in Bombay in 1947, "
                "included artists such as F.N. Souza, M.F. Husain, and S.H. "
                "Raza, who sought new directions for Indian modern art."
            ),
        },
    },
}

ADDITIONAL_QUESTIONS = {
    "gond": [
        {
            "prompt": "Which subjects may appear in contemporary Gond paintings?",
            "options": [
                "Animals, plants, stories, and everyday life",
                "Only maps of modern cities",
                "Only architectural floor plans",
            ],
            "answer": "Animals, plants, stories, and everyday life",
            "explanation": (
                "Gond artists work with varied subjects, including living "
                "beings, stories, and experiences from their worlds."
            ),
        },
        {
            "prompt": "What is a respectful way to describe Gond art?",
            "options": [
                "Recognize many artists and approaches within Gond communities",
                "Assume every Gond artist uses an identical style",
                "Treat one image as representing every Gond community",
            ],
            "answer": "Recognize many artists and approaches within Gond communities",
            "explanation": (
                "Gond is a broad community identity. Artists' approaches differ "
                "and should not be flattened into one formula."
            ),
        },
    ],
    "kalighat": [
        {
            "prompt": "Who were among the painters associated with Kalighat works?",
            "options": [
                "Patua painters",
                "Only palace miniature painters from Kangra",
                "Only mural conservators",
            ],
            "answer": "Patua painters",
            "explanation": (
                "Patua painters made works around the Kalighat area for local "
                "audiences, pilgrims, and visitors."
            ),
        },
        {
            "prompt": "Besides religious subjects, what could Kalighat paintings depict?",
            "options": [
                "Everyday life and social themes",
                "Only astronomical charts",
                "Only landscapes without figures",
            ],
            "answer": "Everyday life and social themes",
            "explanation": (
                "Kalighat works could respond to contemporary urban life as "
                "well as devotional themes."
            ),
        },
    ],
    "kangra": [
        {
            "prompt": "Which themes are often found in Kangra miniature painting?",
            "options": [
                "Narrative and devotional scenes, including Krishna stories",
                "Only geometric floor patterns",
                "Only modern industrial machinery",
            ],
            "answer": "Narrative and devotional scenes, including Krishna stories",
            "explanation": (
                "Kangra miniatures often draw on narrative and devotional "
                "subjects, including poetry and stories of Krishna."
            ),
        },
        {
            "prompt": "What does the word 'Pahari' refer to in this art context?",
            "options": [
                "A group of painting traditions from Himalayan hill regions",
                "A single pigment used on cloth",
                "A type of temple floor design",
            ],
            "answer": "A group of painting traditions from Himalayan hill regions",
            "explanation": (
                "Pahari describes a wider family of painting traditions from "
                "the Himalayan hill regions; Kangra is one regional school."
            ),
        },
    ],
    "kerala": [
        {
            "prompt": "Why should a mural be studied in its original building context?",
            "options": [
                "Its architecture and setting can shape how it is experienced",
                "The wall surface never affects the artwork",
                "Every mural was made as a portable paper picture",
            ],
            "answer": "Its architecture and setting can shape how it is experienced",
            "explanation": (
                "A mural belongs to a wall and a site; its placement and "
                "architectural setting are part of its experience."
            ),
        },
        {
            "prompt": "What is a careful way to think about the dates of Kerala murals?",
            "options": [
                "Different sites and paintings can belong to different periods",
                "Every surviving mural must be the same age",
                "All Kerala murals were painted in one year",
            ],
            "answer": "Different sites and paintings can belong to different periods",
            "explanation": (
                "Kerala's mural heritage spans multiple sites and periods, so "
                "specific works need site-specific research."
            ),
        },
    ],
    "madhubani": [
        {
            "prompt": "How was knowledge of Mithila painting often passed on?",
            "options": [
                "Through families and communities across generations",
                "Only through printed factory manuals",
                "Only through royal courts outside the region",
            ],
            "answer": "Through families and communities across generations",
            "explanation": (
                "Mithila painting has been sustained through community and "
                "family practices, while artists and formats have also changed."
            ),
        },
        {
            "prompt": "Which statement best describes Madhubani/Mithila painting today?",
            "options": [
                "A varied tradition practised by many artists and communities",
                "A style with one unchanging motif and one maker",
                "An art form limited to one modern material",
            ],
            "answer": "A varied tradition practised by many artists and communities",
            "explanation": (
                "There are different artists, communities, subjects, and "
                "materials within the broader Mithila painting tradition."
            ),
        },
    ],
    "mandana": [
        {
            "prompt": "Where might Mandana designs traditionally be made?",
            "options": [
                "On floors or walls in domestic spaces",
                "Only inside bound books",
                "Only on large temple cloth hangings",
            ],
            "answer": "On floors or walls in domestic spaces",
            "explanation": (
                "Mandana designs are associated with decorated floors and "
                "walls; their location and occasion matter."
            ),
        },
        {
            "prompt": "Why should viewers avoid assigning one universal meaning to every Mandana motif?",
            "options": [
                "Meanings can depend on local community, maker, and occasion",
                "All motifs have a single globally fixed meaning",
                "The design's context is never relevant",
            ],
            "answer": "Meanings can depend on local community, maker, and occasion",
            "explanation": (
                "Interpretation should be grounded in the context and knowledge "
                "of the people who make and use the designs."
            ),
        },
    ],
    "pichwai": [
        {
            "prompt": "Which devotional figure is strongly associated with many Pichhwai paintings?",
            "options": [
                "Shrinathji, a form of Krishna",
                "Only the Buddha",
                "Only a historical court ruler",
            ],
            "answer": "Shrinathji, a form of Krishna",
            "explanation": (
                "Many Pichhwais are connected with Shrinathji worship in the "
                "Pushtimarg tradition."
            ),
        },
        {
            "prompt": "Why might a temple display different Pichhwai images at different times?",
            "options": [
                "Images can relate to seasons, festivals, or rituals",
                "The paintings are randomly changed with no context",
                "A Pichhwai is always a permanent outdoor sign",
            ],
            "answer": "Images can relate to seasons, festivals, or rituals",
            "explanation": (
                "Some temple Pichhwais are selected to suit a devotional "
                "calendar, season, or occasion."
            ),
        },
    ],
    "warli": [
        {
            "prompt": "What scenes may Warli paintings communicate?",
            "options": [
                "Community activities, work, dance, and relationships with nature",
                "Only isolated royal portraits",
                "Only written lists of dates",
            ],
            "answer": "Community activities, work, dance, and relationships with nature",
            "explanation": (
                "Warli imagery can depict collective life and relationships "
                "with the natural world."
            ),
        },
        {
            "prompt": "What is an important limit when interpreting a Warli image?",
            "options": [
                "Visual motifs alone do not reveal the artist's identity or full meaning",
                "The style proves who made every image",
                "Every motif has the same meaning in every community",
            ],
            "answer": "Visual motifs alone do not reveal the artist's identity or full meaning",
            "explanation": (
                "A classifier can suggest a visual resemblance, but it cannot "
                "establish authorship, identity, or cultural meaning."
            ),
        },
    ],
    "bhimbetka": [
        {
            "prompt": "What is significant about Bhimbetka paintings for Indian art history?",
            "options": [
                "They are among the earliest known paintings on the Indian subcontinent",
                "They were made only in the Mughal period",
                "They show only Company School portraits",
            ],
            "answer": "They are among the earliest known paintings on the Indian subcontinent",
            "explanation": (
                "Bhimbetka's rock art spans a very long period and is a key "
                "reference point for the earliest evidence of artistic "
                "activity in the region."
            ),
        },
        {
            "prompt": "Which natural material often supplied red pigment at Bhimbetka?",
            "options": ["Red ochre (geru)", "Lapis lazuli", "Gold leaf"],
            "answer": "Red ochre (geru)",
            "explanation": (
                "Red ochre (geru), along with white and green pigments, was "
                "used to paint the Bhimbetka rock shelters."
            ),
        },
    ],
    "ajanta": [
        {
            "prompt": "Which technique describes how the Ajanta murals were painted?",
            "options": [
                "Onto specially prepared plaster (often called 'Indian fresco')",
                "Oil on canvas",
                "Watercolour on paper",
            ],
            "answer": "Onto specially prepared plaster (often called 'Indian fresco')",
            "explanation": (
                "Ajanta murals were painted onto a prepared mud, cow-dung, "
                "and rice-husk plaster ground, a technique sometimes loosely "
                "called 'Indian fresco'."
            ),
        },
        {
            "prompt": "Ajanta paintings are an especially important primary source for studying which period?",
            "options": [
                "Gupta and Vakataka era painting",
                "Mughal court painting",
                "Company School portraiture",
            ],
            "answer": "Gupta and Vakataka era painting",
            "explanation": (
                "Most surviving Ajanta murals are dated to the Gupta and "
                "Vakataka period, making the site a key reference for that "
                "era's painting."
            ),
        },
    ],
    "pala": [
        {
            "prompt": "The Pala school of painting is associated with which religious tradition?",
            "options": ["Buddhism", "Jainism", "Sikhism"],
            "answer": "Buddhism",
            "explanation": (
                "Pala manuscript painting is closely connected with "
                "Buddhist monastic centres such as Nalanda and Vikramashila."
            ),
        },
        {
            "prompt": "Why is Pala-style manuscript painting historically significant?",
            "options": [
                "It is among the earliest surviving Indian manuscript illustrations",
                "It was the first oil-painting tradition in India",
                "It originated in South India",
            ],
            "answer": "It is among the earliest surviving Indian manuscript illustrations",
            "explanation": (
                "Pala manuscripts preserve some of the earliest known "
                "illustrated Indian books, linking the mural tradition to "
                "later manuscript painting."
            ),
        },
    ],
    "western_indian_jain": [
        {
            "prompt": "A distinctive facial convention of the Western Indian (Jain) style is:",
            "options": [
                "An eye projecting beyond the outline of the face",
                "Fully shaded, three-dimensional faces",
                "Faces shown only in strict frontal view",
            ],
            "answer": "An eye projecting beyond the outline of the face",
            "explanation": (
                "This stylised convention, sometimes called the 'further "
                "eye', is a recognisable feature of the Western Indian Jain "
                "painting style."
            ),
        },
        {
            "prompt": "Who were major patrons of Western Indian Jain manuscripts?",
            "options": [
                "Jain merchant and monastic communities",
                "Mughal emperors exclusively",
                "British colonial officials",
            ],
            "answer": "Jain merchant and monastic communities",
            "explanation": (
                "These manuscripts were commonly commissioned by Jain "
                "merchant and monastic patrons, often as an act of "
                "religious merit."
            ),
        },
    ],
    "mughal": [
        {
            "prompt": "Mughal painting workshops are often referred to by which term?",
            "options": ["Karkhana", "Gharana", "Patashala"],
            "answer": "Karkhana",
            "explanation": (
                "Mughal court ateliers, where painters worked collaboratively "
                "on manuscripts, were known as karkhanas."
            ),
        },
        {
            "prompt": "Which illustrated manuscript is closely associated with Akbar's reign?",
            "options": ["Hamzanama", "Gitagovinda exclusively", "Bhagavata Purana exclusively"],
            "answer": "Hamzanama",
            "explanation": (
                "The Hamzanama is one of the great illustrated manuscript "
                "projects commissioned during Akbar's reign."
            ),
        },
    ],
    "deccani": [
        {
            "prompt": "A notable stylistic feature of Deccani painting is:",
            "options": [
                "A rich, jewel-toned and often dark palette",
                "Exclusively black-and-white line drawing",
                "Use of oil paint on canvas",
            ],
            "answer": "A rich, jewel-toned and often dark palette",
            "explanation": (
                "Deccani painting is often noted for its rich, saturated "
                "colour and lyrical, sometimes fantastical mood."
            ),
        },
        {
            "prompt": "Golconda was historically significant for Deccani art partly because of its:",
            "options": [
                "Trade links bringing wider artistic influences",
                "Isolation from all outside contact",
                "Status as a Mughal capital",
            ],
            "answer": "Trade links bringing wider artistic influences",
            "explanation": (
                "Golconda's trade connections helped bring varied artistic "
                "influences into Deccani painting."
            ),
        },
    ],
    "mewar": [
        {
            "prompt": "Ragamala paintings from Mewar typically illustrate:",
            "options": [
                "Musical modes (ragas) through pictorial scenes",
                "Only astronomical charts",
                "Maps of trade routes",
            ],
            "answer": "Musical modes (ragas) through pictorial scenes",
            "explanation": (
                "Ragamala series translate musical modes into visual scenes "
                "and moods, and are a notable Mewar painting genre."
            ),
        },
        {
            "prompt": "A visual hallmark of early Mewar painting is:",
            "options": [
                "Bold, flat fields of strong colour",
                "Subtle shading similar to European oil painting",
                "Monochrome ink wash only",
            ],
            "answer": "Bold, flat fields of strong colour",
            "explanation": (
                "Mewar painting is known for its direct, bold use of flat "
                "colour, especially strong reds and yellows."
            ),
        },
    ],
    "bundi_kota": [
        {
            "prompt": "Kota painting developed historically as:",
            "options": [
                "An offshoot of the Bundi school",
                "An entirely separate tradition from Rajasthan",
                "A style imported directly from Bengal",
            ],
            "answer": "An offshoot of the Bundi school",
            "explanation": (
                "Kota painting emerged later as a related offshoot of the "
                "Bundi school within the Hadoti region."
            ),
        },
        {
            "prompt": "A frequent subject in later Kota painting is:",
            "options": [
                "Royal hunting expeditions",
                "European naval battles",
                "Portraits of Mughal governors only",
            ],
            "answer": "Royal hunting expeditions",
            "explanation": (
                "Kota painting became especially known for dramatic hunting "
                "scenes set within lush landscapes."
            ),
        },
    ],
    "kishangarh": [
        {
            "prompt": "A distinctive facial feature often exaggerated in Kishangarh painting is:",
            "options": ["Elongated eyes", "Rounded cheeks only", "Absence of eyes"],
            "answer": "Elongated eyes",
            "explanation": (
                "Kishangarh painting, especially Bani Thani, is known for "
                "its distinctively elongated eyes and facial features."
            ),
        },
        {
            "prompt": "The Kishangarh style is closely connected with devotional themes of:",
            "options": [
                "Krishna and Radha",
                "The life of the Buddha",
                "Jain tirthankaras",
            ],
            "answer": "Krishna and Radha",
            "explanation": (
                "Kishangarh painting's lyrical, romantic mood is closely "
                "tied to Krishna-Radha devotional poetry and themes."
            ),
        },
    ],
    "basohli": [
        {
            "prompt": "A notable material sometimes used in Basohli painting to represent jewellery is:",
            "options": ["Beetle-wing cases", "Gold dust exclusively", "Mother-of-pearl inlay"],
            "answer": "Beetle-wing cases",
            "explanation": (
                "Basohli artists sometimes embedded iridescent beetle-wing "
                "cases to represent jewellery, a distinctive technique."
            ),
        },
        {
            "prompt": "Compared with later Kangra painting, the Basohli style is generally:",
            "options": [
                "Bolder and more intensely coloured",
                "Softer and more pastel",
                "Entirely black-and-white",
            ],
            "answer": "Bolder and more intensely coloured",
            "explanation": (
                "Basohli is known for intense colour contrasts and angular, "
                "emotionally vivid figures, contrasting with Kangra's softer "
                "naturalism."
            ),
        },
    ],
    "guler": [
        {
            "prompt": "The painter family associated with Pandit Seu and his sons Manaku and Nainsukh is linked to which school?",
            "options": ["Guler", "Company School", "Tanjore"],
            "answer": "Guler",
            "explanation": (
                "This family of painters is closely associated with the "
                "development of the naturalistic Guler style."
            ),
        },
        {
            "prompt": "A hallmark of Guler painting compared with earlier Basohli work is:",
            "options": [
                "Softer, more naturalistic modelling",
                "Bolder, flatter colour blocks",
                "Exclusive use of black ink line",
            ],
            "answer": "Softer, more naturalistic modelling",
            "explanation": (
                "Guler painting introduced a more refined, naturalistic "
                "treatment of the face and form than the earlier, bolder "
                "Basohli style."
            ),
        },
    ],
    "company_school": [
        {
            "prompt": "Company School paintings often served as documentary records of:",
            "options": [
                "Natural history, trades, and monuments",
                "Only royal coronations",
                "Only maritime battles",
            ],
            "answer": "Natural history, trades, and monuments",
            "explanation": (
                "Company School artists were frequently commissioned to "
                "document local flora and fauna, trades, and topographical "
                "views for their patrons."
            ),
        },
        {
            "prompt": "A stylistic feature of Company School painting is:",
            "options": [
                "Blending Indian technique with European perspective and shading",
                "Pure abstraction with no recognisable subject",
                "Exclusive focus on calligraphy",
            ],
            "answer": "Blending Indian technique with European perspective and shading",
            "explanation": (
                "Company School artists combined Indian miniature technique "
                "with European-style perspective and shading to suit their "
                "patrons' tastes."
            ),
        },
    ],
    "bengal_school": [
        {
            "prompt": "The Bengal School drew inspiration partly from:",
            "options": [
                "Ajanta murals and Mughal/Rajput miniatures",
                "Only contemporary European academic painting",
                "Only photographic realism",
            ],
            "answer": "Ajanta murals and Mughal/Rajput miniatures",
            "explanation": (
                "Bengal School artists deliberately looked to earlier "
                "Indian painting traditions, including Ajanta and Mughal/"
                "Rajput miniatures, for inspiration."
            ),
        },
        {
            "prompt": "The Bengal School movement is closely associated with which broader historical movement?",
            "options": [
                "The Swadeshi movement and search for a national artistic identity",
                "The founding of the Mughal empire",
                "The spread of Company School documentation",
            ],
            "answer": "The Swadeshi movement and search for a national artistic identity",
            "explanation": (
                "The Bengal School emerged alongside the Swadeshi movement "
                "and a broader search for a distinctly Indian modern art "
                "identity."
            ),
        },
    ],
    "modern_indian_art": [
        {
            "prompt": "Jamini Roy's mature style deliberately drew on:",
            "options": [
                "Bengali folk (patua) painting traditions",
                "Dutch Golden Age portraiture",
                "Deccani miniature conventions",
            ],
            "answer": "Bengali folk (patua) painting traditions",
            "explanation": (
                "Jamini Roy consciously turned to the flat, bold forms of "
                "Bengali folk/patua painting in his mature work."
            ),
        },
        {
            "prompt": "Raja Ravi Varma is especially known for:",
            "options": [
                "Blending European academic oil-painting technique with Indian mythological subjects",
                "Inventing the Bengal School wash technique",
                "Founding the Progressive Artists' Group",
            ],
            "answer": "Blending European academic oil-painting technique with Indian mythological subjects",
            "explanation": (
                "Raja Ravi Varma is best known for applying European "
                "academic oil-painting realism to Indian mythological and "
                "historical subjects."
            ),
        },
    ],
}


def quiz_questions(tradition_name: str) -> list[dict[str, object]]:
    if tradition_name not in TRADITIONS:
        raise ValueError(f"Unknown tradition: {tradition_name}")
    return [
        TRADITIONS[tradition_name]["question"],
        *ADDITIONAL_QUESTIONS[tradition_name],
    ]


def validate_traditions(class_names: list[str]) -> None:
    missing = sorted(set(class_names) - TRADITIONS.keys())
    if missing:
        raise ValueError(
            "No learning content is available for model classes: "
            + ", ".join(missing)
        )


def cbse_class_levels() -> list[str | int]:
    """Distinct syllabus 'class' values across all traditions, sorted with
    numeric CBSE classes first (11, 12) and non-numeric labels (such as
    'Enrichment', for topics not in the core NCERT painting chapters) last.
    """
    levels = {
        tradition.get("syllabus", {}).get("class", "Enrichment")
        for tradition in TRADITIONS.values()
    }
    numeric = sorted(level for level in levels if isinstance(level, int))
    other = sorted(level for level in levels if not isinstance(level, int))
    return [*numeric, *other]


def traditions_for_class_level(level: str | int | None) -> list[str]:
    """Tradition keys whose syllabus 'class' matches the given level.

    Pass None to return every tradition, regardless of syllabus mapping.
    """
    if level is None:
        return list(TRADITIONS)
    return [
        name
        for name, tradition in TRADITIONS.items()
        if tradition.get("syllabus", {}).get("class", "Enrichment") == level
    ]
