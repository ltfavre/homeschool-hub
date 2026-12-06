"""Studio Sheets for Grade 7 Art."""
from content.labkit import T, CER, BOX, LN, GRAPH, Take

SHEETS = {
    "1.1": [Take("Critique")],
    "1.2": [Take("Create")],
    "1.3": [Take("Create"), BOX("Thumbnail of your still life. Mark the light direction with an arrow.", 130)],
    "1.4": [Take("Measure", "Create")],
    "1.5": [Take("Create"), LN("How did the mood change between the two versions?", 2)],
    "1.6": [Take("Create")],
    "1.7": [Take("Create"), LN("Why did you choose that thumbnail?", 2)],
    "1.8": [BOX("Plan your final piece: sketch the composition.", 150), Take("Critique Notes", "Artist Statement")],
    "2.1": [LN("Write the dream sentence that inspired your sketch.", 2), BOX("Dream journal sketch.", 200)],
    "2.2": [Take("Exquisite Corpse", "Plan"), LN("Title for your collage:", 1)],
    "2.3": [LN("Feeling I want to show:", 1), BOX("Practice gestures: try five quick marks that show the feeling.", 120), Take("Reflect")],
    "2.4": [T("", "Study 1", "Study 2", first=["Colors I used", "Mood it creates"], row_h=40, label_w=1.3 * 72), Take("Analyze")],
    "2.5": [LN("Song I chose:", 1), Take("Sketch"), LN("How did you create rhythm and balance?", 2)],
    "2.6": [T("Realistic", "Simplified", "Pattern", rows=1, row_h=150, label="Draw all three versions side by side."), Take("Reflect")],
    "2.7": [BOX("Floor plan (view from above). Label each room.", 170), BOX("Outside view. Label two features that respond to the site.", 170), Take("Design")],
    "2.8": [Take("Select", "Artist Statement")],
    "3.1": [T("", "Morning study", "Afternoon study", first=["Time", "Color of the sky", "Color of the shadows", "Warm or cool light?"], row_h=26, label_w=1.5 * 72), Take("Compare")],
    "3.2": [Take("Thumbnails"), LN("Why the circled thumbnail is strongest (crop, viewpoint, off-center subject):", 2)],
    "3.3": [Take("Practice"), LN("What I saw up close vs. 6 feet away:", 2)],
    "3.4": [Take("Stroke Practice"), LN("The feeling in my landscape, and the colors and strokes that show it:", 2)],
    "3.5": [Take("Underdrawing"), LN("Which object did I show from above, and which from the side?", 2)],
    "3.6": [Take("Plan"), T("Area", "Color I chose", "What it expresses", first=["Skin", "Hair", "Background", "Clothing"], row_h=24, label_w=1.1 * 72, label="Make a color key for your portrait.")],
    "3.7": [Take("Sketch"), LN("Which views did I combine in my portrait?", 2)],
    "3.8": [Take("Plan"), T("Version", "Style", "Title", "Mood it creates", first=["1", "2", "3"], row_h=30, label_w=0.7 * 72), Take("Artist Statement")],
}
