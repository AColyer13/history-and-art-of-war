#!/usr/bin/env python3
"""Write the curated event list used by the year map.

Dates follow widely used historical chronologies. Where a year is traditional
or disputed, the summary says so. Casualty figures are ranges or orders of
magnitude because counts vary by source.
"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "research", "events.json")

# id, title, start, end, kind, region, place, lat, lon, summary, cost, noteworthy, causes, foreshadows, sources
# causes/foreshadows: list of (year, id, note)

E = []


def add(id, title, start, end, kind, region, place, lat, lon, summary, cost, noteworthy, causes, foreshadows, sources):
    E.append({
        "id": id,
        "title": title,
        "start": start,
        "end": end,
        "kind": kind,
        "region": region,
        "place": place,
        "lat": lat,
        "lon": lon,
        "summary": summary,
        "cost": cost,
        "noteworthy": noteworthy,
        "causes": [{"year": y, "id": i, "note": n} for y, i, n in causes],
        "foreshadows": [{"year": y, "id": i, "note": n} for y, i, n in foreshadows],
        "sources": sources,
    })


# --- Ancient Near East, Egypt, Mediterranean ---
add("narmer-unification", "Unification traditions of early Egypt", -3100, -3100, "empire",
    "Africa", "Nile valley, Egypt", 26.0, 32.0,
    "Later Egyptian king lists and the Narmer Palette are used to date the joining of Upper and Lower Egypt to about this period. The fighting behind that tradition is poorly documented. Treat the year as a conventional marker, not a battle date.",
    "Human cost is unknown. Early royal art already shows bound captives, which later courts treated as a sign of victory.",
    True, [],
    [( -1274, "kadesh", "Later outcome: Egyptian and Hittite chariot armies would meet at Kadesh in a much better documented battle.")],
    ["Narmer Palette; Egyptian king lists; standard Egyptological chronologies"])

add("akkad-sargon", "Sargon of Akkad’s conquests", -2334, -2279, "empire",
    "Middle East", "Mesopotamia", 33.1, 44.4,
    "Sargon of Akkad is credited with conquering Sumerian city-states and building one of the first territorial empires in Mesopotamia. The dates follow the middle chronology and are approximate.",
    "City sieges and deportations are recorded in later copies of royal inscriptions. Exact losses are unknown.",
    True, [],
    [(-612, "nineveh-fall", "Later outcome: later Mesopotamian empires, including Assyria, would claim the same river lands until Nineveh fell.")],
    ["Sargon inscriptions in later copies; Mesopotamian king lists"])

add("kadesh", "Battle of Kadesh", -1274, -1274, "battle",
    "Middle East", "Kadesh, on the Orontes", 34.56, 36.52,
    "Ramesses II of Egypt and Muwatalli II of Hatti fought near Kadesh. Egyptian reliefs claim victory; the later treaty suggests a stalemate. Both sides used large chariot forces.",
    "Losses are not reliably counted. The campaign strained both kingdoms and ended in a famous surviving peace treaty.",
    True, [],
    [(-1259, "egypt-hatti-treaty", "Later outcome: Egypt and Hatti concluded a peace treaty a few years later, one of the oldest surviving diplomatic texts.")],
    ["Egyptian Kadesh inscriptions; Hittite texts; the Egyptian-Hittite treaty"])

add("egypt-hatti-treaty", "Egyptian–Hittite peace treaty", -1259, -1259, "treaty",
    "Middle East", "Egypt and Hatti", 30.0, 31.2,
    "Ramesses II and Hattusili III agreed a treaty of peace, alliance, and extradition. Copies survive in Egyptian and Hittite versions.",
    "The treaty paused a costly frontier war. It did not end violence in the wider region.",
    True, [(-1274, "kadesh", "The Kadesh campaign left both sides short of a decisive win.")],
    [(-1200, "bronze-collapse", "Later outcome: within decades the eastern Mediterranean palace system entered the crisis historians call the Late Bronze Age collapse.")],
    ["Egyptian-Hittite treaty texts"])

add("bronze-collapse", "Late Bronze Age collapse in the eastern Mediterranean", -1200, -1150, "empire",
    "Middle East", "Eastern Mediterranean", 35.0, 33.0,
    "Palace centers in Greece, Anatolia, the Levant, and Cyprus were destroyed or abandoned. Egypt survived in weakened form. Causes proposed include war, migration, drought, and systems failure. No single explanation is settled.",
    "Cities burned and trade networks broke. Population and literacy fell in several regions.",
    True, [(-1259, "egypt-hatti-treaty", "The great-power treaty system of the 13th century BCE did not survive the following crisis.")],
    [(-612, "nineveh-fall", "Later outcome: new states, including Israel, Phoenician cities, and later Assyria, rose in the political space left behind.")],
    ["Archaeological destruction layers; Egyptian and Ugaritic texts; scholarly syntheses of the collapse"])

add("zhou-shang", "Zhou conquest of Shang", -1046, -1046, "empire",
    "East Asia", "Muye, near the Yellow River", 35.6, 114.2,
    "The Zhou, under King Wu, defeated the Shang at Muye according to later Chinese tradition. The year 1046 BCE is a commonly used date; other chronologies differ.",
    "The conquest replaced one royal house with another and was later justified as a change of Heaven’s mandate.",
    True, [],
    [(-221, "qin-unification", "Later outcome: after centuries of Zhou fragmentation, Qin would unify the Chinese states.")],
    ["Shiji; Western Zhou bronze inscriptions; Xia-Shang-Zhou Chronology Project discussions"])

add("nineveh-fall", "Fall of Nineveh", -612, -612, "battle",
    "Middle East", "Nineveh", 36.36, 43.15,
    "A coalition including Babylonians and Medes took the Assyrian capital. Assyrian power, which had rested on siegecraft, deportation, and terror, collapsed within a few years.",
    "Assyrian cities were sacked. Subject peoples had already paid heavily in tribute and forced resettlement.",
    True, [],
    [(-539, "cyrus-babylon", "Later outcome: Babylon’s successor empire itself fell to Cyrus of Persia in 539 BCE.")],
    ["Babylonian chronicles; later Greek accounts"])

add("cyrus-babylon", "Cyrus takes Babylon", -539, -539, "empire",
    "Middle East", "Babylon", 32.54, 44.42,
    "Cyrus II of Persia took Babylon. The Cyrus Cylinder presents him as a restorer of cults; the military campaign is also recorded in the Nabonidus Chronicle.",
    "The city changed hands with less destruction than some earlier sieges, but Persian rule still rested on force and tribute.",
    True, [(-612, "nineveh-fall", "Babylon had risen as Assyria fell.")],
    [(-480, "xerxes-greece", "Later outcome: the Persian Empire later invaded Greece, opening the Persian Wars.")],
    ["Nabonidus Chronicle; Cyrus Cylinder; Herodotus"])

add("marathon", "Battle of Marathon", -490, -490, "battle",
    "Europe", "Marathon, Greece", 38.15, 23.96,
    "An Athenian-led Greek force defeated a Persian landing at Marathon during Darius I’s campaign.",
    "Greek and Persian dead are reported in ancient figures that historians treat cautiously. The battle became a founding story for Athens.",
    True, [(-499, "ionian-revolt", "The Ionian Revolt had drawn Persian attention to the Aegean.")],
    [(-480, "xerxes-greece", "Later outcome: Xerxes launched a larger invasion ten years later.")],
    ["Herodotus, Histories"])

add("ionian-revolt", "Ionian Revolt", -499, -493, "uprising",
    "Middle East", "Ionia, western Anatolia", 38.4, 27.1,
    "Greek cities of Ionia rebelled against Persian rule, with limited help from Athens and Eretria. Persia crushed the revolt.",
    "Miletus was sacked. The revolt widened into the Persian Wars.",
    True, [],
    [(-490, "marathon", "Later outcome: Darius sent a punitive expedition that ended at Marathon.")],
    ["Herodotus, Histories"])

add("xerxes-greece", "Xerxes’ invasion of Greece", -480, -479, "campaign",
    "Europe", "Thermopylae, Salamis, Plataea", 38.0, 23.7,
    "Xerxes invaded Greece. Persian forces won at Thermopylae, lost the sea fight at Salamis, and were defeated on land at Plataea in 479 BCE.",
    "Cities were burned, including Athens. Fleet and army losses were heavy on both sides.",
    True, [(-490, "marathon", "The earlier Persian defeat at Marathon did not end Persian aims in Greece.")],
    [(-431, "peloponnesian-war", "Later outcome: Athens’ wartime leadership of the Delian League fed rivalry with Sparta and the Peloponnesian War.")],
    ["Herodotus; Aeschylus, Persians; Thucydides on the later alliance system"])

add("peloponnesian-war", "Peloponnesian War", -431, -404, "war",
    "Europe", "Greek world", 37.98, 23.73,
    "Athens and Sparta, with their allies, fought a long war across Greece, the Aegean, and Sicily. Thucydides wrote a contemporary history of its first years and treated fear, honor, and interest as causes.",
    "Plague in Athens, the Sicilian disaster, and reprisals against cities such as Melos and Mytilene show the civilian cost. Sparta won, but the Greek city-states were exhausted.",
    True, [(-480, "xerxes-greece", "The Persian Wars left Athens leading a naval alliance that Sparta came to fear.")],
    [(-338, "chaeronea", "Later outcome: Macedon under Philip II later defeated the exhausted southern Greek states at Chaeronea.")],
    ["Thucydides; Xenophon, Hellenica"])

add("chaeronea", "Battle of Chaeronea", -338, -338, "battle",
    "Europe", "Chaeronea, Greece", 38.5, 22.85,
    "Philip II of Macedon defeated Athens and Thebes. Macedon became the leading power in Greece.",
    "The Sacred Band of Thebes was destroyed. Greek independence of action narrowed sharply.",
    True, [(-431, "peloponnesian-war", "Decades of Greek interstate war left the city-states unable to stop Macedon.")],
    [(-334, "alexander-campaigns", "Later outcome: Philip’s son Alexander launched the invasion of the Persian Empire.")],
    ["Diodorus; Plutarch; later summaries of Philip’s reign"])

add("alexander-campaigns", "Campaigns of Alexander the Great", -334, -323, "campaign",
    "Middle East", "From Greece to the Indus", 32.0, 44.0,
    "Alexander of Macedon conquered the Persian Empire, Egypt, and lands into Central Asia and northwest India. After his death the empire split among generals.",
    "Cities such as Tyre and Persepolis suffered sack or fire. Campaigns, sieges, and reprisals killed soldiers and civilians across three continents.",
    True, [(-338, "chaeronea", "Macedon’s victory in Greece made the eastern campaign possible.")],
    [(-301, "hellenistic-wars", "Later outcome: successor wars divided Alexander’s conquests into Hellenistic kingdoms.")],
    ["Arrian; Plutarch; Diodorus"])

add("hellenistic-wars", "Wars of Alexander’s successors", -323, -281, "war",
    "Middle East", "Eastern Mediterranean and western Asia", 36.0, 36.0,
    "The Diadochi fought for Alexander’s empire. Kingdoms of the Ptolemies, Seleucids, and Antigonids emerged.",
    "Repeated wars taxed cities and countryside from Greece to Iran.",
    False, [(-334, "alexander-campaigns", "Alexander left no settled succession.")],
    [],
    ["Diodorus; Plutarch"])

# --- China, India, Rome, steppe ---
add("warring-states", "Warring States period in China", -475, -221, "war",
    "East Asia", "Chinese states", 34.5, 110.0,
    "Qin, Chu, Qi, Yan, Han, Zhao, and Wei fought with mass infantry, cavalry, and crossbows. States built walls, registered households, and reformed armies. Military texts, including the Sunzi tradition, belong to this long age of war.",
    "Battles such as Changping were remembered for mass killings of surrendered soldiers. Ordinary people supplied grain, labor, and conscripts.",
    True, [(-1046, "zhou-shang", "The Zhou order had broken into competing states.")],
    [(-221, "qin-unification", "Later outcome: Qin conquered the other states and created a unified empire.")],
    ["Shiji; Zhan Guo Ce; excavated military texts"])

add("qin-unification", "Qin unification of China", -221, -221, "empire",
    "East Asia", "China", 34.3, 108.9,
    "Qin Shi Huang completed the conquest of the other Warring States. The new empire standardized script, weights, and administration, and used forced labor on walls, roads, and the imperial tomb.",
    "Unification ended interstate war for a time, but Qin rule was harsh. Rebellions followed the First Emperor’s death.",
    True, [(-475, "warring-states", "Qin’s military and administrative reforms were forged in the Warring States.")],
    [(-202, "han-founded", "Later outcome: after Qin’s collapse, the Han dynasty was founded.")],
    ["Shiji"])

add("punic-wars", "Punic Wars", -264, -146, "war",
    "Europe", "Western and central Mediterranean", 36.8, 10.2,
    "Rome and Carthage fought three wars for Sicily, Spain, Italy, and North Africa. Hannibal’s invasion of Italy in the Second Punic War nearly broke Rome. Rome destroyed Carthage in 146 BCE.",
    "Italy was ravaged in the Second War. Ancient figures for Cannae and other battles are large. Carthage’s destruction killed or enslaved a city population.",
    True, [],
    [(-146, "carthage-destroyed", "Later outcome: the Third Punic War ended with the destruction of Carthage.")],
    ["Polybius; Livy"])

add("carthage-destroyed", "Destruction of Carthage", -146, -146, "empire",
    "Africa", "Carthage", 36.85, 10.32,
    "Rome ended the Third Punic War by taking and destroying Carthage. Roman power in the western Mediterranean was unmatched.",
    "Survivors were killed or enslaved. The city’s end became a later byword for total defeat.",
    True, [(-264, "punic-wars", "A century of Roman-Carthaginian war ended here.")],
    [],
    ["Polybius; Appian"])

add("han-founded", "Han dynasty founded", -202, -202, "empire",
    "East Asia", "China", 34.3, 108.9,
    "Liu Bang defeated Xiang Yu and founded the Han. The new dynasty kept much of Qin’s centralized machinery while easing some of its harshest laws.",
    "The Chu-Han war left widespread devastation after Qin’s fall.",
    True, [(-221, "qin-unification", "Qin’s collapse opened a civil war.")],
    [(-119, "han-xiongnu", "Later outcome: Han emperors later fought long wars with the Xiongnu on the northern frontier.")],
    ["Shiji; Hanshu"])

add("kalinga", "Ashoka’s Kalinga war", -261, -261, "war",
    "South Asia", "Kalinga, eastern India", 20.3, 85.8,
    "Ashoka of the Mauryan Empire conquered Kalinga. His later edicts describe remorse at the killing and deportation, and announce a turn toward dhamma. The edicts are a rare royal admission of war’s cost.",
    "Ashoka’s own inscription claims 100,000 killed and 150,000 deported. Those figures are the king’s, not a modern count.",
    True, [],
    [],
    ["Ashoka’s Major Rock Edict 13"])

add("han-xiongnu", "Han–Xiongnu wars", -133, -89, "war",
    "East Asia", "Northern China and the steppe", 41.0, 110.0,
    "Emperor Wu of Han launched long campaigns against the Xiongnu, seeking horses, security, and control of western routes. The wars opened paths later called the Silk Roads and exhausted Han finances.",
    "Frontier populations suffered raids and conscription. Xiongnu and Han dead are poorly counted.",
    True, [(-202, "han-founded", "The Han inherited a northern frontier problem from Qin.")],
    [],
    ["Shiji; Hanshu"])

add("carrhae", "Battle of Carrhae", -53, -53, "battle",
    "Middle East", "Carrhae (Harran)", 36.86, 39.03,
    "Parthian horse archers and cataphracts destroyed a Roman army under Crassus. The defeat fixed a long Roman-Parthian frontier.",
    "Most of Crassus’ army was killed or captured.",
    True, [],
    [],
    ["Plutarch, Crassus; Cassius Dio"])

add("teutoburg", "Battle of the Teutoburg Forest", 9, 9, "battle",
    "Europe", "Germania", 52.4, 8.1,
    "An alliance of Germanic groups under Arminius destroyed three Roman legions under Varus. Rome stopped trying to annex Germania east of the Rhine.",
    "The legions were wiped out. The Rhine became a lasting frontier.",
    True, [],
    [],
    ["Tacitus; Cassius Dio; Velleius Paterculus"])

add("red-eyebrows", "Xin collapse and Han restoration", 9, 23, "uprising",
    "East Asia", "China", 34.5, 112.0,
    "Wang Mang’s Xin dynasty fell amid famine and rebellion, including the Red Eyebrows. The Eastern Han was restored.",
    "Civil war and famine killed large numbers; exact totals are unknown.",
    False, [],
    [],
    ["Hanshu; Hou Hanshu"])

add("three-kingdoms", "End of Han and the Three Kingdoms", 184, 280, "war",
    "East Asia", "China", 34.0, 112.0,
    "The Yellow Turban rebellion shook the Eastern Han. Warlords divided China into Wei, Shu, and Wu. The period later became a store of strategic stories, not all of them historical.",
    "Population fell sharply. War, plague, and displacement marked the third century.",
    True, [],
    [],
    ["Sanguozhi; Hou Hanshu"])

add("adrianople", "Battle of Adrianople", 378, 378, "battle",
    "Europe", "Adrianople (Edirne)", 41.68, 26.56,
    "Gothic forces defeated and killed the eastern emperor Valens. The battle exposed the limits of Roman field armies against settled and migrating armed groups inside the empire.",
    "A large part of the eastern field army was destroyed.",
    True, [],
    [(410, "sack-rome-410", "Later outcome: Gothic forces later entered Italy and sacked Rome in 410.")],
    ["Ammianus Marcellinus"])

add("sack-rome-410", "Sack of Rome by Alaric", 410, 410, "battle",
    "Europe", "Rome", 41.9, 12.5,
    "Visigoths under Alaric sacked Rome. The political shock was greater than the physical ruin. The western empire continued, but its Italian core was no longer secure.",
    "The sack lasted days. Later Christian writers treated it as a moral turning point.",
    True, [(378, "adrianople", "Adrianople had shown that Gothic armies could defeat imperial forces.")],
    [(476, "western-rome-end", "Later outcome: the western imperial court in Italy ended in 476.")],
    ["Zosimus; Augustine’s later reflections; contemporary chronicles"])

add("chalons", "Battle of the Catalaunian Plains", 451, 451, "battle",
    "Europe", "Near Châlons, Gaul", 48.96, 4.36,
    "A Roman-led coalition including Visigoths checked Attila’s Hunnic army in Gaul. The Huns withdrew, then invaded Italy the next year.",
    "Losses were heavy; the battle did not destroy Hunnic power at once.",
    False, [],
    [],
    ["Jordanes; later chronicles"])

add("western-rome-end", "End of the western Roman imperial court", 476, 476, "empire",
    "Europe", "Italy", 44.4, 12.2,
    "Odoacer deposed the boy emperor Romulus Augustulus. Roman institutions continued in the east at Constantinople. In the west, successor kingdoms ruled Italy, Gaul, Spain, and Africa.",
    "The change was a political end more than a single battle. Italian civilians had already lived through decades of invasion and civil war.",
    True, [(410, "sack-rome-410", "The sack of Rome was one sign of western imperial weakness.")],
    [],
    ["Jordanes; Marcellinus Comes; later Byzantine chronicles"])

# --- Medieval ---
add("justinian-wars", "Justinian’s reconquests", 533, 554, "campaign",
    "Europe", "North Africa, Italy, southern Spain", 41.9, 12.5,
    "The eastern Roman Empire under Justinian retook Vandal Africa and Ostrogothic Italy, at great cost. Plague from 541 onward compounded the wars.",
    "Italy was devastated by the Gothic War. Plague killed widely around the Mediterranean.",
    True, [],
    [],
    ["Procopius"])

add("sui-tang", "Sui unification and Tang founding", 581, 618, "empire",
    "East Asia", "China", 34.3, 108.9,
    "The Sui reunified China after centuries of division, then fell after costly wars against Goguryeo and internal revolt. The Tang took power in 618.",
    "Sui campaigns and canal labor imposed heavy burdens. Rebellion followed military failure.",
    True, [],
    [(751, "talas", "Later outcome: Tang power in Central Asia later met Abbasid forces at Talas.")],
    ["Suishu; Jiu Tangshu"])

add("islamic-conquests", "Early Islamic conquests", 632, 750, "campaign",
    "Middle East", "Arabia, Levant, Iran, Egypt, North Africa, Iberia", 33.3, 44.4,
    "After Muhammad’s death, Arab-led armies took Byzantine Syria and Egypt and overthrew the Sasanian Empire, then pushed into North Africa, Iberia, and Central Asia. Local populations, taxes, and religious change followed conquest at different speeds.",
    "Battles such as Yarmouk and al-Qadisiyyah broke imperial armies. Sieges and later civil wars added to the toll.",
    True, [],
    [(732, "tours", "Later outcome: Umayyad expansion into Gaul was checked near Tours in 732."),
     (751, "talas", "Later outcome: Abbasid and Tang forces met at Talas in 751.")],
    ["Al-Tabari; Byzantine and Armenian chronicles; later Islamic histories"])

add("yarmouk", "Battle of the Yarmuk", 636, 636, "battle",
    "Middle East", "Yarmuk River", 32.75, 35.95,
    "A Muslim Arab army defeated a larger Byzantine force. Byzantine Syria was lost.",
    "The defeat ended Byzantine field power in the Levant for centuries.",
    True, [(632, "islamic-conquests", "The battle was part of the early conquests after the Ridda wars.")],
    [],
    ["Al-Tabari; Byzantine chronicles"])

add("tours", "Battle of Tours / Poitiers", 732, 732, "battle",
    "Europe", "Near Tours, Francia", 47.39, 0.69,
    "Frankish forces under Charles Martel defeated an Umayyad army. Muslim rule remained in Iberia. Later European memory inflated the battle into a civilizational turning point; historians treat it as an important check, not the sole reason Islamic rule did not cross the Pyrenees for good.",
    "The campaign was one raid and battle among many along a moving frontier.",
    True, [(711, "iberia-711", "Umayyad forces had entered Iberia in 711.")],
    [],
    ["Chronicle of 754; later Frankish annals"])

add("iberia-711", "Umayyad conquest of Iberia begins", 711, 718, "campaign",
    "Europe", "Iberian Peninsula", 36.1, -5.3,
    "An army under Tariq ibn Ziyad crossed into Iberia. The Visigothic kingdom collapsed. Al-Andalus became a lasting Islamic polity.",
    "The conquest was rapid. Later centuries of frontier war followed.",
    True, [(632, "islamic-conquests", "The Iberian campaign continued the western expansion from North Africa.")],
    [(732, "tours", "Later outcome: a later raid into Francia was checked near Tours.")],
    ["Chronicle of 754; later Arabic histories"])

add("an-lushan", "An Lushan Rebellion", 755, 763, "uprising",
    "East Asia", "Tang China", 34.3, 108.9,
    "A frontier general rebelled against the Tang. The dynasty survived with foreign help, but lost much of its Central Asian reach. Census figures suggest a huge drop in registered population, from death and from people leaving the tax rolls.",
    "The rebellion is among the deadliest civil wars in premodern history. Counts are uncertain and very large.",
    True, [],
    [],
    ["Jiu Tangshu; Xin Tangshu"])

add("talas", "Battle of Talas", 751, 751, "battle",
    "Central Asia", "Talas River", 42.9, 71.4,
    "Abbasid and Tang armies fought near Talas. Tang forces withdrew. The battle is often linked, perhaps too neatly, to the later spread of papermaking westward.",
    "The strategic result was Tang retreat from the western Tarim approaches, not a remaking of China itself.",
    True, [(581, "sui-tang", "Tang expansion had reached deep into Central Asia.")],
    [],
    ["Tang histories; Arabic histories"])

add("lindisfarne", "Viking raid on Lindisfarne", 793, 793, "campaign",
    "Europe", "Lindisfarne, Northumbria", 55.67, -1.8,
    "A Viking raid on the monastery at Lindisfarne became a famous early marker of Scandinavian overseas attacks. Raids, trade, and later settlement followed across the British Isles, Francia, and beyond.",
    "Monasteries and coastal towns were looted. Captives were enslaved.",
    True, [],
    [(1066, "hastings", "Later outcome: Scandinavian and Norman power later shaped England, culminating in 1066.")],
    ["Anglo-Saxon Chronicle"])

add("charlemagne-saxons", "Charlemagne’s Saxon wars", 772, 804, "war",
    "Europe", "Saxony", 52.0, 9.0,
    "Charlemagne fought repeated campaigns to conquer and Christianize the Saxons. Forced conversion, deportation, and harsh capitularies accompanied the wars. In 800 he was crowned emperor in Rome.",
    "The Saxon wars lasted a generation. Reprisals included mass killings recorded in Frankish sources.",
    True, [],
    [],
    ["Royal Frankish Annals; Einhard"])

add("baghdad-founding", "Founding of Baghdad", 762, 762, "other",
    "Middle East", "Baghdad", 33.3, 44.4,
    "The Abbasid caliph al-Mansur founded Baghdad as a new capital. The city became a political and intellectual center. Its later sieges would mark turning points in Islamic and Mongol history.",
    "The founding itself was a political act. Later wars around the city killed many.",
    False, [],
    [(1258, "baghdad-1258", "Later outcome: Mongol forces sacked Baghdad in 1258.")],
    ["Al-Tabari; later Abbasid histories"])

add("huang-chao", "Huang Chao rebellion and Tang collapse", 874, 884, "uprising",
    "East Asia", "Tang China", 34.3, 108.9,
    "Huang Chao’s rebellion sacked Chang’an and fatally weakened the Tang. The dynasty formally ended in 907.",
    "The late Tang wars killed widely and broke central control.",
    False, [(755, "an-lushan", "The An Lushan rebellion had already weakened Tang central power.")],
    [],
    ["Xin Tangshu"])

add("hastings", "Norman conquest of England", 1066, 1071, "campaign",
    "Europe", "Hastings and England", 50.91, 0.49,
    "William of Normandy defeated Harold Godwinson at Hastings. Norman rule remade English landholding, language, and military obligation.",
    "The Harrying of the North later killed and displaced many people. Conquest was not finished at Hastings.",
    True, [(793, "lindisfarne", "England had already been reshaped by earlier Scandinavian invasions and settlement.")],
    [],
    ["Bayeux Tapestry; Anglo-Saxon Chronicle; William of Poitiers"])

add("manzikert", "Battle of Manzikert", 1071, 1071, "battle",
    "Middle East", "Manzikert (Malazgirt)", 39.14, 42.54,
    "Seljuk Turks under Alp Arslan defeated the Byzantine emperor Romanos IV. Anatolia opened to Turkic settlement and later Muslim polities.",
    "The military defeat was followed by Byzantine civil war. Anatolian towns changed hands over the following decades.",
    True, [],
    [(1096, "first-crusade", "Later outcome: Byzantine appeals for help formed part of the background to the First Crusade."),
     (1453, "constantinople-1453", "Later outcome: Ottoman heirs of the Anatolian Turkish polities later took Constantinople.")],
    ["Michael Attaleiates; later Byzantine and Islamic histories"])

add("first-crusade", "First Crusade", 1096, 1099, "campaign",
    "Middle East", "From Europe to Jerusalem", 31.78, 35.23,
    "Western European armies marched to the Levant and took Jerusalem in 1099. Crusader states were founded. Jewish communities in the Rhineland were massacred by some crusading bands on the way.",
    "The sack of Jerusalem killed many Muslim and Jewish inhabitants. The crusades began two centuries of intermittent holy war.",
    True, [(1071, "manzikert", "Byzantine losses in Anatolia formed part of the appeal for western help.")],
    [(1187, "hattin", "Later outcome: Saladin’s victory at Hattin in 1187 led to the loss of Jerusalem.")],
    ["Gesta Francorum; Fulcher of Chartres; Ibn al-Athir; Hebrew chronicles of the Rhineland massacres"])

add("hattin", "Battle of Hattin and loss of Jerusalem", 1187, 1187, "battle",
    "Middle East", "Hattin, near Tiberias", 32.8, 35.45,
    "Saladin defeated the army of the Kingdom of Jerusalem. Jerusalem surrendered later that year. The Third Crusade followed and failed to retake the city.",
    "The field army of the kingdom was destroyed. Captives were killed or ransomed.",
    True, [(1096, "first-crusade", "The crusader kingdom founded after 1099 was broken at Hattin.")],
    [],
    ["Imad al-Din; Ibn al-Athir; Latin crusade chronicles"])

add("genghis-rise", "Rise of the Mongol Empire", 1206, 1227, "empire",
    "Central Asia", "Mongolian steppe and beyond", 47.9, 106.9,
    "Temüjin was proclaimed Genghis Khan in 1206. Mongol armies conquered the Western Xia, parts of Jin China, Khwarezm, and lands toward the Caucasus. Organization, mobility, and terror against resisting cities marked the campaigns.",
    "Cities that resisted, including in Khwarezm, were massacred. The human cost across Asia was enormous.",
    True, [],
    [(1241, "mohi", "Later outcome: Mongol armies later reached Poland and Hungary in 1241."),
     (1258, "baghdad-1258", "Later outcome: a later Mongol army sacked Baghdad in 1258."),
     (1279, "song-falls", "Later outcome: Kublai Khan completed the conquest of Song China in 1279.")],
    ["Secret History of the Mongols; Persian and Chinese histories"])

add("mohi", "Mongol invasion of Hungary and Poland", 1241, 1242, "campaign",
    "Europe", "Mohi, Hungary, and Legnica", 47.98, 20.9,
    "Mongol armies defeated Hungarian forces at Mohi and a Polish-led force at Legnica, then withdrew in 1242 after Ögedei Khan’s death.",
    "Hungary was devastated. The withdrawal was sudden; the destruction was not.",
    True, [(1206, "genghis-rise", "The European campaign continued the Mongol expansion begun under Genghis Khan.")],
    [],
    ["Thomas of Split; Rogerius; Persian histories"])

add("baghdad-1258", "Mongol sack of Baghdad", 1258, 1258, "battle",
    "Middle East", "Baghdad", 33.3, 44.4,
    "Hülegü’s army took Baghdad and killed the Abbasid caliph. The sack ended Baghdad’s role as Abbasid capital. Mamluk forces later stopped a Mongol advance at Ain Jalut in 1260.",
    "Contemporary and later accounts describe very large death tolls. The city’s libraries and population suffered catastrophic loss.",
    True, [(1206, "genghis-rise", "The Ilkhanid campaign continued Mongol expansion."),
           (762, "baghdad-founding", "Baghdad had been the Abbasid capital since 762.")],
    [(1260, "ain-jalut", "Later outcome: Mamluk victory at Ain Jalut checked further Mongol advance into Syria and Egypt.")],
    ["Rashid al-Din; Ibn Kathir; Hülegü’s letters"])

add("ain-jalut", "Battle of Ain Jalut", 1260, 1260, "battle",
    "Middle East", "Ain Jalut, Galilee", 32.55, 35.36,
    "The Mamluk sultanate of Egypt defeated a Mongol force. The battle helped set a limit to Mongol expansion in the Levant.",
    "The fight was small compared with earlier Mongol campaigns, but its political result was large.",
    True, [(1258, "baghdad-1258", "The Mamluks faced the Mongols after Baghdad’s fall.")],
    [],
    ["Mamluk chronicles; Persian histories"])

add("song-falls", "Yuan conquest of Song China", 1276, 1279, "empire",
    "East Asia", "Southern China", 30.25, 120.17,
    "Kublai Khan’s Yuan forces took the Southern Song. The last Song court was destroyed at Yamen in 1279. China was reunified under Mongol rule.",
    "Sieges, including Xiangyang, and the final naval defeat killed many. Song loyalists remembered the fall as a catastrophe.",
    True, [(1206, "genghis-rise", "The conquest of Song completed a process begun under earlier Mongol rulers.")],
    [(1368, "ming-founded", "Later outcome: the Ming drove the Yuan from China in 1368.")],
    ["Songshi; Yuanshi"])

add("kamikaze", "Mongol invasions of Japan", 1274, 1281, "campaign",
    "East Asia", "Hakata Bay, Japan", 33.6, 130.4,
    "Yuan fleets invaded Japan in 1274 and 1281. Japanese resistance and storms wrecked the invasions. Later Japanese memory called the storms kamikaze, divine winds.",
    "Coastal fighting and shipwrecks killed invaders and defenders. Japan remained unconquered.",
    True, [(1276, "song-falls", "Kublai’s court sought to extend Yuan power after, and during, the Song conquest.")],
    [],
    ["Yuan histories; Japanese scrolls and chronicles"])

add("mamluk-delhi", "Delhi Sultanate and Mongol pressure", 1206, 1290, "empire",
    "South Asia", "Delhi and northern India", 28.61, 77.21,
    "The Delhi Sultanate, founded after Ghurid conquests, held northern India and repeatedly faced Mongol raids. Sultanate armies, slave soldiers, and fortresses shaped the period.",
    "Conquest and raids hit cities and countryside. Temple destruction and enslavement appear in contemporary accounts.",
    False, [],
    [],
    ["Minhaj-i-Siraj; later sultanate chronicles"])

add("mansa-musa", "Mali at its height", 1312, 1337, "empire",
    "Africa", "Mali, West Africa", 12.65, -8.0,
    "Under Mansa Musa, Mali controlled gold routes across the western Sahel. Power rested on cavalry, river towns, and tribute more than on a single famous battle. Musa’s hajj of 1324 advertised Mali’s wealth.",
    "Imperial expansion and slave-raiding still marked Sahelian warfare. The pilgrimage itself is not a war event.",
    False, [],
    [],
    ["Ibn Battuta; al-Umari; Ibn Khaldun"])

add("hundred-years", "Hundred Years’ War", 1337, 1453, "war",
    "Europe", "France and England", 48.85, 2.35,
    "England and France fought a long series of wars over the French crown, land, and sovereignty. English longbow victories at Crécy, Poitiers, and Agincourt did not prevent a French recovery aided by Joan of Arc and stronger royal finance.",
    "Armies lived off the French countryside. The Jacquerie, sieges, and later civil strife added civilian deaths. The Black Death overlapped the war.",
    True, [],
    [(1453, "castillon", "Later outcome: French victory at Castillon in 1453 ended English mainland holdings except Calais.")],
    ["Froissart; later French and English chronicles"])

add("black-death", "Black Death", 1346, 1353, "other",
    "Global", "Eurasia and North Africa", 45.0, 35.0,
    "Plague spread from Central Asia across the Mediterranean, Europe, and the Middle East. It was not a war, but it killed soldiers, taxpayers, and laborers, and it changed wages, recruitment, and the politics of armies.",
    "Death tolls of one third or more of some regional populations are commonly cited. Exact global totals are unknown.",
    True, [],
    [],
    ["Contemporary chronicles; modern demographic studies"])

add("timur", "Campaigns of Timur", 1370, 1405, "campaign",
    "Central Asia", "From Transoxiana to Delhi, Damascus, and Ankara", 39.65, 66.96,
    "Timur built an empire by campaigns of extreme violence against cities that resisted. He defeated the Golden Horde, sacked Delhi in 1398, took Damascus, and beat the Ottomans at Ankara in 1402.",
    "City massacres were deliberate. Delhi, Isfahan, and other cities suffered mass killings.",
    True, [],
    [(1402, "ankara-1402", "Later outcome: Timur’s victory at Ankara briefly broke Ottoman expansion.")],
    ["Yazdi; Ibn Arabshah; Delhi chronicles"])

add("ankara-1402", "Battle of Ankara", 1402, 1402, "battle",
    "Middle East", "Ankara", 39.93, 32.86,
    "Timur defeated and captured the Ottoman sultan Bayezid I. Ottoman expansion paused during an interregnum, then resumed.",
    "The Ottoman army was broken. Anatolia was partitioned among Bayezid’s sons.",
    True, [(1370, "timur", "Ankara was the western climax of Timur’s campaigns.")],
    [(1453, "constantinople-1453", "Later outcome: after recovery, the Ottomans took Constantinople in 1453.")],
    ["Ottoman and Timurid chronicles"])

add("ming-founded", "Ming dynasty founded", 1368, 1368, "empire",
    "East Asia", "China", 32.06, 118.8,
    "Zhu Yuanzhang, the Hongwu emperor, drove the Yuan from China and founded the Ming. Early Ming rule rebuilt walls, tax systems, and a large hereditary military.",
    "The late Yuan wars had already devastated parts of China.",
    True, [(1276, "song-falls", "Mongol Yuan rule had followed the Song conquest.")],
    [(1449, "tumu", "Later outcome: the Ming later suffered a shocking defeat by the Oirat at Tumu.")],
    ["Mingshi"])

add("tumu", "Tumu Crisis", 1449, 1449, "battle",
    "East Asia", "Tumu, north China", 40.4, 115.6,
    "The Oirat Mongols captured the Zhengtong emperor. Beijing held. The crisis exposed weaknesses in Ming frontier command.",
    "A large Ming army was destroyed. The emperor’s capture was a political shock.",
    True, [(1368, "ming-founded", "The Ming had inherited a long northern frontier war with Mongol powers.")],
    [],
    ["Mingshi"])

add("constantinople-1453", "Ottoman conquest of Constantinople", 1453, 1453, "battle",
    "Europe", "Constantinople", 41.01, 28.98,
    "Mehmed II took Constantinople with a large army and cannon. The Byzantine Empire ended. The city became the Ottoman capital. Greek scholars and texts moved west, and European states looked harder at Atlantic routes.",
    "The siege and sack killed and enslaved many inhabitants. The city was then resettled by Ottoman order.",
    True, [(1071, "manzikert", "Byzantine loss of Anatolia had begun a long retreat."),
           (1402, "ankara-1402", "Ottoman recovery after Ankara restored the drive toward the city.")],
    [(1529, "vienna-1529", "Later outcome: Ottoman armies later besieged Vienna in 1529."),
     (1498, "da-gama", "Later outcome: Portuguese voyages around Africa opened Indian Ocean war and trade without crossing Ottoman lands.")],
    ["Kritoboulos; Doukas; Ottoman chronicles"])

add("castillon", "Battle of Castillon", 1453, 1453, "battle",
    "Europe", "Castillon, France", 44.85, -0.05,
    "French artillery helped defeat an English army. The Hundred Years’ War ended in practice. Calais remained English until 1558.",
    "The battle itself was limited. The war’s longer cost had fallen on French civilians for generations.",
    True, [(1337, "hundred-years", "Castillon closed the long Anglo-French war.")],
    [],
    ["French and English chronicles"])

add("reconquista-granada", "Fall of Granada", 1492, 1492, "empire",
    "Europe", "Granada", 37.18, -3.6,
    "The Catholic Monarchs took Granada, ending the last Muslim kingdom in Iberia. The same year, Columbus sailed west, and Jews were expelled from Spain. Muslims faced forced conversion later.",
    "The war for Granada was the last stage of a centuries-long frontier. Expulsion and later persecution followed conquest.",
    True, [],
    [(1492, "columbus-1492", "Later outcome: Atlantic expansion began the same year as Granada’s fall.")],
    ["Christian and Muslim chronicles of the Granada war"])

add("columbus-1492", "Columbus reaches the Caribbean", 1492, 1492, "other",
    "Americas", "Caribbean", 24.0, -74.5,
    "Columbus’s voyage opened sustained European invasion of the Americas. It was not a battle, but it began wars of conquest, enslavement, and demographic collapse.",
    "Indigenous deaths from violence, forced labor, and introduced disease became catastrophic in the following century.",
    True, [(1492, "reconquista-granada", "Iberian crusading and Atlantic expansion were politically linked in 1492.")],
    [(1521, "tenochtitlan", "Later outcome: Spanish-led forces took Tenochtitlan in 1521."),
     (1533, "inca-fall", "Later outcome: the Inca Empire was broken in the 1530s.")],
    ["Columbus’s journal in later copies; Indigenous and Spanish accounts of the aftermath"])

add("da-gama", "Vasco da Gama reaches India", 1498, 1498, "other",
    "South Asia", "Calicut", 11.25, 75.78,
    "A Portuguese fleet reached Calicut by sailing around Africa. Portugal then used armed ships to break into Indian Ocean trade. Naval cannon, not only commerce, decided many encounters.",
    "Portuguese bombardments of coastal towns began soon after. Local merchants and rulers faced a new kind of sea war.",
    True, [(1453, "constantinople-1453", "Ottoman control of eastern Mediterranean routes was one spur to Atlantic and African voyages.")],
    [],
    ["Portuguese voyage accounts; Indian Ocean chronicles"])

# --- Early modern ---
add("tenochtitlan", "Fall of Tenochtitlan", 1521, 1521, "battle",
    "Americas", "Tenochtitlan (Mexico City)", 19.43, -99.13,
    "Hernán Cortés, with a large Indigenous coalition, especially Tlaxcalans, took the Mexica capital after siege, smallpox, and fighting on the causeways. The Aztec Empire collapsed.",
    "The siege killed many defenders and civilians. Smallpox had already struck the city. Conquest was a coalition war, not a handful of Spaniards alone.",
    True, [(1492, "columbus-1492", "Caribbean conquest and disease preceded the Mexican campaign.")],
    [],
    ["Florentine Codex; Bernal Díaz; Cortés’s letters"])

add("inca-fall", "Spanish invasion of the Inca Empire", 1532, 1572, "campaign",
    "Americas", "Cajamarca and the Andes", -7.16, -78.51,
    "Francisco Pizarro captured the Inca ruler Atahualpa at Cajamarca in 1532. Civil war among Inca factions, disease, and Spanish arms broke the empire. Resistance continued for decades, ending with the fall of Vilcabamba in 1572.",
    "Andean populations collapsed from violence, labor drafts, and epidemic disease.",
    True, [(1492, "columbus-1492", "The Andean invasion followed the wider Spanish conquest of the Americas.")],
    [],
    ["Cieza de León; Titu Cusi; Spanish chronicles"])

add("mohacs", "Battle of Mohács", 1526, 1526, "battle",
    "Europe", "Mohács, Hungary", 45.99, 18.68,
    "Suleiman I defeated and killed King Louis II of Hungary. Hungary was partitioned. Ottoman power reached deep into central Europe.",
    "The Hungarian royal army was destroyed. Occupation and later sieges followed.",
    True, [(1453, "constantinople-1453", "Ottoman expansion continued after the fall of Constantinople.")],
    [(1529, "vienna-1529", "Later outcome: Suleiman besieged Vienna in 1529.")],
    ["Ottoman and Hungarian chronicles"])

add("panipat-1526", "First Battle of Panipat", 1526, 1526, "battle",
    "South Asia", "Panipat, India", 29.39, 76.97,
    "Babur defeated Ibrahim Lodi with cavalry and gunpowder weapons. The Mughal Empire began in northern India.",
    "The Lodi army was broken. Mughal consolidation took further wars.",
    True, [],
    [(1556, "panipat-1556", "Later outcome: Akbar’s forces won a second battle at Panipat in 1556.")],
    ["Baburnama"])

add("vienna-1529", "First Ottoman siege of Vienna", 1529, 1529, "battle",
    "Europe", "Vienna", 48.21, 16.37,
    "Suleiman’s army besieged Vienna and withdrew. The city became a lasting Habsburg frontier fortress against the Ottomans.",
    "The campaign ravaged the Hungarian and Austrian approaches.",
    True, [(1526, "mohacs", "Mohács opened the road toward Vienna.")],
    [(1683, "vienna-1683", "Later outcome: a second great Ottoman siege of Vienna failed in 1683.")],
    ["Habsburg and Ottoman accounts"])

add("panipat-1556", "Second Battle of Panipat", 1556, 1556, "battle",
    "South Asia", "Panipat, India", 29.39, 76.97,
    "Akbar’s regent Bairam Khan defeated Hemu. Mughal rule in north India was secured.",
    "The battle restored Mughal fortunes after Humayun’s death.",
    False, [(1526, "panipat-1526", "Babur’s victory had founded the dynasty that Akbar inherited.")],
    [],
    ["Akbarnama"])

add("lepanto", "Battle of Lepanto", 1571, 1571, "battle",
    "Europe", "Gulf of Patras", 38.25, 21.3,
    "A Holy League fleet, mainly Spanish, Venetian, and papal, defeated the Ottoman fleet. Galley warfare still decided the day. Ottoman sea power recovered enough to take Cyprus and later rebuild a fleet.",
    "Tens of thousands of oarsmen and soldiers were killed, wounded, or captured. Many galley rowers were enslaved.",
    True, [],
    [],
    ["Venetian, Spanish, and Ottoman accounts"])

add("armada", "Spanish Armada campaign", 1588, 1588, "campaign",
    "Europe", "English Channel and British Isles", 50.0, -4.0,
    "Philip II sent a fleet to escort an invasion of England. English ships, Dutch help, and storms broke the campaign. Spain remained a major power; the defeat was not the sudden end of Spanish sea strength.",
    "Many Spanish sailors died in battle, wrecks, and on the Irish coast.",
    True, [],
    [],
    ["Spanish and English state papers; contemporary narratives"])

add("imjin", "Imjin War", 1592, 1598, "war",
    "East Asia", "Korea", 37.57, 126.98,
    "Toyotomi Hideyoshi invaded Korea. Japanese armies took Seoul and Pyongyang. Joseon resistance, Korean naval victories under Yi Sun-sin, and Ming intervention drove the war into a long stalemate. Japan withdrew after Hideyoshi’s death.",
    "Korea was devastated. Civilians were killed, enslaved, and starved. The war weakened Ming finances.",
    True, [],
    [(1600, "sekigahara", "Later outcome: Hideyoshi’s death and the Korean failure fed the struggle that ended at Sekigahara.")],
    ["Joseon annals; Ming records; Japanese campaign accounts"])

add("sekigahara", "Battle of Sekigahara", 1600, 1600, "battle",
    "East Asia", "Sekigahara, Japan", 35.37, 136.47,
    "Tokugawa Ieyasu defeated a western coalition. The Tokugawa shogunate followed in 1603 and lasted until 1868.",
    "The battle was short and decisive. It closed the age of unification wars.",
    True, [(1592, "imjin", "The Korean war had strained Hideyoshi’s coalition.")],
    [],
    ["Japanese chronicles of the unification wars"])

add("thirty-years", "Thirty Years’ War", 1618, 1648, "war",
    "Europe", "Central Europe", 50.08, 14.44,
    "A Bohemian revolt widened into a European war involving the Habsburgs, German princes, Denmark, Sweden, France, and others. Religion, dynastic power, and the constitution of the Holy Roman Empire were all at stake. The Peace of Westphalia ended the war in 1648.",
    "Parts of Germany lost a large share of their population to battle, famine, and disease. Armies lived by plunder.",
    True, [],
    [(1648, "westphalia", "Later outcome: the Peace of Westphalia settled the war and is often treated as a marker in the history of European states.")],
    ["Contemporary pamphlets and chronicles; modern syntheses"])

add("westphalia", "Peace of Westphalia", 1648, 1648, "treaty",
    "Europe", "Münster and Osnabrück", 51.96, 7.63,
    "Treaties ended the Thirty Years’ War and the Eighty Years’ War between Spain and the Dutch Republic. Historians debate how far Westphalia created the modern state system. It did confirm a more plural European order and Swiss and Dutch independence in legal form.",
    "The peace stopped a war that had killed millions. It did not end European war.",
    True, [(1618, "thirty-years", "The treaties closed the Thirty Years’ War.")],
    [],
    ["Texts of the Münster and Osnabrück treaties"])

add("qing-ming", "Qing conquest of Ming China", 1644, 1683, "empire",
    "East Asia", "China", 39.9, 116.4,
    "After rebel armies took Beijing and the Chongzhen emperor died, Qing forces entered China. Ming resistance continued in the south and on Taiwan until 1683. The conquest included massacres in cities that resisted, such as Yangzhou.",
    "The Ming-Qing transition killed millions through war, famine, and epidemic. Regional studies give very high death tolls.",
    True, [],
    [],
    ["Qing and Ming records; local gazetteers"])

add("vienna-1683", "Second siege of Vienna and the Great Turkish War", 1683, 1699, "war",
    "Europe", "Vienna and Hungary", 48.21, 16.37,
    "An Ottoman army besieged Vienna. A relief army including Polish forces under John III Sobieski broke the siege. The Habsburgs then reconquered most of Hungary. The war ended with the Treaty of Karlowitz in 1699.",
    "The siege and the Hungarian campaigns killed soldiers and civilians across the frontier.",
    True, [(1529, "vienna-1529", "Vienna had already been the symbolic Habsburg-Ottoman frontier since 1529.")],
    [],
    ["Habsburg, Polish, and Ottoman accounts; Treaty of Karlowitz"])

add("glorious-revolution", "Glorious Revolution and the Nine Years’ War", 1688, 1697, "war",
    "Europe", "Britain, Ireland, and western Europe", 51.5, -0.13,
    "William of Orange took the English throne. Jacobite war in Ireland followed, including the Boyne. England joined a European coalition against Louis XIV.",
    "Irish campaigns and continental war added to the cost of Louis XIV’s wars.",
    False, [],
    [],
    ["English, Irish, and French state papers"])

add("spanish-succession", "War of the Spanish Succession", 1701, 1714, "war",
    "Europe", "Europe and overseas colonies", 40.42, -3.7,
    "European powers fought over whether a Bourbon would hold Spain and its empire. Marlborough’s campaigns and French recovery ended in the Utrecht settlement, which limited Bourbon union of France and Spain and gave Britain Gibraltar, Minorca, and the asiento slave-trading contract.",
    "Battles such as Blenheim and Malplaquet were costly. The asiento clause tied the peace to the Atlantic slave trade.",
    True, [],
    [],
    ["Treaty of Utrecht; campaign histories"])

add("nantu", "Qing consolidation and the High Qing wars", 1683, 1760, "campaign",
    "East Asia", "China, Mongolia, Xinjiang, Tibet", 39.9, 116.4,
    "After taking Taiwan, the Qing fought the Zunghar Mongols and extended control into Tibet, Mongolia, and Xinjiang. The empire reached its greatest territorial extent in the 18th century.",
    "The Zunghar wars were extremely destructive on the steppe. Qing sources and later research describe near-destruction of the Zunghar polity.",
    True, [(1644, "qing-ming", "Qing rule in China was the base for later Inner Asian campaigns.")],
    [],
    ["Qing records; modern studies of the Zunghar wars"])

# --- 18th-19th century ---
add("seven-years", "Seven Years’ War", 1756, 1763, "war",
    "Global", "Europe, Americas, Africa, Asia", 52.5, 13.4,
    "A world war joined Prussia’s struggle with Austria, Russia, and France to Anglo-French fighting in North America, the Caribbean, West Africa, India, and the Philippines. Britain emerged with Canada and a stronger position in India. Prussia survived.",
    "European battles and colonial campaigns killed widely. The war’s debts helped unsettle Britain’s American colonies and the French monarchy.",
    True, [],
    [(1757, "plassey", "Later outcome: Plassey in 1757 opened East India Company territorial power in Bengal."),
     (1775, "american-revolution", "Later outcome: British war debts and imperial policy fed the American Revolution.")],
    ["Treaty of Paris 1763; Frederick II’s writings; colonial campaign records"])

add("plassey", "Battle of Plassey", 1757, 1757, "battle",
    "South Asia", "Plassey, Bengal", 23.8, 88.25,
    "Robert Clive’s East India Company force defeated Siraj-ud-Daulah, with key Bengali commanders withholding support. Company rule in Bengal followed.",
    "The battle itself was small. Company extraction afterward contributed to famine, including the Bengal famine of 1770.",
    True, [(1756, "seven-years", "Plassey sat inside the wider Anglo-French war.")],
    [(1857, "india-1857", "Later outcome: Company rule later faced the uprising of 1857.")],
    ["Company and Persian-language accounts; modern histories of Bengal"])

add("american-revolution", "American Revolutionary War", 1775, 1783, "war",
    "Americas", "Thirteen Colonies and wider Atlantic", 39.95, -75.16,
    "Thirteen British colonies rebelled and, with French, Spanish, and Dutch help, won independence. The war was also a civil war among colonists and involved Native nations choosing sides or fighting for their own survival.",
    "Battle deaths were only part of the toll. Disease, displacement of Loyalists, and attacks on Native communities added to the cost.",
    True, [(1756, "seven-years", "The Seven Years’ War left Britain with debts and a larger American empire to govern.")],
    [(1789, "french-revolution", "Later outcome: French intervention helped American independence and worsened French finances, one background to 1789."),
     (1804, "haiti-independence", "Later outcome: revolutionary ideas and imperial war also shaped the Haitian Revolution.")],
    ["Declaration of Independence; Treaty of Paris 1783; military records"])

add("french-revolution", "French Revolution and revolutionary wars", 1789, 1799, "war",
    "Europe", "France and Europe", 48.85, 2.35,
    "The French Revolution overthrew the monarchy and led to wars against European coalitions. Mass conscription, the levée en masse, and political terror changed the scale of war. Napoleon rose as a general of the Republic.",
    "The Vendée war, foreign campaigns, and political executions killed large numbers of civilians and soldiers.",
    True, [(1775, "american-revolution", "French debts from the American war were one pressure on the monarchy.")],
    [(1803, "napoleonic-wars", "Later outcome: Napoleon’s empire carried revolutionary and imperial war across Europe.")],
    ["Revolutionary decrees; contemporary accounts; campaign records"])

add("haiti-independence", "Haitian Revolution", 1791, 1804, "uprising",
    "Americas", "Saint-Domingue / Haiti", 18.54, -72.34,
    "Enslaved people in France’s richest Caribbean colony rose in 1791. Toussaint Louverture and later Jean-Jacques Dessalines led a war against French, Spanish, and British forces. Haiti declared independence in 1804.",
    "The war was among the deadliest in the Americas. French expeditionary losses to fighting and yellow fever were severe. The plantation system was destroyed.",
    True, [(1789, "french-revolution", "Revolutionary France’s debates over rights and slavery formed part of the background.")],
    [],
    ["Haitian and French records; contemporary pamphlets"])

add("napoleonic-wars", "Napoleonic Wars", 1803, 1815, "war",
    "Europe", "Europe, Egypt, and the Atlantic", 48.85, 2.35,
    "Napoleon’s France fought shifting coalitions. Victories at Austerlitz and elsewhere built a continental empire. The Peninsular War, the 1812 invasion of Russia, and the 1813–14 campaigns broke it. Napoleon returned in 1815 and was defeated at Waterloo.",
    "Deaths across the wars are counted in the millions, including civilians killed by foraging, siege, and reprisal. The Russian campaign destroyed most of the Grande Armée.",
    True, [(1789, "french-revolution", "Napoleon inherited the revolutionary wars and remade them as imperial campaigns.")],
    [(1812, "russia-1812", "Later outcome: the 1812 Russian campaign was the turning disaster."),
     (1815, "waterloo", "Later outcome: Waterloo ended the Hundred Days."),
     (1815, "vienna-congress", "Later outcome: the Congress of Vienna tried to rebuild a European order.")],
    ["Napoleonic bulletins, to be read with care; coalition records; Clausewitz, On War, written from this experience"])

add("russia-1812", "Napoleon’s invasion of Russia", 1812, 1812, "campaign",
    "Europe", "From the Niemen to Moscow", 55.75, 37.62,
    "Napoleon invaded Russia with a huge multinational army, took Moscow, and retreated in winter. Russian strategy, distance, supply failure, and climate destroyed the invasion.",
    "Hundreds of thousands of soldiers died. Russian civilians suffered occupation, fire, and scorched-earth losses.",
    True, [(1803, "napoleonic-wars", "The invasion was the high-water mark of Napoleonic continental war.")],
    [(1815, "waterloo", "Later outcome: the disaster of 1812 opened the campaigns that ended at Waterloo.")],
    ["Russian and French campaign records; Clausewitz, who served in 1812"])

add("waterloo", "Waterloo and the end of the Napoleonic Wars", 1815, 1815, "battle",
    "Europe", "Waterloo", 50.68, 4.41,
    "British, Dutch, and German forces under Wellington, joined by Prussians under Blücher, defeated Napoleon. The Hundred Days ended. Napoleon was exiled to Saint Helena.",
    "The day’s fighting was intense. The wider war’s cost had already been paid across Europe.",
    True, [(1812, "russia-1812", "The Russian campaign began the unraveling of Napoleon’s empire.")],
    [(1815, "vienna-congress", "Later outcome: the Vienna settlement framed European diplomacy after the wars.")],
    ["Coalition after-action reports; contemporary accounts"])

add("vienna-congress", "Congress of Vienna", 1814, 1815, "treaty",
    "Europe", "Vienna", 48.21, 16.37,
    "The victorious powers redrew Europe, restored many dynasties, and created a concert system meant to prevent another hegemonic war. The settlement ignored liberal and national movements that later shook it.",
    "The congress ended a generation of war. It also restored conservative rule over many peoples.",
    True, [(1803, "napoleonic-wars", "The congress settled the Napoleonic Wars.")],
    [(1848, "revolutions-1848", "Later outcome: the 1848 revolutions challenged the Vienna order."),
     (1914, "ww1", "Later outcome: great-power war on a continental scale returned in 1914, after the concert system had broken down.")],
    ["Final Act of the Congress of Vienna"])

add("latin-american-independence", "Spanish American wars of independence", 1810, 1826, "war",
    "Americas", "Spanish America", -12.05, -77.04,
    "Creole and popular armies fought Spanish royalists across South and Central America. Leaders included Bolívar, San Martín, and many regional commanders. Brazil’s separation from Portugal followed a different path.",
    "Wars of independence killed soldiers and civilians and left new republics with weak institutions and later civil wars.",
    True, [(1808, "napoleon-spain", "Napoleon’s seizure of the Spanish crown opened the imperial crisis.")],
    [],
    ["Independence-era proclamations; military records"])

add("napoleon-spain", "Napoleon invades Spain", 1808, 1808, "campaign",
    "Europe", "Spain", 40.42, -3.7,
    "Napoleon forced the Spanish Bourbons aside and placed his brother Joseph on the throne. Popular resistance and the Peninsular War followed. Spanish American elites faced a legitimacy crisis.",
    "The Peninsular War became a grinding conflict of regular armies and guerrillas.",
    True, [(1803, "napoleonic-wars", "The invasion was part of Napoleon’s continental system.")],
    [(1810, "latin-american-independence", "Later outcome: the Spanish imperial crisis fed independence wars in the Americas.")],
    ["Spanish and French records"])

add("revolutions-1848", "Revolutions of 1848", 1848, 1849, "uprising",
    "Europe", "European cities from Paris to Vienna", 48.85, 2.35,
    "Liberal, national, and social revolutions shook France, the German and Italian states, the Habsburg Empire, and elsewhere. Most were defeated or contained. The Vienna settlement survived in form, but nationalism and the social question remained.",
    "Street fighting, especially in Paris, Vienna, and Budapest, killed thousands. Habsburg reconquest of Hungary was particularly harsh.",
    True, [(1815, "vienna-congress", "The 1815 settlement had restored conservative dynasties.")],
    [],
    ["Contemporary newspapers; Habsburg and French records"])

add("opium-war", "First Opium War", 1839, 1842, "war",
    "East Asia", "China coast", 23.13, 113.26,
    "Britain went to war after Qing officials destroyed opium stocks at Canton. Steamships and naval guns forced Qing concessions. The Treaty of Nanjing ceded Hong Kong and opened treaty ports.",
    "Chinese military and civilian losses exceeded British losses. The war began a century of unequal treaties.",
    True, [],
    [(1850, "taiping", "Later outcome: Qing weakness after the war formed part of the background to the Taiping civil war."),
     (1894, "sino-japanese-1894", "Later outcome: further defeats, including by Japan in 1894–95, deepened the Qing crisis.")],
    ["Treaty of Nanjing; Qing and British records"])

add("taiping", "Taiping Civil War", 1850, 1864, "war",
    "East Asia", "Southern and central China", 32.06, 118.8,
    "Hong Xiuquan’s Taiping Heavenly Kingdom seized Nanjing and fought the Qing for fourteen years. Regional armies, including Zeng Guofan’s, eventually crushed the Taiping. Other rebellions, including the Nian, overlapped.",
    "Death tolls of 20 million or more are commonly cited. The war was one of the deadliest conflicts in history.",
    True, [(1839, "opium-war", "Qing military and fiscal weakness after the Opium War formed part of the setting.")],
    [],
    ["Qing records; Taiping documents; modern demographic studies"])

add("crimea", "Crimean War", 1853, 1856, "war",
    "Europe", "Crimea, the Black Sea, and the Baltic", 44.6, 33.5,
    "Russia fought the Ottoman Empire, Britain, France, and later Sardinia. Siege warfare at Sevastopol, steam logistics, and press reporting marked the war. Disease killed more soldiers than battle.",
    "Military deaths were high, largely from sickness. The war exposed administrative failure, especially in British medical care.",
    True, [],
    [],
    ["Treaty of Paris 1856; medical and military reports"])

add("india-1857", "Indian uprising of 1857", 1857, 1858, "uprising",
    "South Asia", "Northern and central India", 28.61, 77.21,
    "Sepoy mutiny and wider rebellion challenged East India Company rule. The British Crown took over India in 1858. Reprisals were severe.",
    "Fighting, sieges such as Delhi and Lucknow, and reprisal killings caused heavy Indian civilian and military deaths.",
    True, [(1757, "plassey", "Company territorial rule had grown from Bengal after Plassey.")],
    [],
    ["British parliamentary papers; Indian accounts; modern histories"])

add("us-civil-war", "United States Civil War", 1861, 1865, "war",
    "Americas", "United States", 38.9, -77.04,
    "Southern states seceded to preserve slavery. The Union fought to restore the United States and, from 1863, to end slavery. Industrial production, railroads, rifles, and later trench warfare around Petersburg marked the war. Emancipation and Union victory remade the country.",
    "About 750,000 soldiers died, a figure revised upward by modern research, plus civilian deaths. Enslaved people seized freedom amid the war.",
    True, [],
    [],
    ["Official Records; Emancipation Proclamation; contemporary newspapers"])

add("franco-prussian", "Franco-Prussian War", 1870, 1871, "war",
    "Europe", "France and German states", 48.85, 2.35,
    "Prussia and the German states defeated France. Napoleon III was captured at Sedan. The German Empire was proclaimed at Versailles. France lost Alsace-Lorraine. The Paris Commune followed.",
    "Battle deaths were moderate compared with later wars, but the siege of Paris and the Commune’s suppression killed civilians.",
    True, [],
    [(1914, "ww1", "Later outcome: French loss of Alsace-Lorraine and German unification formed part of the long background to 1914.")],
    ["Treaty of Frankfurt; military records"])

add("meiji", "Meiji Restoration and the Boshin War", 1868, 1869, "war",
    "East Asia", "Japan", 35.68, 139.76,
    "A civil war overthrew the Tokugawa shogunate. The new Meiji government abolished domains, built a conscript army, and later fought China and Russia.",
    "The Boshin War was relatively short. The political change remade Japan’s military.",
    True, [(1600, "sekigahara", "Tokugawa rule, founded after Sekigahara, ended in this war.")],
    [(1894, "sino-japanese-1894", "Later outcome: Meiji Japan later defeated Qing China in 1894–95."),
     (1904, "russo-japanese", "Later outcome: Japan later defeated Russia in 1904–05.")],
    ["Meiji-era records; Boshin War accounts"])

add("zulu-1879", "Anglo-Zulu War", 1879, 1879, "war",
    "Africa", "Zululand", -28.3, 31.4,
    "Britain invaded the Zulu kingdom. Zulu forces destroyed a British column at Isandlwana; Britain later won at Ulundi and broke Zulu independence.",
    "Isandlwana was a severe British defeat. The war ended Zulu sovereignty.",
    True, [],
    [],
    ["British military records; Zulu oral histories in later collections"])

add("adwa", "Battle of Adwa", 1896, 1896, "battle",
    "Africa", "Adwa, Ethiopia", 14.17, 38.9,
    "Ethiopian forces under Menelik II defeated an Italian invasion. Ethiopia kept its independence during the Scramble for Africa.",
    "Italian and Eritrean askari losses were heavy. The victory became a lasting symbol of African resistance to conquest.",
    True, [(1884, "berlin-conference", "The European partition of Africa formed the setting for Italy’s invasion.")],
    [(1935, "italy-ethiopia", "Later outcome: Fascist Italy invaded Ethiopia again in 1935.")],
    ["Ethiopian and Italian accounts"])

add("berlin-conference", "Berlin Conference and the partition of Africa", 1884, 1885, "treaty",
    "Africa", "Berlin", 52.52, 13.4,
    "European powers set rules for claiming African territory. The conference did not itself conquer Africa, but it accelerated partition. African states and societies were not represented.",
    "Subsequent conquest wars, forced labor, and colonial violence killed large numbers. The Congo Free State became a notorious case of atrocity.",
    True, [],
    [(1896, "adwa", "Later outcome: Ethiopia’s victory at Adwa was a rare check on this partition."),
     (1914, "ww1", "Later outcome: African colonies became theaters and recruiting grounds in the First World War.")],
    ["General Act of the Berlin Conference"])

add("sino-japanese-1894", "First Sino-Japanese War", 1894, 1895, "war",
    "East Asia", "Korea, Manchuria, and the Yellow Sea", 39.0, 125.7,
    "Japan defeated Qing China. The Treaty of Shimonoseki ceded Taiwan and recognized Korean independence from China, which in practice opened Korea to Japanese dominance.",
    "Naval and land defeats exposed Qing military weakness after the Self-Strengthening Movement.",
    True, [(1839, "opium-war", "A half-century of Qing military crisis preceded the defeat."),
           (1868, "meiji", "Meiji military reform made Japan’s victory possible.")],
    [(1904, "russo-japanese", "Later outcome: rivalry over Korea and Manchuria led to the Russo-Japanese War.")],
    ["Treaty of Shimonoseki"])

add("spanish-american", "Spanish–American War", 1898, 1898, "war",
    "Americas", "Cuba, Puerto Rico, Philippines, Guam", 23.13, -82.38,
    "The United States defeated Spain and took overseas colonies. Cuban independence was limited by later US intervention. Filipino forces that had fought Spain then fought the United States.",
    "Battle deaths were modest. Disease killed many US soldiers. The Philippine–American War that followed was longer and deadlier.",
    True, [],
    [(1899, "philippine-american", "Later outcome: war between the United States and the Philippine Republic followed.")],
    ["Treaty of Paris 1898"])

add("philippine-american", "Philippine–American War", 1899, 1902, "war",
    "Southeast Asia", "Philippines", 14.6, 120.98,
    "The United States fought the Philippine Republic and later irregular resistance. US forces used reconcentration and punitive campaigns. The war is often left out of short US narratives of 1898.",
    "Filipino civilian deaths from violence, hunger, and disease were very high. Estimates vary widely.",
    True, [(1898, "spanish-american", "US victory over Spain led directly to this war.")],
    [],
    ["US military records; Philippine accounts"])

add("boer-war", "South African War", 1899, 1902, "war",
    "Africa", "South Africa", -29.1, 26.2,
    "Britain fought the Boer republics. After conventional Boer defeats, a guerrilla war followed. Britain used blockhouses and concentration camps for Boer civilians. Black Africans were also interned and used as labor; their deaths in camps were long undercounted.",
    "Camp deaths among Boer civilians and Africans numbered in the tens of thousands.",
    True, [],
    [],
    ["British parliamentary papers; camp records"])

add("russo-japanese", "Russo-Japanese War", 1904, 1905, "war",
    "East Asia", "Manchuria, Korea, and Tsushima", 39.0, 123.0,
    "Japan defeated Russia on land and destroyed the Russian Baltic Fleet at Tsushima. The war showed that an Asian power could beat a European empire in modern war. Revolution shook Russia in 1905.",
    "Siege warfare at Port Arthur and the battle of Mukden were costly. Disease and wounds filled hospitals.",
    True, [(1894, "sino-japanese-1894", "Japan’s earlier victory over China set up rivalry with Russia."),
           (1868, "meiji", "Meiji reforms underlay Japan’s military power.")],
    [(1914, "ww1", "Later outcome: Russia’s defeat and internal crisis formed part of the pre-1914 European picture, though 1914 had many causes.")],
    ["Treaty of Portsmouth; military records"])

add("balkan-wars", "Balkan Wars", 1912, 1913, "war",
    "Europe", "Balkans", 41.3, 21.0,
    "Balkan states fought the Ottoman Empire, then one another. Ottoman Europe shrank to a small foothold. Borders and refugee crises left unresolved hatreds.",
    "Civilians were expelled and killed in ethnic violence that accompanied the campaigns.",
    True, [],
    [(1914, "ww1", "Later outcome: Balkan crises and the assassination at Sarajevo in 1914 grew out of this unsettled region.")],
    ["Carnegie Endowment report on the Balkan Wars; treaties of London and Bucharest"])

# --- World wars and after ---
add("ww1", "First World War", 1914, 1918, "war",
    "Global", "Europe, Middle East, Africa, Asia, and the oceans", 49.0, 2.5,
    "After the assassination of Archduke Franz Ferdinand, alliance commitments and mobilization plans turned a Balkan crisis into a world war. Germany, Austria-Hungary, and later the Ottoman Empire fought France, Russia, Britain, Serbia, Italy, Japan, and from 1917 the United States. Colonial troops fought on several fronts. The western front became a war of trenches, artillery, and attrition. Russia collapsed into revolution. Armistices in 1918 ended the fighting.",
    "About 9–10 million military dead and millions of civilian dead from war, blockade, and related collapse. The Armenian genocide in the Ottoman Empire killed about a million Armenians. The 1918 influenza pandemic, not caused by the war alone, added a vast further toll.",
    True, [(1870, "franco-prussian", "German unification and the loss of Alsace-Lorraine were part of the long European background."),
           (1912, "balkan-wars", "The Balkan Wars left the region unstable."),
           (1914, "sarajevo", "The Sarajevo assassination was the immediate trigger.")],
    [(1917, "russian-revolution", "Later outcome: the war brought down the Russian Empire."),
     (1919, "versailles", "Later outcome: the Treaty of Versailles and related settlements tried to remake the peace."),
     (1939, "ww2", "Later outcome: unfinished grievances, economic crisis, and new aggressions led to a second world war.")],
    ["Official military histories; Treaty of Versailles; contemporary records of the Armenian genocide"])

add("sarajevo", "Assassination at Sarajevo", 1914, 1914, "other",
    "Europe", "Sarajevo", 43.86, 18.41,
    "Gavrilo Princip assassinated Archduke Franz Ferdinand and Sophie. Austria-Hungary’s ultimatum to Serbia, backed by Germany, and Russian mobilization set the July Crisis in motion.",
    "The assassination killed two people. The war it triggered killed millions.",
    True, [(1912, "balkan-wars", "South Slav politics and Austro-Serbian rivalry had sharpened in the Balkan Wars.")],
    [(1914, "ww1", "Later outcome: within weeks Europe was at war.")],
    ["Habsburg and Serbian records; July Crisis documents"])

add("russian-revolution", "Russian Revolution and civil war", 1917, 1922, "uprising",
    "Europe", "Russia", 59.93, 30.32,
    "War strain brought down the tsar in February 1917. The Bolsheviks took power in October and left the world war at Brest-Litovsk. Civil war between Reds, Whites, national movements, and foreign intervention followed. The Soviet Union was formed in 1922.",
    "Civil war, famine, and terror killed millions. The exact toll is disputed and very large.",
    True, [(1914, "ww1", "The First World War broke the imperial state.")],
    [(1939, "molotov-ribbentrop", "Later outcome: Soviet security fears and German revisionism later met in the 1939 pact.")],
    ["Soviet and anti-Bolshevik records; Brest-Litovsk treaty"])

add("versailles", "Treaty of Versailles", 1919, 1919, "treaty",
    "Europe", "Versailles", 48.8, 2.13,
    "The treaty with Germany imposed territorial losses, disarmament, occupation, and reparations, and assigned war guilt. The League of Nations was created. Many Germans rejected the settlement. The US Senate refused to ratify it. Other treaties dealt with Austria, Hungary, Bulgaria, and the Ottoman Empire.",
    "The peace did not repair the human losses of 1914–18. Incomplete enforcement and economic crisis later undermined it.",
    True, [(1914, "ww1", "The treaty was written to settle the war.")],
    [(1939, "ww2", "Later outcome: Hitler used resentment of Versailles, among other tools, on the road to a new war. Versailles alone did not cause 1939.")],
    ["Text of the Treaty of Versailles"])

add("may-fourth", "May Fourth Movement", 1919, 1919, "other",
    "East Asia", "Beijing and Chinese cities", 39.9, 116.4,
    "Chinese students protested the Versailles decision to transfer German rights in Shandong to Japan. The movement widened into cultural and political change. It was not a battle, but it marked China’s place in the postwar order.",
    "The protest itself was political. Later civil war and Japanese invasion brought the violence.",
    False, [(1919, "versailles", "The Shandong decision at Versailles sparked the protests.")],
    [(1937, "marco-polo", "Later outcome: Japanese expansion in China led to full-scale war in 1937.")],
    ["Contemporary Chinese press; diplomatic records"])

add("irish-independence", "Irish War of Independence", 1919, 1921, "war",
    "Europe", "Ireland", 53.35, -6.26,
    "The Irish Republican Army fought British forces in a guerrilla war. The Anglo-Irish Treaty created the Irish Free State and left partition. Civil war followed.",
    "Assassinations, reprisals, and burnings killed civilians as well as fighters.",
    False, [],
    [],
    ["Anglo-Irish Treaty; contemporary records"])

add("mukden", "Mukden Incident", 1931, 1931, "campaign",
    "East Asia", "Mukden (Shenyang), Manchuria", 41.8, 123.43,
    "Japanese officers staged a railway explosion and used it to seize Manchuria. The puppet state of Manchukuo followed. The League of Nations condemned Japan, which left the League.",
    "The occupation began a longer war in China. Civilian suffering grew as Japanese control expanded.",
    True, [],
    [(1937, "marco-polo", "Later outcome: full-scale war between Japan and China began in 1937.")],
    ["Lytton Report; Japanese and Chinese records"])

add("italy-ethiopia", "Italian invasion of Ethiopia", 1935, 1936, "war",
    "Africa", "Ethiopia", 9.03, 38.74,
    "Fascist Italy invaded Ethiopia. Italian forces used poison gas. The League of Nations failed to stop the conquest. Haile Selassie appealed to the League in vain.",
    "Ethiopian soldiers and civilians were killed in battle, massacre, and gas attacks. Occupation resistance continued.",
    True, [(1896, "adwa", "Italy sought to reverse the defeat of 1896.")],
    [(1939, "ww2", "Later outcome: the League’s failure encouraged further aggression by revisionist powers.")],
    ["League of Nations records; Ethiopian and Italian accounts"])

add("spanish-civil-war", "Spanish Civil War", 1936, 1939, "war",
    "Europe", "Spain", 40.42, -3.7,
    "A military rising against the Republic became a civil war. Germany and Italy aided Franco; the Soviet Union and International Brigades aided the Republic. Guernica became a symbol of aerial bombing of civilians. Franco won in 1939.",
    "Hundreds of thousands died in battle, bombing, and political killings on both sides.",
    True, [],
    [(1939, "ww2", "Later outcome: the war tested weapons and alliances used soon afterward in the world war. Franco’s Spain stayed out of the world war as a belligerent.")],
    ["Contemporary reports; military records"])

add("marco-polo", "Marco Polo Bridge Incident and war in China", 1937, 1945, "war",
    "East Asia", "Near Beijing, then all of China", 39.85, 116.24,
    "A clash near Beijing widened into full-scale war between Japan and China. Japanese forces took Nanjing and committed mass murder and rape there. Chinese Nationalist and Communist forces both fought Japan, while remaining rivals. The war merged into the Second World War.",
    "Chinese deaths, military and civilian, are estimated in the millions, often 15–20 million or more. The Nanjing Massacre killed a very large number of civilians and prisoners; scholarly estimates vary but are in the hundreds of thousands.",
    True, [(1931, "mukden", "The seizure of Manchuria was a prior step in Japanese expansion.")],
    [(1941, "pearl-harbor", "Later outcome: Japan’s wider war in Asia joined the Pacific war after Pearl Harbor.")],
    ["Chinese and Japanese records; International Military Tribunal for the Far East"])

add("munich", "Munich Agreement", 1938, 1938, "treaty",
    "Europe", "Munich", 48.14, 11.58,
    "Britain and France agreed that Nazi Germany could annex the Sudetenland of Czechoslovakia, without Czechoslovakia at the table. The agreement bought time and is the usual example of appeasement. Germany occupied the rest of Czech lands in March 1939.",
    "The agreement did not prevent war. Czechoslovak sovereignty was destroyed within months.",
    True, [(1919, "versailles", "Revision of the post-1918 borders was one German demand.")],
    [(1939, "ww2", "Later outcome: after Prague, Britain and France guaranteed Poland. War followed in September 1939.")],
    ["Text of the Munich Agreement"])

add("molotov-ribbentrop", "Molotov–Ribbentrop Pact", 1939, 1939, "alliance",
    "Europe", "Moscow", 55.75, 37.62,
    "Nazi Germany and the Soviet Union signed a non-aggression pact with secret protocols dividing Eastern Europe into spheres. The pact cleared the way for Germany to invade Poland without a two-front war at the start.",
    "The pact enabled invasions of Poland and the Baltic states. It lasted until Germany invaded the Soviet Union in 1941.",
    True, [(1917, "russian-revolution", "Soviet leaders sought time and territory after two decades of insecurity.")],
    [(1939, "ww2", "Later outcome: Germany invaded Poland on 1 September 1939; the Soviet Union invaded from the east on 17 September.")],
    ["Text of the pact and secret protocol"])

add("ww2", "Second World War", 1939, 1945, "war",
    "Global", "Europe, Asia, Africa, the Pacific, and the oceans", 52.23, 21.01,
    "Germany invaded Poland on 1 September 1939. The war grew to include almost every great power. Germany conquered much of Europe, then invaded the Soviet Union in 1941. Japan attacked Pearl Harbor and European colonies in Asia. The Holocaust murdered six million Jews, alongside Roma, disabled people, Soviet prisoners, Poles, and others. Allied victory came in Europe in May 1945 and in Asia in August–September 1945 after atomic bombs on Hiroshima and Nagasaki and Soviet entry against Japan.",
    "Total deaths are commonly estimated around 70–85 million, most of them civilians. The war included genocide, famine, strategic bombing, and occupation terror.",
    True, [(1919, "versailles", "The post-1918 settlement was unstable, though it was not the only cause."),
           (1931, "mukden", "War in Asia began years before 1939."),
           (1938, "munich", "Appeasement failed to stop German expansion."),
           (1939, "molotov-ribbentrop", "The Nazi-Soviet pact preceded the invasion of Poland.")],
    [(1945, "hiroshima", "Later outcome: atomic bombing of Hiroshima and Nagasaki helped end the war and opened the nuclear age."),
     (1945, "un-founded", "Later outcome: the United Nations was founded to try to prevent another such war."),
     (1947, "india-partition", "Later outcome: the war accelerated the end of European colonial empires.")],
    ["Nuremberg and Tokyo trial records; official histories; Holocaust documentation"])

add("pearl-harbor", "Attack on Pearl Harbor", 1941, 1941, "battle",
    "Americas", "Pearl Harbor, Hawaiʻi", 21.36, -157.95,
    "Japan attacked the US Pacific Fleet and, the same day, struck British, Dutch, and American positions across the Pacific and Southeast Asia. The United States entered the world war.",
    "About 2,400 Americans were killed at Pearl Harbor. The wider Pacific war killed millions.",
    True, [(1937, "marco-polo", "Japan’s war in China and US embargoes formed part of the background.")],
    [(1945, "hiroshima", "Later outcome: the Pacific war ended after atomic bombing and Soviet entry against Japan.")],
    ["US and Japanese military records"])

add("stalingrad", "Battle of Stalingrad", 1942, 1943, "battle",
    "Europe", "Stalingrad (Volgograd)", 48.71, 44.51,
    "Soviet forces encircled and destroyed the German Sixth Army. The battle is widely treated as a turning point on the eastern front, where most German army deaths occurred.",
    "Combined military and civilian deaths at Stalingrad are estimated near two million. The city was ruined.",
    True, [(1939, "ww2", "Stalingrad was part of the German-Soviet war that began in 1941.")],
    [],
    ["Soviet and German military records"])

add("hiroshima", "Atomic bombing of Hiroshima and Nagasaki", 1945, 1945, "battle",
    "East Asia", "Hiroshima and Nagasaki", 34.39, 132.45,
    "The United States dropped atomic bombs on Hiroshima on 6 August and Nagasaki on 9 August 1945. Japan announced surrender on 15 August. Historians still debate how the bombs, the Soviet declaration of war, and Japan’s internal politics combined to end the war.",
    "About 110,000–210,000 people died by the end of 1945 from the two bombs, most of them civilians, with later deaths from injury and radiation. The bombings remain a moral and strategic argument, not a closed technical lesson.",
    True, [(1939, "ww2", "The bombs were used in the last days of the Pacific war.")],
    [(1949, "soviet-bomb", "Later outcome: the Soviet Union tested an atomic bomb in 1949, opening a nuclear arms race."),
     (1962, "cuban-missile", "Later outcome: nuclear weapons later brought the superpowers to the Cuban Missile Crisis.")],
    ["US Strategic Bombing Survey; Japanese survivor records; diplomatic records of August 1945"])

add("un-founded", "United Nations founded", 1945, 1945, "treaty",
    "Global", "San Francisco", 37.77, -122.42,
    "Fifty states signed the UN Charter. The organization was meant to prevent another world war through collective security, law, and cooperation. The Security Council veto left enforcement dependent on great-power agreement.",
    "The UN did not end war. It created a forum, peacekeeping, and a legal language of aggression and self-defense.",
    True, [(1939, "ww2", "The Charter was written in the shadow of the world war.")],
    [],
    ["Charter of the United Nations"])

add("india-partition", "Independence and partition of India", 1947, 1947, "empire",
    "South Asia", "India and Pakistan", 28.61, 77.21,
    "British India became independent India and Pakistan. Partition displaced millions and unleashed mass communal violence. Kashmir became a lasting dispute and war.",
    "Deaths during partition are estimated from several hundred thousand to around a million or more. Refugee numbers reached 10–15 million.",
    True, [(1939, "ww2", "The war weakened Britain’s ability and will to hold India.")],
    [(1971, "bangladesh", "Later outcome: East Pakistan became Bangladesh after war in 1971.")],
    ["Indian Independence Act; contemporary records of partition violence"])

add("israel-1948", "1948 Arab–Israeli War", 1948, 1949, "war",
    "Middle East", "Palestine / Israel", 31.78, 35.23,
    "After the UN partition plan and the end of the British Mandate, Israel declared independence. Neighboring Arab states intervened. Israel survived and expanded beyond the partition lines. Hundreds of thousands of Palestinians fled or were expelled. Armistice lines of 1949 did not become a final peace.",
    "Military and civilian deaths on all sides numbered in the thousands. Palestinian displacement became a lasting refugee crisis.",
    True, [],
    [(1967, "six-day", "Later outcome: the unresolved conflict led to further wars, including 1967.")],
    ["UN partition resolution; armistice agreements; Israeli, Palestinian, and Arab state records"])

add("korea", "Korean War", 1950, 1953, "war",
    "East Asia", "Korea", 38.0, 127.0,
    "North Korea invaded South Korea. A UN force led by the United States intervened; China entered after UN forces approached the Yalu. The war ended in an armistice near the original dividing line, not a peace treaty.",
    "Several million people died, a large share of them Korean civilians. Cities were destroyed by bombing and ground war.",
    True, [],
    [],
    ["Armistice agreement; UN and national military records"])

add("dien-bien-phu", "Battle of Dien Bien Phu", 1954, 1954, "battle",
    "Southeast Asia", "Dien Bien Phu, Vietnam", 21.39, 103.02,
    "Viet Minh forces defeated the French garrison. France withdrew from Indochina. Vietnam was partitioned at the 17th parallel, setting the stage for later war.",
    "The siege was costly for both sides. Civilian suffering in the wider Indochina war was already severe.",
    True, [],
    [(1955, "vietnam-war", "Later outcome: partition and failed elections led toward the Vietnam War.")],
    ["Geneva Accords 1954; French and Vietnamese records"])

add("vietnam-war", "Vietnam War", 1955, 1975, "war",
    "Southeast Asia", "Vietnam, Laos, and Cambodia", 16.0, 108.0,
    "After partition, communist forces in the south, backed by North Vietnam, fought the US-backed Republic of Vietnam. The United States committed large ground forces from 1965. Bombing extended into Laos and Cambodia. US forces withdrew; Saigon fell in 1975.",
    "Vietnamese military and civilian deaths are estimated in the millions. US deaths were about 58,000. Bombing, massacres, and displacement marked the war. Cambodia’s later catastrophe had several causes, including war spillover.",
    True, [(1954, "dien-bien-phu", "French defeat and partition opened the next war.")],
    [],
    ["Pentagon Papers; Vietnamese records; Paris Peace Accords"])

add("cuban-missile", "Cuban Missile Crisis", 1962, 1962, "other",
    "Americas", "Cuba and the Caribbean", 21.5, -77.8,
    "The Soviet Union placed nuclear missiles in Cuba. The United States imposed a naval quarantine. After thirteen days the missiles were withdrawn; the United States later removed missiles from Turkey. The crisis is the closest the Cold War came to nuclear war.",
    "No battle was fought. The risk was civilizational.",
    True, [(1945, "hiroshima", "Nuclear weapons made a superpower clash an existential danger."),
           (1949, "soviet-bomb", "A Soviet bomb had ended the US monopoly.")],
    [],
    ["Kennedy and Khrushchev correspondence; ExComm records"])

add("soviet-bomb", "First Soviet atomic test", 1949, 1949, "technology",
    "Europe", "Semipalatinsk, Kazakhstan", 50.07, 78.43,
    "The Soviet Union tested an atomic bomb, ending the brief US nuclear monopoly. An arms race in fission and later fusion weapons followed.",
    "The test itself was not a battle. Later tests harmed downwind communities. Nuclear deterrence rested on the threat of mass civilian death.",
    True, [(1945, "hiroshima", "The US bombings and monopoly spurred the Soviet program.")],
    [(1962, "cuban-missile", "Later outcome: nuclear arsenals made the 1962 crisis possible.")],
    ["Soviet and US intelligence records released later"])

add("six-day", "Six-Day War", 1967, 1967, "war",
    "Middle East", "Israel, Egypt, Jordan, and Syria", 31.5, 34.8,
    "Israel struck Egyptian, Jordanian, and Syrian forces and took the Sinai, Gaza, the West Bank, East Jerusalem, and the Golan Heights. Occupation of Palestinian territories became a lasting political fact.",
    "Military deaths numbered in the thousands. A new wave of Palestinian displacement followed.",
    True, [(1948, "israel-1948", "The 1948 war and unresolved borders formed the background.")],
    [(1973, "yom-kippur", "Later outcome: Egypt and Syria attacked in 1973 to reverse the 1967 result.")],
    ["UN records; national military histories"])

add("yom-kippur", "Yom Kippur / October War", 1973, 1973, "war",
    "Middle East", "Sinai and the Golan Heights", 30.5, 33.0,
    "Egypt and Syria attacked Israeli-held territory. After early Arab gains, Israel counterattacked. An oil embargo followed. Later diplomacy led to the Camp David Accords between Egypt and Israel.",
    "Military deaths numbered in the thousands.",
    True, [(1967, "six-day", "The 1967 conquests were the immediate object of the attack.")],
    [],
    ["UN ceasefire resolutions; Camp David Accords later"])

add("bangladesh", "Bangladesh Liberation War", 1971, 1971, "war",
    "South Asia", "East Pakistan / Bangladesh", 23.81, 90.41,
    "After a Pakistani military crackdown in East Pakistan, a liberation war followed. India intervened. Bangladesh became independent. The war included mass killings of civilians.",
    "Death toll estimates vary widely, from hundreds of thousands upward. Millions fled to India.",
    True, [(1947, "india-partition", "Partition created Pakistan as two wings separated by India.")],
    [],
    ["Contemporary reports; Indian, Pakistani, and Bangladeshi records"])

add("soviet-afghanistan", "Soviet–Afghan War", 1979, 1989, "war",
    "Central Asia", "Afghanistan", 34.53, 69.17,
    "The Soviet Union intervened to support a communist government. Afghan mujahideen, aided by the United States, Pakistan, Saudi Arabia, and others, fought a long guerrilla war. Soviet forces withdrew in 1989. Civil war continued.",
    "About a million Afghans died. Millions became refugees. The war weakened the Soviet state.",
    True, [],
    [(2001, "afghanistan-2001", "Later outcome: after further civil war and Taliban rule, a US-led war began in 2001.")],
    ["Soviet and Afghan records; UN refugee figures"])

add("iran-iraq", "Iran–Iraq War", 1980, 1988, "war",
    "Middle East", "Iran and Iraq", 30.5, 48.0,
    "Iraq invaded Iran. The war became a long attritional struggle with trench fighting, missile attacks on cities, and Iraqi chemical weapons. It ended without a clear victor.",
    "Deaths are estimated from several hundred thousand to around a million. Chemical attacks killed soldiers and civilians, including at Halabja in 1988.",
    True, [],
    [(1990, "gulf-war", "Later outcome: Iraq’s debts and ambitions after the war formed part of the background to the invasion of Kuwait.")],
    ["UN reports on chemical weapons; national records"])

add("falklands", "Falklands / Malvinas War", 1982, 1982, "war",
    "Americas", "Falkland Islands / Islas Malvinas", -51.7, -59.0,
    "Argentina occupied the islands. Britain retook them after a short naval and land campaign. The war was fought over sovereignty of a small population and over the legitimacy of military governments.",
    "About 900 people were killed, mostly military.",
    False, [],
    [],
    ["British and Argentine military records"])

add("gulf-war", "Gulf War", 1990, 1991, "war",
    "Middle East", "Kuwait and Iraq", 29.38, 47.99,
    "Iraq invaded Kuwait. A US-led coalition expelled Iraqi forces. The war showed precision air power and a broad coalition. Saddam Hussein remained in power. Uprisings in Iraq were crushed.",
    "Iraqi military deaths were high. Coalition deaths were relatively low. Kuwaiti civilians suffered occupation. Sanctions afterward harmed Iraqi civilians.",
    True, [(1980, "iran-iraq", "Iraq emerged from the Iran-Iraq War indebted and militarized.")],
    [(2003, "iraq-2003", "Later outcome: unresolved conflict with Iraq led to the 2003 invasion.")],
    ["UN Security Council resolutions; coalition military records"])

add("ussr-end", "Dissolution of the Soviet Union", 1991, 1991, "empire",
    "Europe", "Soviet Union", 55.75, 37.62,
    "The Soviet Union dissolved into independent republics. The Cold War’s bipolar military order ended. Nuclear weapons remained in several successor states before being consolidated in Russia. New wars followed in the Caucasus, Moldova, and later Ukraine.",
    "The dissolution itself was largely political. Subsequent wars killed many.",
    True, [],
    [(1994, "chechnya", "Later outcome: war in Chechnya began in 1994."),
     (2022, "ukraine-2022", "Later outcome: Russia’s full-scale invasion of Ukraine in 2022 grew from a longer post-Soviet conflict.")],
    ["Alma-Ata Protocol; contemporary records"])

add("yugoslavia", "Yugoslav wars", 1991, 2001, "war",
    "Europe", "Former Yugoslavia", 43.86, 18.41,
    "Yugoslavia broke apart in wars involving Slovenia, Croatia, Bosnia, and later Kosovo. Siege warfare, ethnic cleansing, and the Srebrenica genocide marked the Bosnian war. NATO intervened in Bosnia and later Kosovo.",
    "About 130,000–140,000 people died in the 1990s wars. Srebrenica’s massacre killed about 8,000 Bosniak men and boys.",
    True, [],
    [],
    ["ICTY judgments; UN records"])

add("rwanda", "Rwandan genocide", 1994, 1994, "other",
    "Africa", "Rwanda", -1.94, 29.87,
    "Extremist Hutu forces murdered about 800,000 Tutsi and moderate Hutu in about 100 days. The UN peacekeeping force was not given a mandate or troops to stop it. The RPF ended the genocide by military victory. The aftermath included war in Zaire/Congo.",
    "About 800,000 people were murdered, most of them civilians, often by neighbors with machetes as well as by organized militias.",
    True, [],
    [(1996, "congo-wars", "Later outcome: refugee flows and armed groups spilled into eastern Congo.")],
    ["ICTR judgments; UN reports"])

add("chechnya", "Chechen wars", 1994, 2009, "war",
    "Europe", "Chechnya", 43.32, 45.7,
    "Russia fought two wars to prevent Chechen secession. Grozny was destroyed. The conflicts mixed separatism, jihadist networks, and Russian state violence.",
    "Tens of thousands of civilians and fighters died. Grozny’s civilian population suffered bombardment.",
    True, [(1991, "ussr-end", "The Soviet collapse opened the secession crisis.")],
    [],
    ["Human rights reports; Russian military records"])

add("congo-wars", "Congo wars", 1996, 2003, "war",
    "Africa", "Democratic Republic of the Congo", -4.32, 15.31,
    "After the Rwandan genocide and the fall of Mobutu, regional wars drew in many African states and armed groups. Fighting continued after formal peace deals. Resource extraction and sexual violence marked the wars.",
    "Excess deaths, mostly from disease and hunger caused by war, are estimated in the millions. Counts are uncertain.",
    True, [(1994, "rwanda", "The genocide and its aftermath destabilized the Great Lakes region.")],
    [],
    ["UN and IRC mortality studies; peace agreements"])

add("afghanistan-2001", "War in Afghanistan begins", 2001, 2021, "war",
    "Central Asia", "Afghanistan", 34.53, 69.17,
    "After the 11 September attacks, a US-led coalition overthrew the Taliban for sheltering al-Qaeda. A long insurgency followed. NATO forces withdrew in 2021 and the Taliban returned to power.",
    "Tens of thousands of Afghan civilians and combatants died over twenty years. The war also killed coalition troops and aid workers.",
    True, [(1979, "soviet-afghanistan", "Earlier foreign intervention and civil war had already shattered the Afghan state.")],
    [],
    ["UN casualty reports; national military records"])

add("iraq-2003", "Iraq War", 2003, 2011, "war",
    "Middle East", "Iraq", 33.31, 44.37,
    "A US-led coalition invaded Iraq, citing weapons of mass destruction that were not found, and overthrew Saddam Hussein. Occupation, insurgency, and sectarian civil war followed. US combat forces left in 2011.",
    "Iraqi civilian deaths are estimated in the hundreds of thousands, depending on method. Coalition deaths numbered in the thousands.",
    True, [(1990, "gulf-war", "The 1991 war and later sanctions left an unresolved conflict.")],
    [(2014, "isis", "Later outcome: state collapse and regional war helped the rise of ISIS.")],
    ["Iraq Survey Group; UN and NGO casualty studies"])

add("isis", "Rise of ISIS and war in Iraq and Syria", 2011, 2019, "war",
    "Middle East", "Syria and Iraq", 36.2, 37.16,
    "Syria’s civil war began in 2011 after protests were met with force. ISIS seized territory in Iraq and Syria, proclaimed a caliphate, and committed mass atrocities, including against Yazidis. A coalition and local forces retook the territory by 2019. The Syrian war continued.",
    "The Syrian war killed hundreds of thousands. ISIS atrocities included genocide findings regarding Yazidis. Displacement reached millions.",
    True, [(2003, "iraq-2003", "The Iraq war and occupation formed part of the regional setting.")],
    [],
    ["UN reports; national military records"])

add("crimea-2014", "Annexation of Crimea and war in Donbas", 2014, 2021, "war",
    "Europe", "Crimea and eastern Ukraine", 44.95, 34.1,
    "After Ukraine’s Maidan revolution, Russia seized Crimea and backed separatists in Donbas. A limited war continued for years. The Minsk agreements did not produce a lasting peace.",
    "About 14,000 people were killed in Donbas before 2022.",
    True, [(1991, "ussr-end", "Post-Soviet borders and Russian claims remained unsettled.")],
    [(2022, "ukraine-2022", "Later outcome: Russia launched a full-scale invasion of Ukraine in February 2022.")],
    ["UN General Assembly resolutions; OSCE reports"])

add("ukraine-2022", "Russia’s full-scale invasion of Ukraine", 2022, 2026, "war",
    "Europe", "Ukraine", 50.45, 30.52,
    "Russia invaded Ukraine from several directions in February 2022, seeking to overthrow the government and seize territory. Ukraine resisted. The war became a large conventional conflict with drones, artillery, and attacks on cities and energy systems. Fighting continued into 2026.",
    "Tens of thousands of soldiers and many civilians have been killed. Millions of Ukrainians were displaced. Exact current totals change and should be checked against current UN figures.",
    True, [(2014, "crimea-2014", "The 2014 seizure of Crimea and war in Donbas preceded the full invasion.")],
    [],
    ["UN human rights monitoring; national statements; ongoing reporting"])

# Additional global coverage
add("songhai", "Songhai Empire at its height", 1464, 1591, "empire",
    "Africa", "Gao and the Niger bend", 16.27, -0.04,
    "Songhai under Sunni Ali and Askia Muhammad controlled the Niger bend and Saharan trade. Moroccan invasion with firearms broke the empire at Tondibi in 1591.",
    "Imperial wars and later Moroccan campaigns disrupted Sahelian cities and trade.",
    False, [],
    [(1591, "tondibi", "Later outcome: Moroccan forces defeated Songhai at Tondibi.")],
    ["Tarikh al-Sudan; Leo Africanus"])

add("tondibi", "Battle of Tondibi", 1591, 1591, "battle",
    "Africa", "Tondibi, near Gao", 16.4, -0.2,
    "A Moroccan army with firearms defeated Songhai. The empire fragmented. Trans-Saharan politics shifted.",
    "The battle opened a period of disorder on the Niger bend.",
    False, [(1464, "songhai", "Songhai had been the leading Sahelian power.")],
    [],
    ["Tarikh al-Sudan"])

add("anglo-powhatan", "Anglo-Powhatan wars", 1610, 1646, "war",
    "Americas", "Tidewater Virginia", 37.2, -76.7,
    "English colonists and the Powhatan paramount chiefdom fought intermittent wars. English settlement expanded. Native political independence in the region was broken.",
    "War, massacre, and disease reduced Powhatan populations. English colonists also died in large numbers, especially in 1622.",
    False, [],
    [],
    ["English colonial records; later ethnohistorical studies"])

add("pueblo-revolt", "Pueblo Revolt", 1680, 1680, "uprising",
    "Americas", "New Mexico", 35.88, -106.3,
    "Pueblo communities united to expel Spanish colonists from New Mexico for twelve years. Spain reconquered the province in the 1690s.",
    "The revolt killed hundreds of colonists and priests. Reconquest brought further violence.",
    True, [],
    [],
    ["Spanish colonial records; Pueblo oral histories"])

add("maratha", "Rise of the Maratha polity", 1674, 1680, "empire",
    "South Asia", "Western Deccan", 18.52, 73.86,
    "Shivaji crowned himself and built a Maratha state that challenged Mughal power through forts, cavalry, and revenue control. Later Maratha confederacies became the leading Indian military power before British expansion.",
    "Deccan wars between Mughals, Marathas, and sultanates lasted decades and burdened rural populations.",
    False, [],
    [(1761, "panipat-1761", "Later outcome: Ahmad Shah Durrani defeated a Maratha army at Panipat in 1761.")],
    ["Maratha bakhars; Mughal chronicles"])

add("panipat-1761", "Third Battle of Panipat", 1761, 1761, "battle",
    "South Asia", "Panipat, India", 29.39, 76.97,
    "Ahmad Shah Durrani defeated the Maratha confederacy. The battle checked Maratha expansion northward and left Indian polities divided on the eve of deeper British intervention.",
    "Maratha losses were very heavy. Afghan forces also suffered and soon withdrew.",
    True, [(1674, "maratha", "Maratha power had grown for nearly a century.")],
    [(1757, "plassey", "Earlier outcome: the East India Company had already taken power in Bengal in 1757.")],
    ["Persian and Maratha accounts"])

add("qing-taiwan", "Qing conquest of Taiwan", 1683, 1683, "campaign",
    "East Asia", "Taiwan", 23.0, 120.2,
    "Qing forces defeated the Zheng regime on Taiwan. The island was brought under Qing administration.",
    "The campaign closed the last major Ming loyalist base.",
    False, [(1644, "qing-ming", "Taiwan had remained outside Qing control after the mainland conquest.")],
    [],
    ["Qing records"])

add("tupac-amaru", "Rebellion of Túpac Amaru II", 1780, 1782, "uprising",
    "Americas", "Andes, Peru", -13.53, -71.97,
    "José Gabriel Condorcanqui, taking the name Túpac Amaru II, led a large Andean uprising against Spanish colonial rule. The revolt was crushed with exemplary executions.",
    "Tens of thousands died in the rising and its suppression.",
    True, [],
    [],
    ["Spanish colonial records; later Andean histories"])

add("musket-wars", "Musket Wars in New Zealand", 1807, 1840, "war",
    "Oceania", "New Zealand", -38.0, 176.0,
    "Māori iwi fought a series of wars after muskets entered local politics. Population loss and displacement were severe. The wars form part of the background to later treaties and the New Zealand Wars.",
    "Deaths are estimated in the tens of thousands, a large share of the Māori population.",
    True, [],
    [(1845, "nz-wars", "Later outcome: wars between Māori and the Crown followed in the 1840s–1870s.")],
    ["Māori oral histories; missionary and colonial records"])

add("nz-wars", "New Zealand Wars", 1845, 1872, "war",
    "Oceania", "New Zealand", -38.7, 176.1,
    "Māori and British Crown forces fought over sovereignty, land, and the meaning of the Treaty of Waitangi. Confiscation of land followed many campaigns.",
    "Several thousand people died. Land loss had longer effects than the battle deaths.",
    True, [(1807, "musket-wars", "Earlier musket wars had already changed Māori military politics.")],
    [],
    ["Treaty of Waitangi; colonial military records; Waitangi Tribunal reports"])

add("mahdist", "Mahdist War in Sudan", 1881, 1899, "war",
    "Africa", "Sudan", 15.5, 32.56,
    "Muhammad Ahmad proclaimed himself the Mahdi and overthrew Egyptian-Ottoman rule, taking Khartoum in 1885. An Anglo-Egyptian army under Kitchener reconquered Sudan, winning at Omdurman in 1898 with machine guns against Mahdist charges.",
    "The wars killed large numbers. Omdurman showed the lethality of industrial firepower against massed attack.",
    True, [],
    [],
    ["British military records; Sudanese accounts"])

add("mexican-revolution", "Mexican Revolution", 1910, 1920, "war",
    "Americas", "Mexico", 19.43, -99.13,
    "A revolt against Porfirio Díaz became a decade of civil war among revolutionary factions. The 1917 constitution promised land and labor reform. The war remade the Mexican state.",
    "Deaths are estimated around one to two million, including civilians.",
    True, [],
    [],
    ["1917 Constitution; revolutionary records"])

add("armenian-genocide", "Armenian genocide", 1915, 1916, "other",
    "Middle East", "Ottoman Empire", 39.0, 41.0,
    "The Ottoman government deported and murdered Armenians during the First World War. Assyrians and Greeks also suffered mass violence. Recognition of the events as genocide is the position of many historians and states; Turkey disputes that designation.",
    "About one million Armenians died. Survivors were scattered.",
    True, [(1914, "ww1", "The genocide took place during the world war.")],
    [],
    ["Contemporary diplomatic reports; survivor testimony; later historical studies"])

add("nanjing", "Nanjing Massacre", 1937, 1938, "other",
    "East Asia", "Nanjing, China", 32.06, 118.8,
    "After taking Nanjing, Japanese forces murdered civilians and prisoners of war and committed mass rape. The International Military Tribunal for the Far East treated the atrocities as proven. Death-toll estimates vary; a common scholarly range is in the hundreds of thousands over several weeks.",
    "Civilians and disarmed soldiers were the victims. The massacre is one of the best-documented atrocities of the war in China.",
    True, [(1937, "marco-polo", "Nanjing fell during the first months of full-scale war.")],
    [],
    ["IMTFE judgment; contemporaneous foreign witnesses; Chinese records"])

add("holocaust", "The Holocaust", 1941, 1945, "other",
    "Europe", "German-occupied Europe", 50.03, 19.2,
    "Nazi Germany and collaborators murdered six million Jews in ghettos, shooting pits, and extermination camps. The genocide was planned, industrial, and continental. Other groups, including Roma and Sinti, disabled people, Soviet prisoners, and Poles, were also murdered in large numbers.",
    "Six million Jewish victims is the standard scholarly figure. The Holocaust is central to any honest history of the Second World War.",
    True, [(1939, "ww2", "The genocide unfolded under cover of the world war.")],
    [(1945, "un-founded", "Later outcome: postwar law, including the Genocide Convention, was written in response to these crimes.")],
    ["Nuremberg records; camp documentation; survivor testimony"])

add("cuban-revolution", "Cuban Revolution", 1953, 1959, "uprising",
    "Americas", "Cuba", 21.5, -77.8,
    "Fidel Castro’s movement overthrew Fulgencio Batista. The new government aligned with the Soviet Union, leading toward the Bay of Pigs and the Missile Crisis.",
    "The revolutionary war’s death toll was modest compared with later Cold War crises it helped produce.",
    False, [],
    [(1962, "cuban-missile", "Later outcome: Cuba became the site of the 1962 missile crisis.")],
    ["Cuban and US records"])

add("algerian-war", "Algerian War of Independence", 1954, 1962, "war",
    "Africa", "Algeria", 36.75, 3.06,
    "The FLN fought France for independence. The war included guerrilla attacks, torture, and French counterinsurgency. Algeria became independent in 1962. The war split French politics and ended the Fourth Republic.",
    "Algerian deaths, civilian and military, numbered in the hundreds of thousands. French and pied-noir deaths were also substantial.",
    True, [],
    [],
    ["Évian Accords; French and Algerian records"])

add("iran-1979", "Iranian Revolution", 1979, 1979, "uprising",
    "Middle East", "Iran", 35.69, 51.39,
    "A revolutionary coalition overthrew the Shah. An Islamic Republic followed. The revolution remade Middle Eastern politics and was soon followed by the Iran-Iraq War and the US embassy hostage crisis.",
    "Revolutionary violence and later war killed many. The revolution itself was primarily a political upheaval.",
    False, [],
    [(1980, "iran-iraq", "Later outcome: Iraq invaded Iran in 1980.")],
    ["Contemporary records"])

add("gulf-tanker", "Tanker War and late Cold War Gulf crises", 1984, 1988, "war",
    "Middle East", "Persian Gulf", 26.5, 52.0,
    "During the Iran-Iraq War, both sides attacked shipping. The United States and other navies intervened to protect tankers. The episode showed how a regional war could threaten global energy routes.",
    "Merchant sailors were killed. The USS Vincennes shot down an Iranian civilian airliner in 1988, killing 290 people.",
    False, [(1980, "iran-iraq", "The Tanker War was an extension of the Iran-Iraq War.")],
    [],
    ["Naval records; ICAO report on Iran Air 655"])

add("first-intifada", "First Intifada", 1987, 1993, "uprising",
    "Middle East", "West Bank and Gaza", 31.9, 35.2,
    "A Palestinian uprising against Israeli occupation began in 1987. It mixed protest, strikes, and violence. The Oslo Accords of 1993 followed, without producing a final settlement.",
    "Hundreds of Palestinians and dozens of Israelis were killed. The political effects outlasted the casualty count.",
    False, [(1967, "six-day", "The occupation after 1967 was the setting of the uprising.")],
    [],
    ["Contemporary reports; Oslo Accords"])

add("gaza-2023", "Israel–Hamas war", 2023, 2026, "war",
    "Middle East", "Gaza, Israel, and the wider region", 31.5, 34.47,
    "On 7 October 2023 Hamas and other armed groups attacked Israel, killing about 1,200 people and taking hostages. Israel’s subsequent war in Gaza killed tens of thousands of Palestinians, most of them civilians according to Gaza health authorities and UN assessments, and destroyed much of the territory. Fighting and related violence spread to Lebanon, the Red Sea, and Iran-Israel exchanges. The war continued to shape the region into 2026.",
    "Israeli deaths on 7 October and afterward, and Palestinian deaths in Gaza, are documented by official and UN sources. Casualty figures should be checked against current reporting; they are large and politically contested in presentation, not in the fact of mass civilian harm.",
    True, [(1948, "israel-1948", "The war sits inside the longer Israeli-Palestinian conflict.")],
    [],
    ["UN OCHA reports; Israeli official figures; ongoing reporting"])

add("sahel-jhad", "Sahel insurgencies", 2012, 2026, "war",
    "Africa", "Mali, Burkina Faso, Niger, and neighbors", 16.0, -3.0,
    "After the Libyan war and a Tuareg rebellion, jihadist insurgencies spread across the central Sahel. Coups, French and later other foreign deployments, and Russian-linked forces followed. Civilians faced attacks from insurgents and abuses by state forces.",
    "Thousands of civilians have been killed. Displacement is large. Figures change yearly.",
    False, [],
    [],
    ["UN and ACLED reporting"])

add("libya-2011", "Libyan civil war and NATO intervention", 2011, 2011, "war",
    "Africa", "Libya", 32.89, 13.19,
    "An uprising against Muammar Gaddafi became a civil war. NATO intervened under a UN mandate to protect civilians. Gaddafi was killed. Libya then fragmented among armed groups.",
    "Thousands died in 2011. Later fragmentation produced further war and a migration crisis.",
    False, [],
    [(2012, "sahel-jhad", "Later outcome: weapons and fighters from Libya fed instability in the Sahel.")],
    ["UN Security Council resolutions; contemporary reporting"])

add("hong-kong", "not used", 0, 0, "other", "East Asia", "", 0, 0, "", "", False, [], [], [])

# drop placeholder
E = [e for e in E if e["id"] != "hong-kong"]

# Validate links
ids = {e["id"] for e in E}
missing = []
for e in E:
    for link in e["causes"] + e["foreshadows"]:
        if link["id"] not in ids:
            missing.append((e["id"], link["id"]))
if missing:
    raise SystemExit("Missing linked ids: " + str(missing))

# Check year of linked events roughly matches
for e in E:
    byid = {x["id"]: x for x in E}
    for link in e["foreshadows"]:
        tgt = byid[link["id"]]
        if not (tgt["start"] <= link["year"] <= tgt["end"] or abs(tgt["start"] - link["year"]) <= 2):
            # allow the link year to be the later event's start
            if link["year"] != tgt["start"]:
                print("warn foreshadow year", e["id"], "->", link)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(E, f, ensure_ascii=False, indent=2)
print("wrote", len(E), "events to", OUT)
