"""Grade 4 Social Studies · Unit 3: Mississippi: Cotton, Civil War, and Reconstruction — the cotton economy, slavery and
resistance, secession, the Civil War and the Siege of Vicksburg, life during the war and emancipation, Reconstruction,
sharecropping and Jim Crow, and working with primary sources (Tue/Thu)."""
from engine import *
from content.sskit import S, MC, OR, SA, tss, make_test, weeks_for, check, review
from geomap import mississippi_map


P_SECESSION = Passage("From Mississippi's Declaration of Secession (January 1861)", [
    "“Our position is thoroughly identified with the institution of slavery—the greatest material interest of the world.”",
], source="A Declaration of the Immediate Causes which Induce and Justify the Secession of the State of Mississippi from the Federal Union, 1861. Public domain.",
   genre="Primary source", numbered=False)


def war_map(t, width=None, title="Civil War sites in Mississippi"):
    return mississippi_map(t, width=width or W * 0.4, title=title,
                           extra_labels=[("Corinth", -88.52, 34.93, "city"), ("Bruinsburg", -91.15, 31.97, "city", 0, -8)])


# ================================================================= Week 1 · Cotton and slavery
L1 = Lesson("3.1", "King Cotton",
    "I can explain how cotton shaped Mississippi's economy before the Civil War.", "C3 D2.Eco.1.3-5, D2.His.2.3-5",
    [("cash crop", "A crop grown to sell for money, not to feed the farmer's family."), ("plantation", "A very large farm where one main crop is grown."),
     ("cotton gin", "A machine that quickly pulls the seeds out of cotton."), ("export", "A product sent to another country or place to be sold.")],
    "Look at the tag on your shirt. What is it made of? Where do you think the cotton came from?",
    [Text("In Unit 2 you learned that settlers wanted Choctaw and Chickasaw land to grow cotton. Why cotton? In 1793, Eli Whitney's <b>cotton gin</b> made it fast and cheap to pull the sticky seeds out of cotton. Factories in England and the northern United States wanted all the cotton they could get to make cloth. Cotton became a <b>cash crop</b> that could make planters very rich."),
     Text("Mississippi's rich soil and long, warm summers were perfect for cotton. Huge farms called <b>plantations</b> spread across the Delta and along the rivers. By 1860, Mississippi grew more cotton than any other state. People called it “King Cotton” because it ruled the economy."),
     Text("Steamboats carried bales of cotton down the Mississippi River to New Orleans. From there, ships carried it to factories far away. Cotton was the United States' biggest <b>export</b>. Natchez became one of the richest towns in the country, and planters built grand mansions you can still visit today."),
     Figure(lambda t: flow_fig(t, ["Cotton is planted and picked", "The gin removes the seeds", "Cotton is pressed into bales", "Steamboats carry it to New Orleans", "Ships carry it to cloth factories"], height=60)),
     WatchOut("The plantations' wealth came from the forced, unpaid work of enslaved people. Most white Mississippians did not own plantations; many were small farmers."),
     Investigate("Cotton's Journey", "How did a cotton seed in Mississippi become a shirt in England?", ["paper and markers", "the flowchart in this lesson"],
                 ["Draw five boxes in a row, like a comic strip.", "In each box, draw one step of cotton's journey and write a caption.", "Add arrows between the boxes.", "Under the strip, write who did the work at each step."],
                 record="your five-box comic strip with captions."),
     KeyIdea("The cotton gin and the demand from cloth factories made cotton Mississippi's cash crop. Plantations grew rich from cotton, and their wealth depended on enslaved people's labor.")],
    [Problem("What did the cotton gin do?", "It quickly pulled the seeds out of cotton."), Problem("Why was cotton called “King Cotton”?", "It ruled the South's economy."),
     Problem("How did cotton get from Mississippi to New Orleans?", "by steamboat on the Mississippi River")],
    [S("Warm-Up", [SA("A crop grown to sell", "cash crop"), SA("A very large farm with one main crop", "plantation")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("Who invented the cotton gin?", "Eli Whitney"), ("By 1860, which state grew the most cotton?", "Mississippi"),
                                          ("Which port city did Mississippi cotton travel to?", "New Orleans"), ("Name one Mississippi town that grew rich from cotton.", "Natchez")]] +
                   [OR("Explain why Mississippi's land and weather were good for cotton.", "Rich soil and long, warm summers.", lines=2)],
       intro="Answer each question. Use the lesson."),
     S("Exit Ticket", [OR("Who did most of the work of growing cotton on plantations, and were they paid?", "Enslaved African Americans; they were not paid.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain how cotton shaped Mississippi's economy.", "Explain how economic decisions affect the well-being of people and communities.", "Paper, markers, workbook Lesson 3.1",
        "The shirt tag.", "Read the lesson together.", ["Trace cotton's journey on a map.", "Discuss who benefited and who did the work."], "Check Your Understanding 1–3.",
        ["Thinking every white Mississippian owned a plantation."], ["Picture cards for each step of the journey."], ["Visit a Natchez historic site online and look for evidence of enslaved people's lives there."]),
    summary="The cotton gin and world demand made cotton Mississippi's cash crop.")

L2 = Lesson("3.2", "Slavery and the Struggle for Freedom",
    "I can describe life under slavery in Mississippi and the ways enslaved people resisted.", "C3 D2.His.2.3-5, D2.His.4.3-5",
    [("slavery", "A system in which people are owned by other people and forced to work without pay."), ("resist", "To fight back against or refuse to accept something."),
     ("spiritual", "A religious folk song created by enslaved African Americans."), ("Underground Railroad", "A secret network of people and safe places that helped enslaved people escape to freedom.")],
    "What does freedom mean to you? Name three freedoms you have every day.",
    [Text("By 1860, more than 436,000 people in Mississippi were enslaved, more than half of everyone in the state. Under <b>slavery</b>, people were bought and sold like property. They worked from sunrise to sunset in the cotton fields, or as cooks, carpenters, and blacksmiths, and they were never paid."),
     Text("Enslaved people had almost no rights. It was against the law to teach them to read. Families could be torn apart when an owner sold a parent or child. Many enslaved people were whipped or punished harshly."),
     Text("Still, enslaved people found ways to <b>resist</b>. They worked slowly on purpose, broke tools, and pretended to be sick. Some secretly learned to read. They kept their families and faith strong, and they created <b>spirituals</b>, songs of hope and freedom that are still sung today. Some ran away. Escaping from Mississippi was very hard because free states were hundreds of miles away, but some people made it with help from the <b>Underground Railroad</b>."),
     Figure(lambda t: table(t, [["Way of resisting", "Examples"], ["everyday resistance", "working slowly, breaking tools, pretending to be sick"], ["keeping culture alive", "family, faith, stories, music, and spirituals"],
                                ["learning in secret", "learning to read and write even though it was against the law"], ["escaping", "running away, hiding in swamps or woods, the Underground Railroad"]],
                            [1.9 * inch, 4.0 * inch], width=5.9 * inch, font_size=9.5)),
     Investigate("Voices of Courage", "How did enslaved people resist slavery?", ["the chart in this lesson", "two index cards", "colored pencils"],
                 ["Choose two kinds of resistance from the chart.", "On each card, draw a picture that shows that kind of resistance.", "On the back, write a museum label: what it shows and why it took courage.", "Share your cards with your teacher."],
                 record="your two museum cards."),
     KeyIdea("Enslaved people in Mississippi were forced to work without pay and had almost no rights. They resisted in many ways, from working slowly to keeping their culture alive to escaping.")],
    [Problem("About how many people were enslaved in Mississippi in 1860?", "more than 436,000 (more than half the people in the state)"), Problem("Name two ways enslaved people resisted.", "e.g. working slowly, breaking tools, learning to read, escaping"),
     Problem("What is a spiritual?", "a religious folk song created by enslaved African Americans")],
    [S("Warm-Up", [SA("To fight back against something", "resist"), SA("A song of faith and hope created by enslaved people", "spiritual")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("Why was it hard to escape from Mississippi?", "Free states were hundreds of miles away."), ("What was against the law to teach enslaved people?", "reading and writing"),
                                          ("What could happen to enslaved families?", "They could be separated when someone was sold.")]] +
                   [OR("Choose one way of resisting. Explain why it took courage.", "Answers vary; explains risk and courage.", lines=3)],
       intro="Answer each question. Use the lesson."),
     S("Exit Ticket", [OR("Why was keeping their culture alive a way for enslaved people to resist?", "It kept their families, faith, and hope strong even when they were treated as property.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students describe life under slavery and forms of resistance.", "Compare life in specific historical time periods; explain perspectives.", "Index cards, colored pencils, workbook Lesson 3.2",
        "What freedom means.", "Read the lesson slowly together, pausing for questions.", ["Discuss slavery honestly and with care; invite feelings and questions.", "Sort examples of resistance."], "Check Your Understanding 1–3.",
        ["Thinking enslaved people accepted slavery and did not resist."], ["Read the lesson aloud; picture supports for the chart."], ["Listen to a spiritual such as “Swing Low, Sweet Chariot” and talk about its message of hope."], independent="Workbook. The Weekly Check comes next."),
    summary="Enslaved people were denied freedom and pay, and they resisted in many ways.")

# ================================================================= Week 2 · Secession and war
L3 = Lesson("3.3", "The Road to War",
    "I can explain why Mississippi left the United States and joined the Confederacy.", "C3 D2.His.14.3-5, D2.Civ.2.3-5",
    [("secede", "To formally leave a group or a country."), ("Union", "The United States, especially the northern states that stayed loyal during the Civil War."),
     ("Confederacy", "The group of Southern states that seceded and formed their own country in 1861."), ("civil war", "A war between groups of people in the same country.")],
    "Have you ever been in a disagreement that kept getting bigger? What made it grow?",
    [Text("By the 1850s, Americans disagreed bitterly about slavery. Most people in the North wanted to keep slavery out of new western territories. Many wanted to end it everywhere. Most white leaders in the South wanted slavery to spread, because their cotton economy depended on it."),
     Text("In 1860, Abraham Lincoln was elected President. He had promised to stop slavery from spreading. Southern leaders feared he would end it. On <b>January 9, 1861</b>, Mississippi voted to <b>secede</b>, becoming the second state to leave the United States, after South Carolina."),
     Text("Eleven states formed the <b>Confederate States of America</b>, or the <b>Confederacy</b>. They chose <b>Jefferson Davis</b>, a Mississippi senator and cotton planter, as their president. The states that stayed loyal were called the <b>Union</b>. In April 1861, Confederate soldiers fired on Fort Sumter in South Carolina, and the <b>Civil War</b> began."),
     Figure(lambda t: timeline_fig(t, [("1793", "Cotton gin invented"), ("1817", "Mississippi becomes a state"), ("1860", "Lincoln is elected"), ("Jan 1861", "Mississippi secedes"),
                                       ("Feb 1861", "Jefferson Davis leads the Confederacy"), ("Apr 1861", "The Civil War begins")], height=72)),
     Text("Mississippi's leaders wrote a declaration explaining why they seceded. In it, they said plainly that their state was tied to slavery. Historians use documents like this, called <b>primary sources</b>, as evidence of what people believed at the time."),
     Investigate("Cause-and-Effect Chain", "How did one event lead to the next?", ["a strip of paper", "scissors and tape or glue", "markers"],
                 ["Cut the strip into five links.", "On each link, write one event: cotton grows, slavery spreads, Lincoln is elected, Mississippi secedes, war begins.", "Loop the links together in order to make a chain.",
                  "Under the chain, write one sentence explaining the biggest cause."],
                 record="your paper chain and a sentence explaining the biggest cause of secession."),
     KeyIdea("Disagreements over slavery divided the country. After Lincoln's election, Mississippi seceded on January 9, 1861, and joined the Confederacy, led by Mississippian Jefferson Davis.")],
    [Problem("When did Mississippi secede?", "January 9, 1861"), Problem("Who was president of the Confederacy?", "Jefferson Davis of Mississippi"),
     Problem("What was the main disagreement that led to the Civil War?", "slavery")],
    [S("Warm-Up", [SA("To formally leave a country", "secede"), SA("The Southern states that seceded", "the Confederacy")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("Which state seceded first?", "South Carolina"), ("Mississippi was which state to secede?", "the second"),
                                          ("Who was elected President in 1860?", "Abraham Lincoln"), ("Where did the war begin?", "Fort Sumter, South Carolina")]] +
                   [OR("Read the sentence from Mississippi's declaration above. What reason for seceding does it give?", "It says the state's position was tied to slavery.", lines=2)],
       intro="Answer each question. Use the lesson and the timeline.", passage=P_SECESSION),
     S("Exit Ticket", [OR("Why did Lincoln's election lead Mississippi to secede?", "Leaders feared he would stop slavery from spreading or end it, and their cotton economy depended on it.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain the causes of Mississippi's secession.", "Explain probable causes and effects of events; use primary sources as evidence.", "Paper strips, markers, workbook Lesson 3.3",
        "A growing disagreement.", "Read the lesson and the primary source together.", ["Build the cause-and-effect chain.", "Discuss what a primary source is."], "Check Your Understanding 1–3.",
        ["Thinking the war was mainly about something other than slavery; the declaration itself names slavery."], ["Event picture cards to sequence."], ["Find Fort Sumter and Mississippi on a U.S. map."]),
    summary="Divided over slavery, Mississippi seceded in 1861 and joined the Confederacy.")

L4 = Lesson("3.4", "The Civil War in Mississippi: Vicksburg",
    "I can explain why Vicksburg mattered and how the Union won control of the Mississippi River.", "C3 D2.Geo.4.3-5, D2.His.2.3-5",
    [("siege", "Surrounding a city and cutting off its supplies to force it to give up."), ("surrender", "To give up to an enemy."),
     ("strategy", "A plan to reach a goal."), ("bluff", "A high, steep bank beside a river.")],
    "If you wanted to cut a country in half, what would you try to control?",
    [Beside(lambda t: war_map(t),
            ["The Union's <b>strategy</b> was to squeeze the Confederacy and split it in two by taking control of the Mississippi River. The river was a highway for soldiers and supplies.",
             "<b>Vicksburg</b> sat on high <b>bluffs</b> above a bend in the river. Its cannons could stop any Union boat. President Lincoln called Vicksburg the key to winning the war.",
             "In 1862, Union troops captured <b>Corinth</b>, an important railroad crossing in northeast Mississippi."], fig_w=0.42),
     Text("In the spring of 1863, General <b>Ulysses S. Grant</b> marched his army down the Louisiana side of the river, crossed into Mississippi at <b>Bruinsburg</b>, and fought his way east to Jackson and then west to Vicksburg. When attacks failed, he began a <b>siege</b> on May 18, 1863."),
     Text("For 47 days, no food or supplies could get into Vicksburg. Soldiers and townspeople ran out of food. Families dug caves into the hillsides to hide from the shelling. On <b>July 4, 1863</b>, Vicksburg <b>surrendered</b>. A few days later the Union controlled the whole Mississippi River, splitting the Confederacy in two. The same week, the Union won the Battle of Gettysburg in Pennsylvania, and the war turned in the Union's favor."),
     Investigate("Trace Grant's Path", "How did geography shape the fight for Vicksburg?", ["the map in your workbook", "colored pencils"],
                 ["Find Vicksburg, Bruinsburg, and Jackson on the map.", "Draw Grant's path in blue: down the west side of the river, across at Bruinsburg, east to Jackson, then west to Vicksburg.", "Draw a red circle around Vicksburg to show the siege.", "Write two sentences: why was the river so important?"],
                 record="your marked map and two sentences."),
     KeyIdea("The Union wanted to control the Mississippi River. Vicksburg's high bluffs guarded it. After a 47-day siege, Vicksburg surrendered on July 4, 1863, splitting the Confederacy.")],
    [Problem("Why was Vicksburg so important?", "Its cannons on high bluffs controlled the Mississippi River."), Problem("What is a siege?", "surrounding a city and cutting off supplies to force it to give up"),
     Problem("When did Vicksburg surrender?", "July 4, 1863")],
    [S("Warm-Up", [SA("To give up to an enemy", "surrender"), SA("A high, steep riverbank", "bluff")], intro="Write the word for each description.", cols=2),
     S("Map", [Problem("Trace Grant's path to Vicksburg in blue, and circle Vicksburg in red.", "Path down the west bank, across at Bruinsburg, east to Jackson, west to Vicksburg.", space=0, wide=True,
                       fig=lambda t: war_map(t, width=W * 0.45, title=None))],
       intro="Use the steps in your textbook."),
     S("Practice", [SA(q, a) for q, a in [("Which Union general led the siege?", "Ulysses S. Grant"), ("How long did the siege last?", "47 days"),
                                          ("Which railroad town did the Union take in 1862?", "Corinth")]] +
                   [OR("Explain how winning Vicksburg helped the Union.", "The Union controlled the Mississippi River and split the Confederacy in two.", lines=2)],
       intro="Answer each question. Use the lesson and your map."),
     S("Exit Ticket", [OR("How did the people of Vicksburg survive the siege?", "They dug caves to hide from shelling and ate whatever food they could find.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain the strategic importance of Vicksburg.", "Explain how geography affects events; describe causes and effects.", "Colored pencils, workbook Lesson 3.4",
        "Cutting a country in half.", "Read the lesson with the map.", ["Trace Grant's path together.", "Connect the river to Unit 1's geography."], "Check Your Understanding 1–3.",
        ["Thinking Vicksburg was captured in one battle."], ["Large map for tracing."], ["Take a virtual tour of Vicksburg National Military Park."], independent="Workbook. The Weekly Check comes next."),
    summary="After a 47-day siege, Vicksburg fell, and the Union controlled the Mississippi River.")

# ================================================================= Week 3 · War, freedom, and Reconstruction
L5 = Lesson("3.5", "Life During the War and the Road to Freedom",
    "I can describe how the war changed daily life and how enslaved people gained their freedom.", "C3 D2.His.2.3-5, D2.His.4.3-5",
    [("home front", "Life and work at home while soldiers are away at war."), ("shortage", "Not having enough of something people need."),
     ("emancipation", "The act of setting people free."), ("amendment", "A change or addition to the U.S. Constitution.")],
    "Imagine the stores in your town had no flour, no shoes, and no medicine. How would your family get by?",
    [Text("The war changed life on the <b>home front</b>. With most white men away fighting, women ran farms, businesses, and plantations. Union ships blocked Southern ports, so there were terrible <b>shortages</b>. People made coffee from roasted acorns or sweet potatoes and wore homemade clothes. Prices rose so high that many families went hungry."),
     Text("As Union armies came into Mississippi, thousands of enslaved people escaped to Union lines to claim their freedom. On <b>January 1, 1863</b>, President Lincoln's <b>Emancipation Proclamation</b> declared that enslaved people in the Confederate states were free. Many formerly enslaved men joined the Union Army. Black soldiers fought bravely in the Vicksburg campaign, including at the Battle of Milliken's Bend in June 1863."),
     Text("The war ended in April 1865 when Confederate General Robert E. Lee surrendered. More than 600,000 Americans had died. Later that year, the <b>13th Amendment</b> to the Constitution ended slavery everywhere in the United States. (Mississippi did not officially vote to approve the 13th Amendment until 1995.)"),
     Figure(lambda t: table(t, [["Person", "How the war changed their life"], ["a soldier's wife", "ran the farm alone; faced shortages and high prices"], ["an enslaved person", "could escape to Union lines; freed by the Emancipation Proclamation and the 13th Amendment"],
                                ["a Black Union soldier", "fought for the Union and for his people's freedom"], ["a family in Vicksburg", "hid in caves during the siege; little food"]],
                            [1.8 * inch, 4.1 * inch], width=5.9 * inch, font_size=9.5)),
     Investigate("Letter from 1863", "What was life like during the war?", ["lined paper", "the chart in this lesson"],
                 ["Choose one person from the chart.", "Write a letter as that person to a family member far away.", "Describe one hardship and one hope.", "Use at least two facts from the lesson."],
                 record="your letter, with two facts underlined."),
     KeyIdea("The war brought shortages and hardship to the home front. Enslaved people seized their freedom, the Emancipation Proclamation declared them free, and the 13th Amendment ended slavery in 1865.")],
    [Problem("What did the Emancipation Proclamation do?", "declared enslaved people in Confederate states free"), Problem("What did the 13th Amendment do?", "ended slavery in the United States"),
     Problem("Name one shortage on the home front.", "e.g. food, coffee, cloth, shoes, medicine")],
    [S("Warm-Up", [SA("Setting people free", "emancipation"), SA("Not having enough of something", "shortage")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("When was the Emancipation Proclamation issued?", "January 1, 1863"), ("Who ran farms while men were away?", "women"),
                                          ("When did the war end?", "April 1865"), ("Name a battle where Black soldiers fought near Vicksburg.", "Milliken's Bend")]] +
                   [OR("Explain the difference between the Emancipation Proclamation and the 13th Amendment.", "The Proclamation declared people free in Confederate states during the war; the amendment ended slavery everywhere permanently.", lines=3)],
       intro="Answer each question. Use the lesson."),
     S("Exit Ticket", [OR("Why do you think so many formerly enslaved men joined the Union Army?", "to fight for freedom for themselves, their families, and their people", lines=2)], intro="Answer in complete sentences.")],
    tss("Students describe life during the war and the steps to emancipation.", "Compare perspectives; explain causes and effects.", "Lined paper, workbook Lesson 3.5",
        "Empty store shelves.", "Read the lesson together.", ["Compare the Proclamation and the 13th Amendment.", "Model the first lines of a letter."], "Check Your Understanding 1–3.",
        ["Thinking the Emancipation Proclamation freed everyone at once."], ["Letter frame with sentence starters."], ["Read about the United States Colored Troops."]),
    summary="The war brought hardship; emancipation and the 13th Amendment ended slavery.")

L6 = Lesson("3.6", "Reconstruction: A New Beginning",
    "I can explain how Reconstruction brought new rights and new leaders to Mississippi.", "C3 D2.Civ.2.3-5, D2.His.3.3-5",
    [("Reconstruction", "The time after the Civil War (1865–1877) when the South was rebuilt and rejoined the Union."), ("citizen", "A member of a country with rights and responsibilities."),
     ("Freedmen's Bureau", "A government agency that helped freed people find food, jobs, schools, and family members."), ("legislature", "The group of elected people who make a state's laws.")],
    "After a storm wrecks a town, what has to be rebuilt first? Who decides?",
    [Text("After the war, much of Mississippi lay in ruins: burned towns, wrecked railroads, and ruined farms. The years from 1865 to 1877 are called <b>Reconstruction</b>, when the nation rebuilt the South and decided how freed people would live."),
     Text("Nearly 437,000 freed people in Mississippi were starting new lives. Many searched for family members who had been sold away. The <b>Freedmen's Bureau</b> helped with food, jobs, and schools. Freed people built churches and schools and were eager to learn to read. Tougaloo College was founded in 1869, and Alcorn, the nation's first land-grant college for Black students, opened in 1871."),
     Text("Two new amendments promised equal rights. The <b>14th Amendment</b> (1868) made everyone born in the United States a <b>citizen</b> with equal protection of the laws. The <b>15th Amendment</b> (1870) said men could not be stopped from voting because of their race. Women of every race still could not vote."),
     Text("Black Mississippians voted and were elected to office. In 1870, <b>Hiram Revels</b> became the first African American in the U.S. Senate, filling the seat Jefferson Davis had once held. <b>Blanche K. Bruce</b> became the first Black senator to serve a full term. <b>John R. Lynch</b> became Speaker of the Mississippi House and later a congressman. Mississippi rejoined the Union in 1870."),
     Figure(lambda t: table(t, [["Amendment", "Year", "What it did"], ["13th", "1865", "ended slavery"], ["14th", "1868", "made all people born in the U.S. citizens with equal protection"], ["15th", "1870", "protected men's right to vote regardless of race"]],
                            [1.3 * inch, 0.9 * inch, 3.7 * inch], width=5.9 * inch, font_size=9.5)),
     Investigate("Amendment Cards", "What did the Reconstruction amendments promise?", ["three index cards", "colored pencils"],
                 ["Label the cards 13th, 14th, and 15th.", "On the front, draw a picture that shows what each amendment did.", "On the back, write what it did in your own words.", "Choose the one you think mattered most and explain why."],
                 record="your three cards and one sentence explaining your choice."),
     KeyIdea("During Reconstruction, freed people built schools, churches, and families. The 14th and 15th Amendments promised citizenship and voting rights, and Black Mississippians like Hiram Revels were elected to high office.")],
    [Problem("Who was the first African American U.S. senator?", "Hiram Revels of Mississippi"), Problem("What did the 14th Amendment do?", "made all people born in the U.S. citizens with equal protection"),
     Problem("What did the Freedmen's Bureau do?", "helped freed people with food, jobs, schools, and finding family")],
    [S("Warm-Up", [SA("A member of a country with rights", "citizen"), SA("The rebuilding time after the Civil War", "Reconstruction")], intro="Write the word for each description.", cols=2),
     S("Practice", [SA(q, a) for q, a in [("Which amendment protected voting rights regardless of race?", "the 15th"), ("Who was the first Black senator to serve a full term?", "Blanche K. Bruce"),
                                          ("Name a college founded for Black students during Reconstruction.", "Tougaloo or Alcorn"), ("When did Mississippi rejoin the Union?", "1870")]] +
                   [OR("Why were schools so important to freed people?", "They had been kept from learning to read; education opened new chances and rights.", lines=2)],
       intro="Answer each question. Use the lesson and the chart."),
     S("Exit Ticket", [OR("Why was it meaningful that Hiram Revels filled the Senate seat once held by Jefferson Davis?", "The seat of the Confederacy's president went to a Black man, showing how much had changed.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students explain the changes of Reconstruction in Mississippi.", "Explain the origins and purposes of rights; describe changes over time.", "Index cards, colored pencils, workbook Lesson 3.6",
        "Rebuilding after a storm.", "Read the lesson together.", ["Chart the three amendments.", "Introduce Revels, Bruce, and Lynch."], "Check Your Understanding 1–3.",
        ["Thinking the amendments gave women the vote."], ["Amendment picture cards."], ["Read a short biography of Hiram Revels."], independent="Workbook. The Weekly Check comes next."),
    summary="Reconstruction brought new rights, schools, and the first Black U.S. senator, Hiram Revels.")

# ================================================================= Week 4 · Jim Crow and historians' tools
L7 = Lesson("3.7", "Sharecropping and Jim Crow",
    "I can explain how sharecropping and Jim Crow laws took away freedoms after Reconstruction.", "C3 D2.His.2.3-5, D2.Eco.1.3-5",
    [("sharecropping", "A system in which a farmer works someone else's land and pays with a share of the crop."), ("debt", "Money that is owed to someone."),
     ("segregation", "Keeping people apart by race."), ("Jim Crow laws", "Laws that kept Black and white people separate and took away Black citizens' rights.")],
    "Imagine working hard all year and ending up owing more money than when you started. How would that feel?",
    [Text("Freed people wanted land of their own, but most had no money to buy it. Planters had land but no workers. The answer for many was <b>sharecropping</b>. A family farmed part of a planter's land and paid with a share of the crop, often half. They bought seed, tools, and food on credit from the planter's store, at high prices."),
     Text("At harvest time, the planter subtracted what the family owed. Often the crop did not cover the <b>debt</b>, so the family had to stay and work another year. Many Black and poor white families were trapped in a cycle of debt for generations."),
     Figure(lambda t: cycle_fig(t, ["Borrow seed, tools, and food on credit", "Work all year growing cotton", "Give half the crop to the landowner", "Still owe money, so stay another year"], center="The debt cycle", width=W * 0.8)),
     Text("After Reconstruction ended in 1877, white leaders took back control of the state government, often using violence to keep Black citizens from voting. Mississippi's 1890 constitution added a poll tax and a reading test for voters, rules meant to keep Black citizens from voting. <b>Jim Crow laws</b> required <b>segregation</b>: separate schools, train cars, and drinking fountains, and the ones for Black Mississippians were almost always worse."),
     Text("Black Mississippians kept building strong families, churches, schools, and businesses, and they never stopped working for equal rights. Their struggle led to the Civil Rights Movement, which you'll study later."),
     Investigate("A Sharecropper's Ledger", "Why was it so hard to get out of debt?", ["the ledger in your workbook", "a pencil"],
                 ["Read the numbers for one year: the cotton crop sold for $400.", "The family gives half to the landowner. Subtract.", "Subtract what they owe the store: $240 for seed, tools, food, and interest.", "Is the family left with money or with a debt? Talk about what happens next year."],
                 record="your completed ledger and a sentence explaining the result."),
     KeyIdea("Sharecropping trapped many families in debt. After Reconstruction, Jim Crow laws, poll taxes, and violence took away Black Mississippians' rights, but they kept working for equality.")],
    [Problem("What is sharecropping?", "farming someone else's land and paying with a share of the crop"), Problem("Name one rule in the 1890 constitution that kept Black citizens from voting.", "a poll tax or a reading test"),
     Problem("What is segregation?", "keeping people apart by race")],
    [S("Warm-Up", [SA("Money that is owed", "debt"), SA("Keeping people apart by race", "segregation")], intro="Write the word for each description.", cols=2),
     S("Ledger", [SA(q, a) for q, a in [("Cotton crop sold for", "$400"), ("Half goes to the landowner. The family keeps…", "$200"), ("The family owes the store $240. After paying, they have…", "−$40 (they still owe $40)")]] +
                 [OR("What will happen to this family next year? Why?", "They still owe $40, so they must stay and borrow again; the debt grows.", lines=2)],
       intro="Complete the ledger. Show your work.", cols=1),
     S("Exit Ticket", [OR("Explain one way Jim Crow laws took away rights that Reconstruction had promised.", "e.g. poll taxes and reading tests kept Black men from voting, breaking the promise of the 15th Amendment; segregation denied equal protection.", lines=3)], intro="Answer in complete sentences.")],
    tss("Students explain sharecropping and the loss of rights after Reconstruction.", "Explain how economic and political decisions affected people's lives.", "Workbook Lesson 3.7",
        "A year of work, still in debt.", "Read the lesson together.", ["Work the ledger together.", "Connect Jim Crow to the 14th and 15th Amendments."], "Check Your Understanding 1–3.",
        ["Thinking freedom from slavery meant equal rights right away."], ["Ledger with play money."], ["Look up a Mississippi Freedom Trail marker online."]),
    summary="Sharecropping trapped families in debt; Jim Crow laws took away rights.")

L8 = Lesson("3.8", "Historians at Work: Telling Mississippi's Story",
    "I can use primary and secondary sources to explain an event and create a museum exhibit.", "C3 D2.His.9.3-5, D2.His.10.3-5, D4.2.3-5",
    [("primary source", "Something made or written by people who were there at the time, such as a letter, photo, or diary."), ("secondary source", "Something written later by people who studied the past, such as a textbook."),
     ("exhibit", "A display of objects and labels that teaches visitors about a topic."), ("point of view", "The way a person sees and thinks about an event.")],
    "If people 150 years from now wanted to learn about your life, what objects would you leave for them?",
    [Text("Historians learn about the past from sources. A <b>primary source</b> was made at the time by people who were there: a letter, a diary, a photograph, a newspaper, or an object. A <b>secondary source</b>, like this textbook, was made later by someone who studied the primary sources."),
     Figure(lambda t: table(t, [["Source", "Primary or secondary?", "What it can tell us"], ["a soldier's letter from Vicksburg, 1863", "primary", "what one soldier saw and felt"],
                                ["a photo of a Reconstruction school", "primary", "what schools looked like"], ["Mississippi's 1861 declaration of secession", "primary", "why leaders said they seceded"],
                                ["a 2020 book about the Civil War", "secondary", "a historian's explanation using many sources"]],
                            [2.3 * inch, 1.4 * inch, 2.2 * inch], width=5.9 * inch, font_size=9.5)),
     Text("Every source has a <b>point of view</b>. A planter, an enslaved person, and a Union soldier would describe the same day very differently. Good historians ask: Who made this? When? Why? Whose voices are missing? Then they compare several sources before telling the story."),
     Text("Museums like the <b>Two Mississippi Museums</b> in Jackson, the Museum of Mississippi History and the Mississippi Civil Rights Museum, use sources to build <b>exhibits</b>. Each object has a label that tells what it is and why it matters."),
     Investigate("Mini-Museum", "How can you teach others about Mississippi's past?", ["three index cards", "markers", "a shelf or table"],
                 ["Choose one event from this unit.", "Draw or find pictures of three “artifacts” that could teach about it (for example, a cotton bale, a letter, a ballot).",
                  "Write a museum label for each: what it is, whether it is a primary source, and what it teaches.", "Set up your exhibit with a title card and give a tour."],
                 record="your three labels and your exhibit title."),
     KeyIdea("Historians compare primary and secondary sources, ask about each source's point of view, and look for missing voices before telling the story of the past.")],
    [Problem("Is a diary from 1863 a primary or secondary source?", "primary"), Problem("Is this textbook a primary or secondary source?", "secondary"),
     Problem("Name one question to ask about a source.", "e.g. Who made it? When? Why? Whose voices are missing?")],
    [S("Warm-Up", [SA("Made by people who were there at the time", "primary source"), SA("A display that teaches visitors", "exhibit")], intro="Write the word for each description.", cols=2),
     S("Sort", [SA(q, a) for q, a in [("a photo of Vicksburg in 1863", "primary"), ("a website about the Civil War written last year", "secondary"), ("Hiram Revels's speech in the Senate", "primary"),
                                      ("an encyclopedia article about Reconstruction", "secondary"), ("a sharecropper's store receipt", "primary"), ("a museum's video about cotton", "secondary")]],
       intro="Write primary or secondary for each source.", cols=1),
     S("Exhibit Labels", [OR("Write the label for your best artifact: what it is, whether it is a primary source, and what it teaches about Mississippi's past.", "All three parts included.", lines=4)],
       intro="Use your Mini-Museum cards."),
     S("Exit Ticket", [OR("Why should historians compare more than one source?", "Each source has one point of view; comparing gives a fuller, more accurate story.", lines=2)], intro="Answer in complete sentences.")],
    tss("Students sort sources and build a mini-museum exhibit.", "Evaluate sources; construct explanations using evidence.", "Index cards, markers, workbook Lesson 3.8, Unit 3 Review",
        "A time capsule.", "Read the lesson together.", ["Sort sources together.", "Model a museum label."], "Check Your Understanding 1–3.",
        ["Thinking secondary sources are less true than primary sources."], ["Label template."], ["Visit the Two Mississippi Museums in Jackson or explore them online."],
        independent="Workbook; then the Unit 3 Review.", exit_="Next: Unit 3 Test."),
    summary="Historians compare primary and secondary sources to tell the story of the past.")

# ================================================================= checks
C1 = check("Weekly Check 1: Cotton and Slavery", [S("Show what you know", [
    SA("A crop grown to sell for money", "a cash crop"), SA("Machine that removes seeds from cotton", "the cotton gin"), SA("Port city where Mississippi cotton was shipped", "New Orleans"),
    SA("A religious song created by enslaved people", "a spiritual"), SA("A secret network that helped people escape slavery", "the Underground Railroad"),
    OR("Name two ways enslaved people resisted slavery.", "e.g. working slowly, keeping culture alive, learning to read, escaping", lines=2)],
    intro="Answer each question about cotton and slavery.", cols=1)])
C2 = check("Weekly Check 2: Secession and Vicksburg", [S("Show what you know", [
    SA("To formally leave a country", "secede"), SA("Date Mississippi seceded", "January 9, 1861"), SA("President of the Confederacy", "Jefferson Davis"),
    SA("Union general at Vicksburg", "Ulysses S. Grant"), SA("Date Vicksburg surrendered", "July 4, 1863"),
    OR("Why did the Union want to control the Mississippi River?", "to move troops and supplies and split the Confederacy in two", lines=2)],
    intro="Answer each question about secession and the war.", cols=1)])
C3 = check("Weekly Check 3: Freedom and Reconstruction", [S("Show what you know", [
    SA("Setting people free", "emancipation"), SA("Amendment that ended slavery", "the 13th"), SA("Amendment that made all people born in the U.S. citizens", "the 14th"),
    SA("First African American U.S. senator", "Hiram Revels"), SA("Agency that helped freed people", "the Freedmen's Bureau"),
    OR("Name one way freed people built new lives during Reconstruction.", "e.g. schools, churches, finding family, voting, holding office", lines=2)],
    intro="Answer each question about freedom and Reconstruction.", cols=1)])

REVIEW = review("Unit 3 Review", [
    S("Vocabulary", [SA(q, a) for q, a in [("cash crop", "grown to sell"), ("secede", "to leave a country"), ("siege", "cutting off a city's supplies"), ("emancipation", "setting people free"),
                                           ("Reconstruction", "rebuilding after the war, 1865–1877"), ("segregation", "keeping people apart by race")]],
      intro="Write what each word means.", cols=2),
    S("Timeline", [OR("Put these in order and write the year of each: Vicksburg surrenders; Mississippi secedes; the cotton gin is invented; Hiram Revels enters the Senate; the 13th Amendment ends slavery.",
                      "Cotton gin 1793; secession 1861; Vicksburg 1863; 13th Amendment 1865; Revels 1870.", lines=5)],
      intro="Use your notes and the lessons.")])

TEST = make_test("Unit 3 Test", [
    S("Part A · Cotton and slavery (1 point each)", [
        MC("Why did cotton become Mississippi's cash crop?", ["the cotton gin and demand from cloth factories", "the Civil War", "the 13th Amendment"], 0),
        SA("By 1860, about what part of Mississippi's people were enslaved?", "more than half"), SA("Name one way enslaved people resisted.", "e.g. working slowly, keeping culture, learning to read, escaping"),
        SA("How did cotton travel to New Orleans?", "by steamboat on the Mississippi River")],
      intro="Answer each question. For questions with choices, circle the letter of the best answer.", cols=1),
    S("Part B · Secession and war (1 point each)", [
        SA("Who was the Mississippian who became president of the Confederacy?", "Jefferson Davis"), MC("Vicksburg was important because it…", ["was the state capital", "controlled the Mississippi River", "had the most cotton"], 1),
        SA("What is a siege?", "surrounding a city and cutting off supplies"), SA("What did the Emancipation Proclamation do?", "declared enslaved people in Confederate states free")],
      intro="Answer each question. For questions with choices, circle the letter of the best answer.", cols=1),
    S("Part C · Reconstruction and after (1 point each)", [
        MC("Which amendment protected men's right to vote regardless of race?", ["13th", "14th", "15th"], 2), SA("Who was Hiram Revels?", "the first African American U.S. senator, from Mississippi"),
        SA("Why did many sharecroppers stay in debt?", "They borrowed at high prices and their share of the crop didn't cover what they owed."), SA("What were Jim Crow laws?", "laws that segregated people by race and took away Black citizens' rights")],
      intro="Answer each question. For questions with choices, circle the letter of the best answer.", cols=1),
    S("Part D · Primary source (3 points)", [OR("Read the sentence from Mississippi's 1861 Declaration of Secession. Is it a primary or secondary source? What does it tell us about why Mississippi seceded? How do you know?",
                                                "Rubric: identifies it as a primary source (1); states that leaders said slavery was the reason (1); uses words from the source as evidence (1).", lines=5, points=3)],
      intro="Read the excerpt. Then answer in complete sentences.", passage=P_SECESSION),
    S("Part E · Explain (4 points)", [OR("Choose one person who lived in Mississippi between 1860 and 1880 (for example, an enslaved person who became free, a soldier's wife, or a freedman who voted). Explain how the events of this unit changed that person's life. Use at least three facts.",
                                         "Rubric: clear point of view (1); three accurate facts (2); explains change over time (1).", lines=8, points=4)],
      intro="Write a paragraph. Use details from this unit.")])

LESSONS = [L1, L2, L3, L4, L5, L6, L7, L8]
CHECKS = [C1, C2, C3]
WEEKS = weeks_for(3, LESSONS, CHECKS, REVIEW, TEST, "social")

UNIT = Unit(3, "Mississippi: Cotton, Civil War, and Reconstruction", "The cotton economy, slavery and resistance, secession, the Siege of Vicksburg, emancipation, Reconstruction, sharecropping and Jim Crow, and primary sources.",
    "In the 1800s, cotton made some Mississippians rich while hundreds of thousands of enslaved people were forced to grow it. In this unit you'll follow cotton from field to factory, learn how enslaved people resisted, see why Mississippi left the United States, and stand on the bluffs of Vicksburg during the siege. Then you'll discover how freedom came, how Reconstruction sent the first Black senator to Washington, and how Jim Crow laws took rights away. Finally, you'll work like a historian and build your own museum exhibit.",
    ["Explain how cotton and slavery shaped Mississippi's economy and society.", "Explain the causes of secession and the importance of Vicksburg.",
     "Describe emancipation and the changes of Reconstruction.", "Explain how sharecropping and Jim Crow laws limited freedom.", "Use primary and secondary sources as evidence."],
    [("C3 D2.His.2, 3, 4, 14", "Change over time; significant people; perspectives; causes and effects."), ("C3 D2.His.9, 10", "Primary and secondary sources."),
     ("C3 D2.Civ.2", "Rights and responsibilities of citizens."), ("C3 D2.Eco.1, D2.Geo.4", "Economic choices; geography's effect on events.")],
    [("cash crop", "A crop grown to sell."), ("secede", "To leave a country."), ("siege", "Cutting off a city's supplies."), ("emancipation", "Setting people free."),
     ("Reconstruction", "Rebuilding after the Civil War."), ("primary source", "Made by people who were there.")],
    ["Unit 2: statehood, removal, and the beginning of plantations.", "Reading a Mississippi map (Unit 1)."], ["Paper strips, index cards, markers, colored pencils", "Lined paper", "A Mississippi map"],
    LESSONS, CHECKS, REVIEW, TEST,
    real_world="Historians, museum curators, park rangers at Vicksburg National Military Park, and genealogists who help families trace their ancestors all use primary sources to tell the story of the past.",
    family_note="Visit (in person or online) Vicksburg National Military Park or the Two Mississippi Museums in Jackson. Ask older family members what stories have been passed down about your family's history.",
    weeks=WEEKS)
