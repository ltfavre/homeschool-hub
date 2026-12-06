"""Grade 7 Social Studies · Unit 3: Ancient Greece and Rome — Greek geography and city-states, Athenian democracy,
Sparta and the Persian Wars, the Golden Age of Athens, Alexander and the Hellenistic world, the Roman Republic, the
Roman Empire and the rise of Christianity, and the fall of Rome and its legacy (Tue/Thu)."""
from engine import *
from content.sskit import S, MC, OR, SA, tss, make_test, weeks_for, check, review
from geomap import geo_map


def greece(t, width=None, title="Ancient Greece"):
    labs = [("Athens", 23.73, 37.98, "city"), ("Sparta", 22.43, 37.07, "city"), ("Olympia", 21.63, 37.64, "city"), ("Delphi", 22.50, 38.48, "city", 0, 6),
            ("Marathon", 23.97, 38.15, "city", 0, 6), ("Thermopylae", 22.53, 38.80, "city", 0, 6), ("Troy", 26.24, 39.96, "city"), ("Knossos", 25.16, 35.30, "city"),
            ("MACEDONIA", 22.4, 40.9, "region"), ("Aegean Sea", 25.2, 38.9, "water"), ("Ionian Sea", 19.9, 37.6, "water"), ("Mediterranean Sea", 22.0, 35.3, "water"),
            ("ASIA MINOR", 28.6, 38.6, "region")]
    return geo_map(t, (19.0, 30.0, 34.5, 42.0), width=width or W * 0.5, labels=labs, title=title, scale_miles=100)


def alexander(t, width=None, title="Alexander's empire, about 323 BCE"):
    labs = [("Pella", 22.52, 40.76, "city"), ("Athens", 23.73, 37.98, "city"), ("Alexandria", 29.92, 31.20, "city"), ("Babylon", 44.42, 32.54, "city"),
            ("Persepolis", 52.89, 29.93, "city"), ("Indus R.", 70.5, 27.0, "water"), ("Nile R.", 31.5, 26.0, "water"), ("PERSIA", 55.0, 33.5, "region"),
            ("EGYPT", 27.5, 27.5, "region"), ("Mediterranean Sea", 18.5, 34.5, "water")]
    return geo_map(t, (12.0, 78.0, 22.0, 45.0), width=width or W * 0.92, rivers=("Nile", "Tigris", "Euphrates", "Indus"), labels=labs, title=title, scale_miles=500)


def rome(t, width=None, title="The Roman Empire at its height, about 117 CE"):
    labs = [("Rome", 12.50, 41.90, "capital"), ("Carthage", 10.32, 36.85, "city"), ("Constantinople", 28.98, 41.01, "city"), ("Alexandria", 29.92, 31.20, "city"),
            ("Athens", 23.73, 37.98, "city", 0, -9), ("Jerusalem", 35.21, 31.78, "city"), ("Londinium", -0.13, 51.51, "city"), ("GAUL", 2.5, 46.5, "region"),
            ("Mediterranean Sea", 18.0, 34.6, "water"), ("Rhine R.", 7.6, 50.5, "water"), ("Danube R.", 22.0, 44.5, "water")]
    return geo_map(t, (-10.0, 42.0, 28.0, 55.0), width=width or W * 0.92, rivers=("Rhine", "Danube", "Nile", "Po"), labels=labs, title=title, scale_miles=500)


P_PERICLES = Passage("From Pericles' Funeral Oration (431 BCE)", [
    "Our constitution does not copy the laws of neighbouring states; we are rather a pattern to others than imitators ourselves. Its administration favours the many instead of the few; this is why it is called a democracy.",
], source="Pericles, as reported by the historian Thucydides in History of the Peloponnesian War, Book 2. Translated by Richard Crawley (1874). Public domain.",
   genre="Primary source", numbered=False)


# ================================================================= Week 1 · Greek city-states and democracy
L1 = Lesson("3.1", "Geography and the Greek City-States",
    "I can explain how mountains and seas shaped Greece into independent city-states that traded and spread their culture.", "C3 D2.Geo.4.6-8, D2.His.1.6-8",
    [("peninsula", "Land surrounded by water on three sides."), ("polis", "A Greek city-state: a city and the farmland around it, with its own government."),
     ("acropolis", "A fortified hill in a Greek city where temples were built."), ("colony", "A settlement far from home that keeps ties to the city that founded it."),
     ("alphabet", "A set of letters, each standing for a sound.")],
    "Egypt, Mesopotamia, and China grew around great rivers. What would happen to a civilization in a land of mountains and seas instead?",
    [Beside(lambda t: greece(t),
            ["Greece is a rocky <b>peninsula</b> in southeastern Europe, surrounded by the Mediterranean, Aegean, and Ionian Seas, plus hundreds of islands. About three-fourths of the land is mountains.",
             "Unlike the river valleys in Unit 2, Greece had no single great river and little flat farmland. Mountains cut valleys off from one another, so Greeks never formed one united kingdom.",
             "Instead, each valley or island grew its own <b>polis</b>, or city-state, with its own government, laws, and army. Athens and Sparta became the most powerful."], fig_w=0.5),
     Text("Most city-states were built around an <b>acropolis</b>, a high, fortified hill with temples, and an <i>agora</i>, an open marketplace where citizens met. Although they often fought each other, Greeks shared a language, religion, and the Olympic Games, first held in 776 BCE at Olympia to honor Zeus."),
     Text("Because farmland was scarce, Greeks turned to the sea. They traded olive oil, wine, and pottery for grain, timber, and metals. As populations grew, city-states founded <b>colonies</b> around the Mediterranean and Black Sea, in places such as southern Italy and Sicily. From Phoenician traders they borrowed an <b>alphabet</b> and added vowels; the Greek alphabet later became the basis of the Latin alphabet you read today."),
     Figure(lambda t: table(t, [["Geographic feature", "Effect on Greek life"], ["mountains", "separate, independent city-states; little farmland"], ["long coastline and islands", "fishing, sailing, trade, and colonies"],
                                ["mild climate", "olives and grapes grew well; outdoor public life"], ["few natural resources", "trade with other peoples; spread of ideas"]],
                            [2.0 * inch, 3.9 * inch], width=5.9 * inch, font_size=9.5)),
     Investigate("Found a Colony", "What would a Greek city-state look for in a new colony?", ["the map of Greece", "a world map or atlas", "paper"],
                 ["Imagine your polis is overcrowded. Make a list of four things your new colony needs (for example, farmland, a harbor, fresh water, protection).", "Choose a real location around the Mediterranean for your colony.",
                  "Sketch a plan: harbor, acropolis, agora, and farmland.", "Write a short speech persuading citizens to join your colony."],
                 record="your colony plan with labels and a three-sentence speech."),
     KeyIdea("Mountains divided Greece into independent city-states, while the sea connected Greeks through trade and colonies. Greeks shared a language, religion, and culture, including an alphabet with vowels.")],
    [Problem("Why didn't the ancient Greeks form one united kingdom?", "Mountains separated communities, so each became an independent city-state."), Problem("What is a polis?", "a Greek city-state with its own government"),
     Problem("Why did Greeks turn to the sea?", "Little farmland; they traded for food and resources and founded colonies.")],
    [S("Warm-Up", [SA("A Greek city-state", "polis"), SA("Land surrounded by water on three sides", "peninsula")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("Name two powerful Greek city-states.", "Athens and Sparta"), ("Where were the first Olympic Games held?", "Olympia"),
                                          ("What did Greeks add to the Phoenician alphabet?", "vowels"), ("Name one product Greeks traded.", "olive oil, wine, or pottery")]] +
                   [OR("Compare Greece's geography with Egypt's. How did each shape the civilization's government?", "Egypt's single river valley helped unify one kingdom under a pharaoh; Greece's mountains created many independent city-states.", lines=3)],
       intro="Answer each question. Use the lesson and the map."),
     S("Exit Ticket", [OR("Explain one way the sea helped Greek culture spread.", "Trade and colonies carried Greek language, goods, and ideas around the Mediterranean.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain how geography shaped Greek city-states.", "Explain how physical geography affects culture, settlement, and government.", "Map of Greece, atlas, workbook Lesson 3.1",
        "Mountains and seas instead of rivers.", "Read the lesson with the map.", ["Contrast Greece with the river valleys of Unit 2.", "Locate Athens, Sparta, and Olympia."], "Check Your Understanding 1–3.",
        ["Thinking ancient Greece was one country."], ["Labeled map with a key."], ["Research one Greek colony, such as Syracuse or Massalia (Marseille)."]),
    summary="Mountains made separate city-states; the sea connected Greeks through trade and colonies.")

L2 = Lesson("3.2", "Athens and the Birth of Democracy",
    "I can explain how Athenian democracy worked and who could and could not take part.", "C3 D2.Civ.4.6-8, D2.Civ.6.6-8",
    [("democracy", "Government by the people; from Greek words for “people” and “rule.”"), ("direct democracy", "A system in which citizens vote on laws themselves."),
     ("representative democracy", "A system in which citizens elect leaders to make laws for them."), ("tyrant", "In Greece, a ruler who took power by force."),
     ("ostracism", "An Athenian vote to send a citizen away from the city for ten years.")],
    "Should every person in your family get a vote on what's for dinner? Should the youngest child's vote count the same as an adult's?",
    [Text("Greek city-states tried many kinds of government: kings, a few rich nobles, and <b>tyrants</b> who seized power. Athens gradually created something new. Around 594 BCE, a leader named Solon canceled debts that had made poor farmers into slaves. Around 508 BCE, Cleisthenes reorganized Athens so that power belonged to the citizens. Many historians call him the father of Athenian <b>democracy</b>."),
     Text("Athens had a <b>direct democracy</b>. Citizens met in the Assembly on a hillside called the Pnyx and voted on laws and war by raising their hands. Thousands might attend. A Council of 500, chosen by lottery, prepared the laws to vote on. Large juries, also chosen by lottery, decided court cases. Once a year, citizens could vote to <b>ostracize</b> a powerful person by scratching his name on a piece of broken pottery."),
     Text("But Athenian democracy was limited. Only free adult men whose parents were Athenian were citizens, probably fewer than one in five people. Women, enslaved people, and foreign residents could not vote. The United States today is a <b>representative democracy</b>: citizens elect leaders to make laws, and all adult citizens can vote."),
     Figure(lambda t: table(t, [["", "Athens (about 450 BCE)", "United States today"], ["type", "direct democracy", "representative democracy"], ["who votes", "free adult men born to Athenian parents", "all citizens 18 and older"],
                                ["how laws are made", "citizens vote in the Assembly", "elected representatives in Congress"], ["how officials are chosen", "mostly by lottery", "mostly by election"]],
                            [1.6 * inch, 2.2 * inch, 2.1 * inch], width=5.9 * inch, font_size=9.3)),
     Investigate("The Assembly Meets", "How does direct democracy feel in practice?", ["slips of paper or bottle caps for votes", "a question for your family assembly (for example, a weekend activity)"],
                 ["Decide who counts as a “citizen” using Athens' rules, then using U.S. rules. Who is left out each time?", "Hold a debate: each citizen may speak for one minute.", "Vote by raised hands, then again by secret ballot. Did the result change?",
                  "Discuss: which way is fairer, and why?"],
                 record="your results and a paragraph comparing the two votes and who was left out."),
     KeyIdea("Athens created the first democracy, in which citizens voted directly on laws. It was limited to free adult men; the U.S. is a representative democracy that includes all adult citizens.")],
    [Problem("What does democracy mean?", "government (rule) by the people"), Problem("Who could vote in Athens?", "only free adult men with Athenian parents"),
     Problem("How is the U.S. government different from Athens'?", "It is a representative democracy; citizens elect leaders, and all adult citizens can vote.")],
    [S("Warm-Up", [SA("Citizens vote on laws themselves", "direct democracy"), SA("A vote to send someone away for ten years", "ostracism")], intro="Write the word for each description.", cols=2),
     S("Compare", [SA(q, a) for q, a in [("Leader often called the father of Athenian democracy", "Cleisthenes"), ("Where the Assembly met", "the Pnyx"), ("How Athens chose most officials", "by lottery"),
                                         ("Three groups who could not vote in Athens", "women, enslaved people, foreigners")]] +
                   [OR("Was Athens truly a democracy? Write a claim and support it with two pieces of evidence.", "Answers vary; uses evidence such as citizens voting directly versus most people being excluded.", lines=4)],
       intro="Answer each question. Use the lesson and the chart."),
     S("Exit Ticket", [OR("Describe what happened in your family assembly. Who was left out under Athens' rules?", "Answers vary.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain how Athenian democracy worked and its limits.", "Explain the origins, functions, and structure of different systems of government.", "Voting slips, workbook Lesson 3.2",
        "Dinner vote.", "Read the lesson together.", ["Compare Athens and the U.S. with the chart.", "Run the family assembly."], "Check Your Understanding 1–3.",
        ["Thinking Athenian democracy included everyone."], ["Comparison chart with sentence frames."], ["Research ostraka (pottery ballots) found in Athens."], independent="Workbook. The Weekly Check comes next."),
    summary="Athens invented direct democracy, though only free men could vote.")

# ================================================================= Week 2 · Sparta, the Persian Wars, and the Golden Age
L3 = Lesson("3.3", "Sparta and the Persian Wars",
    "I can compare Athens and Sparta and explain how the Greeks defeated the Persian Empire.", "C3 D2.His.1.6-8, D2.His.14.6-8",
    [("oligarchy", "Government by a small group of powerful people."), ("helot", "A person forced to farm for the Spartans, owned by the state."),
     ("phalanx", "A tight block of soldiers with overlapping shields and long spears."), ("alliance", "An agreement between groups to work together, often for defense.")],
    "Some families value sports and discipline; others value music and debate. Can two very different groups ever team up?",
    [Text("Sparta, in the south of Greece, was the opposite of Athens. It was ruled by two kings and a council of elders, an <b>oligarchy</b>. Spartans conquered their neighbors and forced them to become <b>helots</b>, who farmed the land. Because helots far outnumbered Spartans, Sparta became a military state to keep control."),
     Text("At age seven, Spartan boys left home to train as soldiers. They learned to endure hunger, cold, and pain. Spartan girls also trained to be strong and could own property, more freedom than Athenian women had. Spartans valued discipline and duty over art, trade, and debate."),
     Figure(lambda t: table(t, [["", "Athens", "Sparta"], ["government", "democracy", "oligarchy with two kings"], ["values", "art, learning, trade, debate", "military strength, discipline, obedience"],
                                ["women", "few rights; stayed home", "more freedom; could own property"], ["economy", "trade and sea power", "farming by helots; land army"]],
                            [1.4 * inch, 2.25 * inch, 2.25 * inch], width=5.9 * inch, font_size=9.5)),
     Text("In the 400s BCE, the huge Persian Empire attacked Greece. At <b>Marathon</b> in 490 BCE, Athenian soldiers in a tight <b>phalanx</b> defeated a larger Persian army. Ten years later, King Xerxes invaded with an enormous force. At <b>Thermopylae</b>, King Leonidas and a small Spartan-led army held a narrow mountain pass for three days before they were overwhelmed. Weeks later, the Athenian navy crushed the Persian fleet at <b>Salamis</b>, and in 479 BCE the Greeks drove the Persians out."),
     Text("Afterward, Athens led an <b>alliance</b> of city-states called the Delian League. Athens grew rich and powerful, which worried Sparta. From 431 to 404 BCE, they fought the Peloponnesian War. Sparta won, but the war left all of Greece weaker."),
     Investigate("Athens or Sparta?", "Where would you rather have lived, and why?", ["paper for a Venn diagram"],
                 ["Draw a Venn diagram: Athens, Sparta, and what they shared.", "Fill in at least four facts in each part.", "Choose a point of view: a citizen, a woman, a helot or enslaved person. Decide where that person would rather live.", "Write a paragraph defending your choice."],
                 record="your Venn diagram and a paragraph from one point of view."),
     KeyIdea("Sparta was a military oligarchy; Athens was a democracy focused on trade and learning. United, the Greeks defeated Persia, but rivalry later led to the Peloponnesian War.")],
    [Problem("Why did Sparta become a military state?", "to control the helots, who far outnumbered Spartans"), Problem("Which battle did the Athenian navy win against Persia in 480 BCE?", "Salamis"),
     Problem("Who won the Peloponnesian War?", "Sparta")],
    [S("Warm-Up", [SA("Government by a small powerful group", "oligarchy"), SA("A block of soldiers with shields and spears", "phalanx")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("Battle where Athenians defeated Persia in 490 BCE", "Marathon"), ("Spartan king at Thermopylae", "Leonidas"), ("Alliance led by Athens", "the Delian League"),
                                          ("Years of the Peloponnesian War", "431–404 BCE")]] +
                   [OR("Explain how working together helped the Greeks defeat Persia, and how rivalry later hurt them.", "United city-states defeated a larger empire; later, the Athens–Sparta war weakened all of Greece.", lines=3)],
       intro="Answer each question. Use the lesson and the chart."),
     S("Exit Ticket", [OR("Would a helot see Sparta the same way a Spartan citizen did? Explain.", "No; helots were forced to farm for Spartans and had no freedom.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students compare Athens and Sparta and explain the Persian Wars.", "Compare perspectives; analyze causes and effects of conflict.", "Venn diagram paper, workbook Lesson 3.3",
        "Teaming up.", "Read the lesson with the map.", ["Locate Marathon, Thermopylae, and Salamis.", "Compare the two city-states."], "Check Your Understanding 1–3.",
        ["Seeing Sparta only through movies instead of evidence."], ["Partially filled Venn diagram."], ["Read Herodotus's account of Thermopylae (a translated excerpt) with an adult."]),
    summary="Sparta was a military oligarchy; united Greeks beat Persia, then fought each other.")

L4 = Lesson("3.4", "The Golden Age of Athens",
    "I can describe the achievements of Athens' Golden Age in government, architecture, drama, and philosophy.", "C3 D2.His.3.6-8, D2.His.10.6-8",
    [("philosophy", "The study of big questions about life, knowledge, and right and wrong; “love of wisdom.”"), ("tragedy", "A serious play in which the main character suffers because of a flaw or mistake."),
     ("column", "A tall, round post that holds up a roof; Greek columns are Doric, Ionic, or Corinthian."), ("Socratic method", "Teaching by asking questions that make people examine their ideas.")],
    "What makes a time a “golden age” for a family, a team, or a country?",
    [Text("After the Persian Wars, Athens enjoyed a Golden Age from about 480 to 404 BCE. Its leader <b>Pericles</b> strengthened democracy by paying citizens to serve on juries, so poor men could take part. He also used money from the Delian League to rebuild the Acropolis."),
     Text("The <b>Parthenon</b>, a marble temple to Athena built between 447 and 432 BCE, became a model of balance and proportion. Its <b>columns</b> and careful proportions inspired buildings for 2,400 years, including the Old Capitol in Jackson, Mississippi, and the U.S. Capitol."),
     Text("Athenians invented drama. Thousands watched <b>tragedies</b> by Sophocles and comedies by Aristophanes in outdoor theaters. Herodotus, called the “father of history,” wrote about the Persian Wars, and Hippocrates taught that diseases have natural causes, not curses from the gods."),
     Text("Athens was also home to three great philosophers. <b>Socrates</b> taught by asking questions (the <b>Socratic method</b>). He was put on trial and sentenced to death in 399 BCE for “corrupting the youth.” His student <b>Plato</b> wrote down his ideas and founded a school called the Academy. Plato's student <b>Aristotle</b> studied everything from plants to politics and taught that people should use reason and observation."),
     Figure(lambda t: table(t, [["Field", "Achievement", "Legacy today"], ["government", "Pericles expands democracy", "citizens serving on juries"], ["architecture", "the Parthenon", "columns on courthouses, capitols, banks"],
                                ["drama", "tragedies and comedies", "theater, movies, the words tragedy and comedy"], ["philosophy", "Socrates, Plato, Aristotle", "questioning, logic, science"], ["history and medicine", "Herodotus, Hippocrates", "the Hippocratic Oath for doctors"]],
                            [1.4 * inch, 2.1 * inch, 2.4 * inch], width=5.9 * inch, font_size=9.2)),
     Investigate("Socratic Seminar", "What makes a good citizen?", ["a timer", "a family member or two"],
                 ["Read Pericles' words in your workbook.", "Ask the question: “What makes a good citizen?”", "Take turns answering, but each answer must be followed by another question that tests it (for example, “Is that always true?”).", "After 10 minutes, write how your answer changed."],
                 record="three questions that were asked and a paragraph on how your thinking changed."),
     KeyIdea("Athens' Golden Age produced lasting achievements: expanded democracy, the Parthenon, drama, history, medicine, and the philosophy of Socrates, Plato, and Aristotle.")],
    [Problem("Who led Athens during its Golden Age?", "Pericles"), Problem("What is the Socratic method?", "teaching by asking questions"),
     Problem("Name one way the Parthenon influenced later buildings.", "e.g. its columns and proportions were copied in capitols and courthouses")],
    [S("Warm-Up", [SA("“Love of wisdom”", "philosophy"), SA("A serious play about a character's downfall", "tragedy")], intro="Write the word for each description.", cols=2),
     S("Primary Source", [OR("Pericles says Athens is “a pattern to others.” What does he mean? What does he say makes Athens a democracy?", "Other states copy Athens; its government favors the many instead of the few.", lines=3),
                          OR("Pericles gave this speech to honor soldiers who died in war. How might that purpose affect what he said?", "He wanted to make Athenians proud and loyal, so he praised Athens and left out its flaws.", lines=3)],
       intro="Read the excerpt. Then answer.", passage=P_PERICLES),
     S("Exit Ticket", [OR("Which Golden Age achievement has the biggest effect on your life today? Explain.", "Answers vary; connects an achievement to modern life.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students describe and evaluate the achievements of Athens' Golden Age.", "Analyze primary sources for purpose and point of view.", "Workbook Lesson 3.4",
        "A golden age.", "Read the lesson and Pericles' words.", ["Chart achievements and legacies.", "Model a Socratic question."], "Check Your Understanding 1–3.",
        ["Mixing up Socrates, Plato, and Aristotle."], ["Teacher-student chain chart: Socrates → Plato → Aristotle."], ["Look at photos of the Parthenon and the Old Capitol in Jackson and compare their columns."], independent="Workbook. The Weekly Check comes next."),
    summary="Athens' Golden Age gave the world the Parthenon, drama, and philosophy.")

# ================================================================= Week 3 · Alexander and the Roman Republic
L5 = Lesson("3.5", "Alexander the Great and the Hellenistic World",
    "I can explain how Alexander's conquests spread Greek culture and blended it with others.", "C3 D2.Geo.6.6-8, D2.His.2.6-8",
    [("Hellenistic", "Greek-influenced; describes the cultures that blended Greek and Eastern ideas after Alexander."), ("conquest", "Taking control of land or people by force."),
     ("cultural diffusion", "The spread of ideas and customs from one group to another."), ("library", "A collection of books or scrolls for people to study.")],
    "Alexander became king at 20 and never lost a battle. What would someone that young do with that much power?",
    [Text("After the Peloponnesian War, the Greek city-states were weak. King Philip II of <b>Macedonia</b>, a kingdom north of Greece, conquered them by 338 BCE. When Philip was killed, his 20-year-old son <b>Alexander</b> became king in 336 BCE. Alexander had been tutored by Aristotle."),
     Figure(lambda t: alexander(t)),
     Text("In just eleven years, Alexander conquered the Persian Empire, Egypt, and lands all the way to the Indus River in India, the largest empire the world had seen. His tired soldiers refused to go farther. Alexander died in Babylon in 323 BCE at age 32, and his generals split the empire into kingdoms."),
     Text("Alexander's <b>conquests</b> spread Greek language and culture across Southwest Asia and Egypt. He founded about 20 cities named Alexandria. Greek, Persian, Egyptian, and Indian ideas mixed, creating a <b>Hellenistic</b> culture. In Alexandria, Egypt, the great <b>Library</b> collected hundreds of thousands of scrolls. There, Euclid wrote the geometry book used for 2,000 years, and Eratosthenes measured the size of Earth using shadows. Archimedes, in the Greek colony of Syracuse, explained levers and buoyancy."),
     Investigate("Follow Alexander", "How did one army change so many cultures?", ["the map in your workbook", "colored pencils"],
                 ["Trace Alexander's route: Pella → Asia Minor → Egypt (Alexandria) → Babylon → Persepolis → the Indus River → back to Babylon.", "Number five stops along the way.", "At each stop, write one culture he met there.", "Write a sentence about how Greek and local ideas blended."],
                 record="your marked map and a sentence about cultural diffusion."),
     KeyIdea("Alexander the Great built a huge empire from Greece to India. His conquests spread Greek culture, which blended with others to form Hellenistic culture, centered in cities like Alexandria.")],
    [Problem("Who was Alexander's tutor?", "Aristotle"), Problem("How far east did Alexander's empire reach?", "the Indus River in India"),
     Problem("What was Hellenistic culture?", "a blend of Greek culture with Persian, Egyptian, and Indian ideas")],
    [S("Warm-Up", [SA("Greek-influenced blended culture", "Hellenistic"), SA("The spread of ideas between groups", "cultural diffusion")], intro="Write the word for each description.", cols=2),
     S("Map", [Problem("Trace Alexander's route and number five stops.", "Route from Pella through Asia Minor, Egypt, Babylon, Persepolis, to the Indus.", space=0, wide=True, fig=lambda t: alexander(t, width=W * 0.85, title=None))],
       intro="Use the steps in your textbook."),
     S("Practice", [SA(q, a) for q, a in [("Alexander's father", "Philip II of Macedonia"), ("City in Egypt with a great library", "Alexandria"), ("Scientist who measured Earth's size", "Eratosthenes")]] +
                   [OR("Was Alexander's empire a success? Give one argument for and one against.", "For: spread culture, cities, learning. Against: split apart right after his death; built by conquest.", lines=3)],
       intro="Answer each question. Use the lesson and the map."),
     S("Exit Ticket", [OR("Give one example of cultural diffusion in the Hellenistic world.", "e.g. Greek became a common language; Greek and Egyptian ideas met in Alexandria's library.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain how Alexander's conquests spread and blended cultures.", "Analyze how cultural characteristics spread through conquest and trade.", "Colored pencils, workbook Lesson 3.5",
        "A 20-year-old king.", "Read the lesson with the map.", ["Trace the route together.", "Define cultural diffusion with examples."], "Check Your Understanding 1–3.",
        ["Thinking Alexander's empire stayed united after his death."], ["Route checklist."], ["Find out how Eratosthenes measured Earth with shadows."]),
    summary="Alexander's empire spread Greek culture, creating the blended Hellenistic world.")

L6 = Lesson("3.6", "The Roman Republic",
    "I can explain how the Roman Republic was organized and how its ideas influenced the U.S. government.", "C3 D2.Civ.4.6-8, D2.Civ.5.6-8",
    [("republic", "A government in which citizens elect leaders to make laws for them."), ("patrician", "A member of Rome's wealthy, noble families."),
     ("plebeian", "An ordinary Roman citizen, such as a farmer or shopkeeper."), ("consul", "One of two elected leaders who ran the Roman Republic for one year."),
     ("veto", "The power to block a decision; Latin for “I forbid.”")],
    "Why might a country want two leaders instead of one? What could go wrong?",
    [Text("Rome began as a small town on the Tiber River in central Italy. According to legend, it was founded in 753 BCE by the twins Romulus and Remus. At first, kings ruled. In 509 BCE, Romans overthrew their last king and created a <b>republic</b>, a government in which citizens elect leaders."),
     Text("Romans feared giving any one person too much power. Two <b>consuls</b> were elected each year, and each could <b>veto</b> the other. The <b>Senate</b>, made up of about 300 <b>patricians</b> who served for life, advised the consuls and controlled money. In an emergency, a dictator could rule for six months."),
     Text("At first, patricians held all the power. The <b>plebeians</b>, most of Rome's citizens, protested by refusing to work or fight. They won the right to elect officials called tribunes, who could veto laws that hurt plebeians. Around 450 BCE, Rome's laws were written down on the <b>Twelve Tables</b> and displayed in the Forum so everyone could know them."),
     Figure(lambda t: table(t, [["Roman Republic", "United States", "Shared idea"], ["two consuls", "President", "an executive branch that carries out laws"], ["Senate and assemblies", "Congress (Senate and House)", "a legislative branch that makes laws"],
                                ["tribunes' veto", "President's veto", "checks and balances"], ["Twelve Tables", "the Constitution", "written laws that apply to everyone"]],
                            [1.7 * inch, 1.9 * inch, 2.3 * inch], width=5.9 * inch, font_size=9.3)),
     Text("Rome's disciplined army conquered Italy and then defeated Carthage, a rich trading city in North Africa, in the Punic Wars (264–146 BCE), even after the Carthaginian general Hannibal crossed the Alps with war elephants. By 146 BCE, Rome controlled the Mediterranean."),
     Investigate("Republic Rules", "How do checks and balances work?", ["paper", "a family member"],
                 ["Design a family “republic” to decide weekend plans: two consuls, a senate, and a tribune.", "Write one rule for each role, including who can veto.", "Test it: propose a plan, and let each role act.", "Explain one check that stopped someone from getting too much power."],
                 record="your republic's rules and a description of your test."),
     KeyIdea("The Roman Republic divided power among consuls, the Senate, and assemblies, used vetoes and written laws, and inspired the U.S. system of checks and balances.")],
    [Problem("What is a republic?", "a government in which citizens elect leaders to make laws"), Problem("Why did Rome have two consuls?", "so neither one could have too much power; each could veto the other"),
     Problem("What were the Twelve Tables?", "Rome's first written laws, displayed so everyone could know them")],
    [S("Warm-Up", [SA("An ordinary Roman citizen", "plebeian"), SA("“I forbid”", "veto")], intro="Write the word for each description.", cols=2),
     S("Compare", [SA(q, a) for q, a in [("Year the republic began", "509 BCE"), ("Officials who protected plebeians", "tribunes"), ("U.S. branch most like the Roman Senate", "Congress (the legislative branch)"),
                                         ("City Rome defeated in the Punic Wars", "Carthage")]] +
                   [OR("Explain how one idea from the Roman Republic appears in the U.S. government.", "e.g. checks and balances, vetoes, written laws, elected representatives, a senate.", lines=3)],
       intro="Answer each question. Use the lesson and the chart."),
     S("Exit Ticket", [OR("Why was writing the laws down on the Twelve Tables important for plebeians?", "Everyone could know the laws, so patricians couldn't change or hide them unfairly.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain the structure of the Roman Republic and its influence.", "Explain the origins of and ideas behind the U.S. Constitution.", "Paper, workbook Lesson 3.6",
        "Two leaders?", "Read the lesson together.", ["Compare Rome and the U.S. with the chart.", "Model checks and balances."], "Check Your Understanding 1–3.",
        ["Confusing a republic with a direct democracy."], ["Branch chart with icons."], ["Read about Hannibal's march over the Alps."], independent="Workbook. The Weekly Check comes next."),
    summary="The Roman Republic used elected leaders, vetoes, and written laws.")

# ================================================================= Week 4 · Empire, Christianity, and legacy
L7 = Lesson("3.7", "The Roman Empire and the Rise of Christianity",
    "I can explain how Rome became an empire, how Romans held it together, and how Christianity spread.", "C3 D2.His.1.6-8, D2.Geo.6.6-8",
    [("empire", "Many lands and peoples ruled by one government, often an emperor."), ("Pax Romana", "The “Roman Peace,” about 200 years of stability beginning with Augustus."),
     ("aqueduct", "A channel or bridge that carries water over long distances using gravity."), ("missionary", "A person who travels to spread a religion.")],
    "Rome ruled lands from Britain to Egypt. How could one city control so much land without phones or cars?",
    [Text("As Rome grew rich, the republic struggled. Generals with loyal armies fought for power. In 49 BCE, the general <b>Julius Caesar</b> crossed the Rubicon River with his army and seized control. He was made dictator for life, but senators who feared he would become a king assassinated him in 44 BCE."),
     Text("Caesar's adopted heir, Octavian, defeated his rivals. In 27 BCE the Senate gave him the title <b>Augustus</b>, and he became Rome's first emperor. The republic was over, though the Senate still met. Augustus began the <b>Pax Romana</b>, about 200 years of peace and trade across the <b>empire</b>."),
     Figure(lambda t: rome(t)),
     Text("Romans held the empire together with roads (about 50,000 miles of paved highways), a common currency, one set of laws, and the Latin language. Their engineers used arches and concrete to build bridges, domes, and <b>aqueducts</b> that carried fresh water into cities using only gravity."),
     Text("In the Roman province of Judea, a Jewish teacher named <b>Jesus</b> preached love of God and neighbor and forgiveness. After the Romans crucified him around 30 CE, his followers taught that he had risen from the dead. <b>Missionaries</b> such as Paul traveled Roman roads to spread Christianity. Christians were sometimes persecuted, but in 313 CE the emperor <b>Constantine</b> made Christianity legal, and by 380 CE it was the empire's official religion."),
     Investigate("Build an Aqueduct", "How did Romans move water with only gravity?", ["paper cups or a cut paper towel tube for channels", "foil", "tape", "books of different heights", "a cup of water and a tray"],
                 ["Build a channel from the top of a stack of books to a tray, lining it with foil.", "Make it slope gently downhill all the way.", "Pour water in at the top. Does it reach the tray?", "Change the slope and test again. What slope works best?"],
                 record="a sketch of your aqueduct with the slope labeled and notes on what worked."),
     KeyIdea("Rome became an empire under Augustus. Roads, laws, Latin, and engineering such as aqueducts held it together during the Pax Romana, and Christianity spread along Roman roads.")],
    [Problem("Who was Rome's first emperor?", "Augustus (Octavian)"), Problem("What was the Pax Romana?", "about 200 years of peace and stability"),
     Problem("How did Roman roads help Christianity spread?", "Missionaries could travel quickly across the empire.")],
    [S("Warm-Up", [SA("A water channel using gravity", "aqueduct"), SA("A person who travels to spread a religion", "missionary")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("Year Julius Caesar was assassinated", "44 BCE"), ("Emperor who made Christianity legal", "Constantine"), ("Language that united the empire", "Latin"),
                                          ("Name two things that held the empire together.", "e.g. roads, laws, currency, Latin, the army")]] +
                   [OR("Explain why the change from republic to empire mattered for ordinary Romans.", "Power moved to one emperor; the Senate lost real power, but the Pax Romana brought peace and trade.", lines=3)],
       intro="Answer each question. Use the lesson and the map."),
     S("Exit Ticket", [OR("Use your aqueduct test to explain why Roman engineers needed precise slopes.", "Too steep and water rushed out; too flat and it stopped; a gentle, steady slope kept it flowing.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain the rise of the Roman Empire and the spread of Christianity.", "Explain how and why empires grow; analyze how ideas spread.", "Cups, foil, tape, books, water, workbook Lesson 3.7",
        "Controlling a huge empire.", "Read the lesson with the map.", ["Contrast republic and empire.", "Trace roads and the spread of Christianity."], "Check Your Understanding 1–3.",
        ["Thinking the Roman Empire and Republic existed at the same time."], ["Timeline: Republic → Caesar → Augustus."], ["Research the Pont du Gard aqueduct in France."]),
    summary="Augustus made Rome an empire; roads and laws united it, and Christianity spread.")

L8 = Lesson("3.8", "The Fall of Rome and the Legacy of Greece and Rome",
    "I can explain why the Western Roman Empire fell and identify Greek and Roman ideas that still shape our world.", "C3 D2.His.14.6-8, D2.His.1.6-8",
    [("inflation", "A rise in prices that makes money worth less."), ("Byzantine Empire", "The eastern half of the Roman Empire, which lasted until 1453 CE."),
     ("legacy", "Something handed down from the past."), ("Latin root", "A word part from Latin used to build English words.")],
    "Look around you. Can you find anything that might have come from ancient Greece or Rome?",
    [Text("After the Pax Romana, the empire faced many problems at once. Generals fought over the throne; in one 50-year period, Rome had more than 20 emperors. Taxes rose, and <b>inflation</b> made money nearly worthless. The empire was too big to defend, and Germanic peoples pushed across the borders."),
     Figure(lambda t: table(t, [["Kind of problem", "Examples"], ["political", "weak emperors, civil wars, corruption"], ["economic", "high taxes, inflation, less trade"],
                                ["military", "long borders, hired foreign soldiers, invasions by Germanic peoples and Huns"], ["size", "too large to govern from one city"]],
                            [1.6 * inch, 4.3 * inch], width=5.9 * inch, font_size=9.5)),
     Text("Emperors tried to fix things. Around 285 CE, Diocletian split the empire into eastern and western halves. Constantine built a new capital in the east, Constantinople. But the west kept weakening. In 410 CE the Visigoths sacked Rome, and in <b>476 CE</b> a Germanic leader removed the last western emperor. Historians often use this date for the fall of the Western Roman Empire. The eastern half, the <b>Byzantine Empire</b>, lasted almost 1,000 more years."),
     Text("Greece and Rome left a huge <b>legacy</b>. Democracy, republics, juries, and written laws shape governments, including Mississippi's and the nation's. Columns, domes, and arches appear on capitols and courthouses. Our alphabet comes from Latin, and thousands of English words have Greek or <b>Latin roots</b>. Geometry, medicine, philosophy, theater, and the Olympics all trace back to these civilizations."),
     Figure(lambda t: table(t, [["Root", "From", "Meaning", "English words"], ["demo", "Greek", "people", "democracy, demographic"], ["port", "Latin", "carry", "transport, portable"],
                                ["aqua", "Latin", "water", "aquarium, aqueduct"], ["graph", "Greek", "write", "autograph, paragraph"], ["civis", "Latin", "citizen", "civic, civilization"]],
                            [1.0 * inch, 0.9 * inch, 1.2 * inch, 2.8 * inch], width=5.9 * inch, font_size=9.3)),
     Investigate("Legacy Hunt", "Where do Greece and Rome show up in your life?", ["a notebook", "a camera or phone (optional)"],
                 ["Search your home, neighborhood, or town for 8 examples of Greek or Roman legacy: buildings, words, government, numbers, sports, myths in brand names.", "For each, write what it is and where it came from.",
                  "Choose the most surprising example.", "Explain why ideas from 2,000 years ago still matter."],
                 record="your list of eight legacies and a paragraph about the most surprising one."),
     KeyIdea("Political, economic, and military problems led to the fall of the Western Roman Empire in 476 CE, while the Byzantine Empire continued. Greek and Roman government, architecture, language, and learning still shape our world.")],
    [Problem("What year is often used for the fall of the Western Roman Empire?", "476 CE"), Problem("What was the Byzantine Empire?", "the eastern Roman Empire, which lasted until 1453"),
     Problem("Name two Greek or Roman legacies.", "e.g. democracy, republic, columns, Latin roots, the alphabet, juries")],
    [S("Warm-Up", [SA("Rising prices that make money worth less", "inflation"), SA("Something handed down from the past", "legacy")], intro="Write the word for each description.", cols=2),
     S("Roots", [SA(q, a) for q, a in [("aquatic", "aqua: water"), ("portable", "port: carry"), ("democracy", "demo: people"), ("biography", "graph: write"), ("civic", "civis: citizen")]],
       intro="Write the root and its meaning for each word.", cols=2),
     S("Analyze", [OR("Which cause do you think did the most to bring down the Western Roman Empire? Make a claim and support it with evidence.", "Answers vary; a claim with two pieces of evidence from the lesson.", lines=4)],
       intro="Answer in a paragraph."),
     S("Exit Ticket", [OR("Describe the most surprising example from your Legacy Hunt.", "Answers vary.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain the fall of Rome and identify Greek and Roman legacies.", "Analyze multiple causes of historical events; connect past and present.", "Notebook, workbook Lesson 3.8, Unit 3 Review",
        "Ancient things around us.", "Read the lesson together.", ["Sort causes of the fall.", "Practice Latin and Greek roots."], "Check Your Understanding 1–3.",
        ["Thinking Rome fell in a single day or from one cause."], ["Cause sort cards."], ["Compare the Old Capitol in Jackson with the Pantheon in Rome."],
        independent="Workbook; then the Unit 3 Review.", exit_="Next: Unit 3 Test."),
    summary="Many problems toppled western Rome; Greek and Roman ideas live on.")

# ================================================================= checks
C1 = check("Weekly Check 1: City-States and Democracy", [S("Show what you know", [
    SA("A Greek city-state", "a polis"), SA("Fortified hill with temples", "an acropolis"), SA("Why Greece formed separate city-states", "mountains divided the land"),
    SA("Citizens vote on laws themselves", "direct democracy"), SA("Who could vote in Athens", "free adult men with Athenian parents"),
    OR("How is the U.S. government different from Athens' democracy?", "It is representative, and all adult citizens can vote.", lines=2)],
    intro="Answer each question about Greek city-states and democracy.", cols=1)])
C2 = check("Weekly Check 2: Sparta, Persia, and the Golden Age", [S("Show what you know", [
    SA("Sparta's type of government", "an oligarchy"), SA("Naval battle where Athens beat Persia", "Salamis"), SA("Leader of Athens' Golden Age", "Pericles"),
    SA("Marble temple to Athena", "the Parthenon"), SA("Philosopher who taught by asking questions", "Socrates"),
    OR("Name two differences between Athens and Sparta.", "e.g. democracy vs oligarchy; trade and learning vs military discipline.", lines=2)],
    intro="Answer each question about Sparta, the Persian Wars, and the Golden Age.", cols=1)])
C3 = check("Weekly Check 3: Alexander and the Republic", [S("Show what you know", [
    SA("Alexander's tutor", "Aristotle"), SA("Blended Greek and Eastern culture", "Hellenistic"), SA("Government where citizens elect leaders", "a republic"),
    SA("Two leaders of the Roman Republic", "consuls"), SA("Rome's first written laws", "the Twelve Tables"),
    OR("Name one idea from the Roman Republic used in the U.S. government.", "e.g. checks and balances, veto, a senate, written laws", lines=2)],
    intro="Answer each question about Alexander and the Roman Republic.", cols=1)])

REVIEW = review("Unit 3 Review", [
    S("Vocabulary", [SA(q, a) for q, a in [("polis", "Greek city-state"), ("democracy", "rule by the people"), ("oligarchy", "rule by a few"), ("Hellenistic", "blended Greek culture"),
                                           ("republic", "citizens elect leaders"), ("Pax Romana", "the Roman Peace")]],
      intro="Write what each word means.", cols=2),
    S("Big ideas", [OR("Compare Athenian democracy and the Roman Republic. Explain one similarity, one difference, and how each influenced the United States.", "Answers vary; accurate similarity, difference, and influence for each.", lines=6)],
      intro="Answer in a paragraph.")])

TEST = make_test("Unit 3 Test", [
    S("Part A · Ancient Greece (1 point each)", [
        Problem("Use the map. Which labeled city-state was the home of Athenian democracy?", "Athens", space=0, wide=True, fig=lambda t: greece(t, width=W * 0.5, title=None)),
        MC("Why did Greece form many independent city-states?", ["a single great river", "mountains separated communities", "a pharaoh ruled them all", "the Romans divided them"], 1),
        SA("Name one group that could not vote in Athens.", "women, enslaved people, or foreigners"), MC("Which battle did the Greek navy win against Persia?", ["Marathon", "Thermopylae", "Salamis", "Carthage"], 2),
        SA("Name one achievement of Athens' Golden Age.", "e.g. the Parthenon, drama, philosophy, expanded democracy")],
      intro="Answer each question. For questions with choices, circle the letter of the best answer.", cols=1),
    S("Part B · Alexander and Rome (1 point each)", [
        SA("How did Alexander's conquests spread Greek culture?", "His empire carried Greek language, cities, and ideas from Egypt to India, blending them with local cultures."),
        MC("In the Roman Republic, who could veto laws that hurt plebeians?", ["consuls", "tribunes", "senators", "emperors"], 1),
        SA("Who became Rome's first emperor?", "Augustus (Octavian)"), SA("What year is often used for the fall of the Western Roman Empire?", "476 CE"),
        MC("Which emperor made Christianity legal?", ["Augustus", "Julius Caesar", "Constantine", "Diocletian"], 2)],
      intro="Answer each question. For questions with choices, circle the letter of the best answer.", cols=1),
    S("Part C · Primary source (3 points)", [OR("Reread Pericles' words. What does he claim about Athens' government? What was his purpose in this speech, and how might it affect what he said? Use the text as evidence.",
                                                "Rubric: identifies the claim that Athens is a democracy favoring the many and a model for others (1); identifies the purpose of honoring the war dead and building pride (1); explains possible bias, such as leaving out who was excluded (1).", lines=6, points=3)],
      intro="Reread the excerpt. Then answer in a paragraph.", passage=P_PERICLES),
    S("Part D · Explain (4 points)", [OR("Choose one Greek or Roman idea or achievement. Explain where it came from, how it worked then, and how it still shapes life in the United States or Mississippi today.",
                                         "Rubric: accurate origin (1); explains how it worked in Greece or Rome (1); clear modern connection (1); specific supporting detail (1).", lines=8, points=4)],
      intro="Write a paragraph. Use details from this unit.")])

LESSONS = [L1, L2, L3, L4, L5, L6, L7, L8]
CHECKS = [C1, C2, C3]
WEEKS = weeks_for(3, LESSONS, CHECKS, REVIEW, TEST, "social")

UNIT = Unit(3, "Ancient Greece and Rome", "Greek city-states and democracy, Sparta and the Persian Wars, the Golden Age of Athens, Alexander, the Roman Republic and Empire, Christianity, and the fall and legacy of Rome.",
    "Two civilizations around the Mediterranean Sea gave us democracy, republics, the alphabet you're reading, and the columns on Mississippi's Old Capitol. In this unit you'll see how mountains and seas shaped the Greek city-states, hold your own Athenian assembly, compare Athens and Sparta, question like Socrates, march with Alexander to India, test checks and balances like the Roman Republic, build an aqueduct, and decide why Rome fell. Finally, you'll go on a hunt for Greece and Rome in your own town.",
    ["Explain how geography shaped Greek city-states and Roman expansion.", "Compare Athenian democracy, Spartan oligarchy, and the Roman Republic.",
     "Describe Greek and Hellenistic achievements in the arts, science, and philosophy.", "Explain how the Roman Empire was held together, how Christianity spread, and why the west fell.",
     "Connect Greek and Roman ideas to government and life today."],
    [("C3 D2.Civ.4, 5, 6", "Origins and structures of government; ideas behind the Constitution."), ("C3 D2.His.1, 2, 10, 14", "Context; change and continuity; sources; multiple causes."),
     ("C3 D2.Geo.4, 6", "How geography shapes culture; diffusion of ideas.")],
    [("polis", "A Greek city-state."), ("democracy", "Rule by the people."), ("republic", "Citizens elect leaders."), ("Hellenistic", "Blended Greek culture."),
     ("Pax Romana", "About 200 years of Roman peace."), ("legacy", "Something handed down from the past.")],
    ["Unit 2: river valley civilizations, cultural diffusion, and empires."], ["World map or atlas", "Voting slips", "Paper towel tubes, foil, tape, books (aqueduct)", "Index cards"],
    LESSONS, CHECKS, REVIEW, TEST,
    real_world="Lawyers, legislators, architects, doctors who take the Hippocratic Oath, and anyone who serves on a jury or votes in an election are using ideas that began in ancient Greece and Rome.",
    family_note="Hunt for Greek and Roman columns on buildings in your town, or visit the Old Capitol in Jackson. Play a word game: who can name the most English words with the roots aqua, port, or graph?",
    weeks=WEEKS)
