import glob, os, sys
sys.path.insert(0, '/home/claude/work')
import pin
SRC = '/tmp/claude-tool-results/f6a693c1-0eec-52ef-a911-95c3678a0bc1/'
M = {}
for line in open('map.txt'):
    k, n, tag = line.split()
    M[(k, int(n))] = glob.glob(SRC + f'*-{tag}-*.jpg')[0]
M[('con4', 2)] = 'src/con4_p1.jpg'; M[('con4', 3)] = 'src/con4_p2.jpg'

R = "+ RECOMMENDATIONS"; PTS = "PARENT \u2022 TEACHER \u2022 SELF-REPORT"
AC = dict(kicker="AUTO-CALC", band="+ SCORE CALCULATOR", topright="WORD + EXCEL")
SPECS = [
 ('lib', dict(kicker="COMPLETE LIBRARY", big="SCHOOL PSYCH", serif="Report Template Library", band="40 EDITABLE WORD TEMPLATES")),
 ('iee', dict(kicker="PRIVATE PRACTICE", big="IEE + PSYCHOED", serif="Report Bundle", band="+ INTAKE FORMS")),
 ('con4', dict(big="CONNERS 4", **AC)),
 ('basc4', dict(big="BASC-4", band=PTS)),
 ('efl', dict(kicker="ESSENTIAL FOR LIVING", big="EFL", band=R)),
 ('shell', dict(big="PSYCHOED", band="EVALUATION SHELL")),
 ('wj4ach', dict(big="WJ IV ACH", **AC)),
 ('vine', dict(big="VINELAND-3", **AC)),
 ('basc3', dict(big="BASC-3", band=PTS)),
 ('wiscsp', dict(kicker="BILINGUAL", big="WISC-V SPANISH", band="+ SAMPLE REPORT")),
 ('vbmapp', dict(big="VB-MAPP", band=R)),
 ('tvps', dict(big="TVPS-4", band="VISUAL PERCEPTUAL SKILLS")),
 ('lib', dict(kicker="ALL-IN-ONE", big="40 TEMPLATES", serif="School Psych Reports", band="+ 5 REPORT SHELLS")),
 ('wj5ach', dict(big="WJ V ACH", band="WOODCOCK-JOHNSON V")),
 ('wraml', dict(big="WRAML-3", band="MEMORY AND LEARNING")),
 ('besa', dict(kicker="BILINGUAL", big="BESA", band=R)),
 ('pdms', dict(big="PDMS-3", band=R)),
 ('obs', dict(big="TEST SESSION", serif="Observations Comment Bank", band="PSYCHOEDUCATIONAL REPORTS")),
 ('iee', dict(kicker="PRIVATE PRACTICE BUNDLE", big="IEE", band="6 EDITABLE WORD TEMPLATES")),
 ('migdas', dict(big="MIGDAS-2", band="+ PROFILE SUMMARY")),
 ('adir', dict(big="ADI-R", band="AUTISM DIAGNOSTIC INTERVIEW")),
 ('srs', dict(big="SRS-3 & SRS-2", band="SOCIAL RESPONSIVENESS SCALE")),
 ('cbrs', dict(big="CONNERS CBRS 2", band="+ SAMPLE REPORT")),
 ('celf4sp', dict(kicker="BILINGUAL", big="CELF-4 SPANISH", band=R)),
 ('far', dict(big="FAR", band="FEIFER ASSESSMENT OF READING")),
 ('towre', dict(big="TOWRE-2", band="WORD READING EFFICIENCY")),
 ('ran', dict(big="RAN/RAS", band=R)),
 ('gdrt', dict(big="GDRT-2", band=R)),
 ('pat', dict(big="PAT-2 NU", band=R)),
 ('thsr', dict(big="THS-R", band=R)),
 ('wj4ol', dict(big="WJ IV OL", band="ORAL LANGUAGE")),
 ('wj5ol', dict(big="WJ V OL", band="ORAL LANGUAGE")),
 ('rowpvt', dict(big="ROWPVT-5 & EOWPVT-5", band="ONE-WORD PICTURE VOCABULARY")),
 ('crevt', dict(big="CREVT-3", band="RECEPTIVE + EXPRESSIVE VOCABULARY")),
 ('owls', dict(big="OWLS-II", band=R)),
 ('ablls', dict(big="ABLLS-R", band=R)),
 ('bot', dict(big="BOT-3", band="MOTOR PROFICIENCY")),
 ('toni', dict(big="TONI-4", band="NONVERBAL INTELLIGENCE")),
 ('ptoni', dict(big="PTONI", band=R)),
 ('recs', dict(big="RECOMMENDATIONS", serif="Bank for Psychoed Reports", band="ACCOMMODATIONS + INTERVENTIONS")),
 ('tif', dict(big="TEACHER INPUT", serif="Form for IEPs + Evaluations", band="GEN ED TEACHER FEEDBACK")),
 ('praxis', dict(kicker="SCHOOL PSYCH EXAM", big="PRAXIS 5403", serif="Cheat Sheets", band="ONE-PAGE STUDY GUIDES", topright="STUDY GUIDE")),
]
assert len(SPECS) == 42
if __name__ == "__main__":
    os.makedirs('pins', exist_ok=True)
    names = []
    for i, (k, spec) in enumerate(SPECS, 1):
        whole = k in ('lib', 'iee')
        if k == 'lib':
            p1 = pin.crop_page(M[('lib', 3)], whole=True); p2 = pin.crop_page(M[('lib', 2)], whole=True); y2 = 0.0
        elif (k, 3) in M:
            p1 = pin.crop_page(M[(k, 2)], whole); p2 = pin.crop_page(M[(k, 3)], whole); y2 = 0.0
        else:
            p1 = pin.crop_page(M[(k, 2)]); p2 = p1; y2 = 0.22 if k == 'obs' else 0.5
        name = f"pins/pin{i:02d}-{k}.jpg"
        pin.render(spec, p1, p2, name, yoff2=y2)
        names.append(name)
    print("\n".join(names))
