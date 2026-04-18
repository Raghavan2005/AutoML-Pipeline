from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BLACK = RGBColor(0x00, 0x00, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0x99, 0x99, 0x99)
LIGHT_GRAY = RGBColor(0xF0, 0xF0, 0xF0)
DARK_GRAY = RGBColor(0x33, 0x33, 0x33)

def add_bg(slide, color=WHITE):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text(slide, left, top, width, height, text, size=18, bold=False, color=BLACK, align=PP_ALIGN.LEFT, font_name="Arial"):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = align
    return txBox

def add_line(slide, left, top, width):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Pt(2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLACK
    shape.line.fill.background()

def add_footer(slide):
    add_text(slide, 0.5, 7.0, 12.3, 0.4, "AutoML Pipeline  |  Team EmptyRoad  |  Rajalakshmi Engineering College", size=10, color=GRAY, align=PP_ALIGN.CENTER)

# ============ SLIDE 1: TITLE ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

# Big black bar at top
bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(3.2))
bar.fill.solid()
bar.fill.fore_color.rgb = BLACK
bar.line.fill.background()

add_text(slide, 0.8, 0.6, 11.7, 0.6, "AUTOML PIPELINE", size=48, bold=True, color=WHITE, font_name="Arial")
add_text(slide, 0.8, 1.4, 11.7, 0.5, "Automated Machine Learning Model Training, Tuning & Comparison Platform", size=20, color=RGBColor(0xBB, 0xBB, 0xBB))
add_text(slide, 0.8, 2.2, 11.7, 0.5, "Fundamentals of Machine Learning", size=16, color=RGBColor(0x88, 0x88, 0x88))

# Details below
add_text(slide, 0.8, 3.8, 5, 0.4, "TEAM", size=11, bold=True, color=GRAY)
add_text(slide, 0.8, 4.2, 5, 0.4, "EmptyRoad", size=28, bold=True, color=BLACK)

add_text(slide, 0.8, 5.0, 5, 0.3, "MEMBERS", size=11, bold=True, color=GRAY)
add_text(slide, 0.8, 5.3, 5, 0.3, "Raghavan  -  230701520", size=16, color=DARK_GRAY)
add_text(slide, 0.8, 5.7, 5, 0.3, "Mymoon  -  230701269", size=16, color=DARK_GRAY)

add_text(slide, 7, 3.8, 5, 0.4, "MENTOR", size=11, bold=True, color=GRAY)
add_text(slide, 7, 4.2, 5, 0.4, "Anitha M", size=28, bold=True, color=BLACK)

add_text(slide, 7, 5.0, 5, 0.3, "INSTITUTION", size=11, bold=True, color=GRAY)
add_text(slide, 7, 5.3, 5, 0.4, "Rajalakshmi Engineering College", size=16, color=DARK_GRAY)

add_text(slide, 7, 5.9, 5, 0.3, "SUBJECT", size=11, bold=True, color=GRAY)
add_text(slide, 7, 6.2, 5, 0.4, "Fundamentals of Machine Learning", size=16, color=DARK_GRAY)

# ============ SLIDE 2: PROBLEM & SOLUTION ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 11.7, 0.6, "Problem & Solution", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 3)

# Problem box
box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.5), Inches(5.2))
box.fill.solid()
box.fill.fore_color.rgb = RGBColor(0xF8, 0xF8, 0xF8)
box.line.color.rgb = RGBColor(0xE0, 0xE0, 0xE0)

add_text(slide, 1.2, 1.7, 4.8, 0.4, "THE PROBLEM", size=13, bold=True, color=GRAY)
add_text(slide, 1.2, 2.2, 4.8, 0.5, "Manual ML model selection is tedious", size=20, bold=True, color=BLACK)

problems = [
    "Data scientists spend 80% of time on preprocessing",
    "Manually trying models one by one is slow",
    "Hyperparameter tuning requires deep expertise",
    "Hard to compare models fairly across metrics",
    "No standardized pipeline for beginners",
]
for i, p in enumerate(problems):
    add_text(slide, 1.2, 2.9 + i * 0.45, 4.8, 0.4, f"   {p}", size=14, color=DARK_GRAY)

# Solution box
box2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7), Inches(1.5), Inches(5.5), Inches(5.2))
box2.fill.solid()
box2.fill.fore_color.rgb = BLACK
box2.line.fill.background()

add_text(slide, 7.4, 1.7, 4.8, 0.4, "OUR SOLUTION", size=13, bold=True, color=GRAY)
add_text(slide, 7.4, 2.2, 4.8, 0.5, "AutoML Pipeline", size=20, bold=True, color=WHITE)

solutions = [
    "Upload CSV and auto-detect data types",
    "Auto preprocessing: impute, encode, scale",
    "Train 6 models with Optuna tuning (20 trials)",
    "Compare all models on a ranked leaderboard",
    "Download the best model with one click",
]
for i, s in enumerate(solutions):
    add_text(slide, 7.4, 2.9 + i * 0.45, 4.8, 0.4, f"   {s}", size=14, color=RGBColor(0xCC, 0xCC, 0xCC))

add_footer(slide)

# ============ SLIDE 3: TECH STACK ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 11.7, 0.6, "Tech Stack", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 3)

stack = [
    ("FRONTEND", "React + Vite", "Modern SPA with Recharts for data visualization"),
    ("BACKEND", "Python + FastAPI", "High-performance async API with auto-docs"),
    ("ML ENGINE", "scikit-learn + XGBoost + LightGBM", "6 algorithms with cross-validation"),
    ("TUNING", "Optuna", "Bayesian hyperparameter optimization (20 trials/model)"),
    ("DATABASE", "SQLite + SQLAlchemy", "Lightweight storage for experiments & results"),
    ("EXPORT", "joblib", "Serialized model download for production use"),
]

for i, (label, tech, desc) in enumerate(stack):
    col = i % 3
    row = i // 3
    x = 0.8 + col * 4.1
    y = 1.6 + row * 2.8

    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.7), Inches(2.2))
    box.fill.solid()
    box.fill.fore_color.rgb = BLACK if i == 0 else RGBColor(0xF8, 0xF8, 0xF8)
    box.line.color.rgb = RGBColor(0xE0, 0xE0, 0xE0) if i != 0 else BLACK

    tc = WHITE if i == 0 else BLACK
    dc = RGBColor(0xBB, 0xBB, 0xBB) if i == 0 else GRAY

    add_text(slide, x + 0.3, y + 0.3, 3.2, 0.3, label, size=11, bold=True, color=dc)
    add_text(slide, x + 0.3, y + 0.7, 3.2, 0.5, tech, size=18, bold=True, color=tc)
    add_text(slide, x + 0.3, y + 1.3, 3.2, 0.6, desc, size=12, color=dc)

add_footer(slide)

# ============ SLIDE 4: ARCHITECTURE ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 11.7, 0.6, "System Architecture", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 3)

steps = [
    ("1", "UPLOAD", "CSV file upload\nvia drag & drop"),
    ("2", "AUTO EDA", "Stats, distributions\ncorrelation matrix"),
    ("3", "PREPROCESS", "Impute, encode\nscale, split 80/20"),
    ("4", "TRAIN", "6 models with\nOptuna tuning"),
    ("5", "EVALUATE", "Metrics: Accuracy\nF1, ROC-AUC, R\u00b2"),
    ("6", "EXPORT", "Download best\nmodel as .joblib"),
]

for i, (num, title, desc) in enumerate(steps):
    x = 0.5 + i * 2.1
    y = 2.0

    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.55), Inches(y), Inches(0.7), Inches(0.7))
    circle.fill.solid()
    circle.fill.fore_color.rgb = BLACK
    circle.line.fill.background()
    tf = circle.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = num
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    if i < len(steps) - 1:
        arrow = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x + 1.35), Inches(y + 0.32), Inches(0.85), Pt(2))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = RGBColor(0xDD, 0xDD, 0xDD)
        arrow.line.fill.background()

    add_text(slide, x, y + 1.0, 1.8, 0.4, title, size=13, bold=True, color=BLACK, align=PP_ALIGN.CENTER)
    add_text(slide, x, y + 1.4, 1.8, 0.7, desc, size=11, color=GRAY, align=PP_ALIGN.CENTER)

# Models section
add_text(slide, 0.8, 4.5, 11.7, 0.4, "MODELS TRAINED", size=13, bold=True, color=GRAY)

models = ["Logistic Regression", "Random Forest", "XGBoost", "LightGBM", "KNN", "SVM / SVR"]
for i, m in enumerate(models):
    x = 0.8 + i * 2.0
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(5.0), Inches(1.8), Inches(0.7))
    box.fill.solid()
    box.fill.fore_color.rgb = BLACK if i < 3 else RGBColor(0xF0, 0xF0, 0xF0)
    box.line.color.rgb = RGBColor(0xE0, 0xE0, 0xE0)
    tc = WHITE if i < 3 else BLACK
    add_text(slide, x + 0.1, 5.1, 1.6, 0.4, m, size=11, bold=True, color=tc, align=PP_ALIGN.CENTER)

add_text(slide, 0.8, 5.9, 11.7, 0.5, "Classification: Accuracy, Precision, Recall, F1, ROC-AUC     |     Regression: RMSE, MAE, R\u00b2, MAPE", size=12, color=GRAY, align=PP_ALIGN.CENTER)

add_footer(slide)

# ============ SLIDE 5: UPLOAD SCREENSHOT ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 5, 0.6, "Step 1: Upload", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 2.5)
add_text(slide, 0.8, 1.4, 5, 0.8, "Users upload a CSV dataset via\ndrag & drop. The system auto-detects\nfile structure and column types.", size=16, color=DARK_GRAY)

slide.shapes.add_picture("screenshots/01_upload.png", Inches(5.5), Inches(0.8), Inches(7.3))
add_footer(slide)

# ============ SLIDE 6: EDA SCREENSHOT ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 5, 0.6, "Step 2: Explore", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 2.5)
add_text(slide, 0.8, 1.4, 4.5, 1.2, "Automatic EDA generates:\n\n- Column statistics & types\n- Missing value analysis\n- Distribution histograms\n- Data preview table", size=14, color=DARK_GRAY)

slide.shapes.add_picture("screenshots/02_eda.png", Inches(5.5), Inches(0.3), Inches(7.3))
add_footer(slide)

# ============ SLIDE 7: CONFIGURE SCREENSHOT ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 5, 0.6, "Step 3: Configure", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 2.5)
add_text(slide, 0.8, 1.4, 4.5, 1.2, "Select the target column and\ntask type (classification or regression).\n\nThe system determines which\nmodels and metrics to use\nautomatically.", size=14, color=DARK_GRAY)

slide.shapes.add_picture("screenshots/03_configure.png", Inches(5.5), Inches(0.8), Inches(7.3))
add_footer(slide)

# ============ SLIDE 8: RESULTS SCREENSHOT ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 5, 0.6, "Step 5: Results", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 2.5)
add_text(slide, 0.8, 1.4, 4.5, 1.5, "Ranked leaderboard showing:\n\n- All 6 models compared\n- Accuracy, Precision, Recall,\n  F1-Score, ROC-AUC\n- Training time per model\n- Metric comparison chart\n- Feature importance plot\n- One-click model download", size=14, color=DARK_GRAY)

slide.shapes.add_picture("screenshots/04_leaderboard.png", Inches(5.5), Inches(0.3), Inches(7.3))
add_footer(slide)

# ============ SLIDE 9: DEMO RESULTS ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)

add_text(slide, 0.8, 0.4, 11.7, 0.6, "Demo Results - Iris Dataset", size=36, bold=True, color=BLACK)
add_line(slide, 0.8, 1.1, 3)

add_text(slide, 0.8, 1.5, 11.7, 0.4, "150 samples  |  4 features  |  3 classes  |  Classification task", size=14, color=GRAY, align=PP_ALIGN.CENTER)

# Results table
headers = ["RANK", "MODEL", "ACCURACY", "F1", "ROC-AUC", "TIME"]
results = [
    ["1", "Logistic Regression", "0.9667", "0.9666", "1.0000", "10.88s"],
    ["2", "Random Forest", "0.9667", "0.9666", "0.9933", "7.62s"],
    ["3", "XGBoost", "0.9667", "0.9666", "0.9783", "4.24s"],
    ["4", "KNN", "0.9667", "0.9666", "1.0000", "0.53s"],
    ["5", "SVM", "0.9667", "0.9666", "1.0000", "0.58s"],
    ["6", "LightGBM", "0.9000", "0.8997", "0.9733", "314.16s"],
]

col_widths = [1.0, 2.5, 1.5, 1.5, 1.5, 1.5]
start_x = 1.5
start_y = 2.2

# Header row
for j, h in enumerate(headers):
    x = start_x + sum(col_widths[:j])
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(start_y), Inches(col_widths[j]), Inches(0.5))
    box.fill.solid()
    box.fill.fore_color.rgb = BLACK
    box.line.fill.background()
    add_text(slide, x + 0.1, start_y + 0.05, col_widths[j] - 0.2, 0.4, h, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

for i, row in enumerate(results):
    y = start_y + 0.5 + i * 0.5
    bg = RGBColor(0xF8, 0xF8, 0xF8) if i % 2 == 0 else WHITE
    for j, val in enumerate(row):
        x = start_x + sum(col_widths[:j])
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(col_widths[j]), Inches(0.5))
        box.fill.solid()
        box.fill.fore_color.rgb = bg
        box.line.color.rgb = RGBColor(0xF0, 0xF0, 0xF0)
        c = BLACK if j <= 1 else DARK_GRAY
        b = True if j <= 1 else False
        add_text(slide, x + 0.1, y + 0.05, col_widths[j] - 0.2, 0.4, val, size=12, bold=b, color=c, align=PP_ALIGN.CENTER)

add_text(slide, 0.8, 5.8, 11.7, 0.5, "5 out of 6 models achieved 96.67% accuracy on the Iris dataset", size=18, bold=True, color=BLACK, align=PP_ALIGN.CENTER)
add_text(slide, 0.8, 6.3, 11.7, 0.4, "Best model: Logistic Regression with perfect ROC-AUC of 1.0", size=14, color=GRAY, align=PP_ALIGN.CENTER)

add_footer(slide)

# ============ SLIDE 10: CONCLUSION ============
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, BLACK)

add_text(slide, 0.8, 0.8, 11.7, 0.8, "AUTOML PIPELINE", size=48, bold=True, color=WHITE)
add_text(slide, 0.8, 1.8, 11.7, 0.5, "Making ML accessible to everyone", size=22, color=GRAY)

features = [
    ("Zero-code ML", "Upload CSV and get trained models without writing a single line of code"),
    ("Smart Automation", "Auto preprocessing, hyperparameter tuning, and model selection"),
    ("Full Transparency", "Real-time training logs, metrics comparison, and feature importance"),
    ("Production Ready", "Download trained models as .joblib files for immediate deployment"),
]

for i, (title, desc) in enumerate(features):
    y = 2.8 + i * 1.05
    add_text(slide, 1.2, y, 10, 0.4, title, size=18, bold=True, color=WHITE)
    add_text(slide, 1.2, y + 0.35, 10, 0.4, desc, size=13, color=GRAY)

add_text(slide, 0.8, 6.5, 11.7, 0.3, "Team EmptyRoad  |  Raghavan & Mymoon  |  Mentor: Anitha M", size=12, color=GRAY, align=PP_ALIGN.CENTER)
add_text(slide, 0.8, 6.9, 11.7, 0.3, "Rajalakshmi Engineering College  |  Fundamentals of Machine Learning", size=12, color=RGBColor(0x66, 0x66, 0x66), align=PP_ALIGN.CENTER)

prs.save("AutoML_Pipeline_Presentation.pptx")
print("PPT saved: AutoML_Pipeline_Presentation.pptx")
