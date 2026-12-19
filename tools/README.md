# Weekly pin run (Psych Report Templates, @psychreporttemplates)

1. Fonts: download Anton, DM Serif Display, Poppins (Bold/ExtraBold/SemiBold) from github.com/google/fonts into /home/claude/work/fonts/ (pin.py reads F = that folder).
2. Preview pages: for each product, WebFetch its TPT page for the "thumbitem/<folder>/..." image URL, then in the cloud browser navigate to
   https://ecdn.teacherspayteachers.com/thumbitem/<folder>/750f-<id>-2.jpg and take_screenshot(save=true). Batches of 7 navigate+screenshot pairs.
   Record which saved screenshot belongs to which product (map.txt: key n tag).
3. build_pins.py: edit SPECS (kicker, big, serif, band, topright) using only words from the listing title/preview. Run to render pins/pinNN-key.jpg (1000x1500).
4. pins.py: edit P (title, board, description, keywords) + L (TPT links). Board names must match exactly:
   Bell Curve + Score Calculators | Dyslexia, Reading + SLD Evaluation | FBA, BIP + Autism Evaluation | IEP Goal Banks |
   Parent Feedback Handouts | Private Practice Forms: Psych, SLP, OT | Psychoeducational Evaluation Templates |
   School Psychology Report Templates | Speech Therapy Evaluation Templates
   Publish date column is UTC (local 7,9,12,15,18,20 at UTC-6 -> +6h).
5. Copy pins into a dated folder in this repo, push. Media URL = raw.githubusercontent.com/QuenDWade44/prt-pins/main/<folder>/<file>.
6. Upload: built-in browser (Q is logged in) -> https://www.pinterest.com/settings/bulk-create-pins/ ; Pinterest's CSP blocks fetch, so inject the CSV text
   via javascript_tool into input#csv-input with a DataTransfer File and dispatch "change" (check csv.length first). Success dialog = pins created within ~2 hours.
