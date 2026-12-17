"""Plain-English names for the procedures we hold hospital prices for, in the order people meet them on a bill.

Hospitals label the same code in their own shorthand ("HEMOGRAM CHARGE ONLY"), so pages use these names instead."""

from __future__ import annotations

_GROUPS = {
    "Emergency and clinic visits": """
99281 ER visit, level 1 (minor)|99282 ER visit, level 2|99283 ER visit, level 3|99284 ER visit, level 4|99285 ER visit, level 5 (most serious)
99291 Critical care, first hour|99292 Critical care, each extra 30 minutes|G0378 Hospital observation, per hour|G0379 Direct admission to observation
G0463 Hospital clinic visit|99202 New patient visit, short|99203 New patient visit, low complexity|99204 New patient visit, moderate complexity|99212 Return visit, short
99213 Return visit, low complexity|99214 Return visit, moderate complexity|99215 Return visit, high complexity|99243 Specialist consultation""",
    "IVs, injections and bedside care": """
96360 IV fluids, first hour|96361 IV fluids, each extra hour|96365 IV medicine, first hour|96366 IV medicine, each extra hour|96367 IV medicine, additional drug
96368 IV medicine given at the same time|96372 Injection in muscle or under skin|96374 IV push, first drug|96375 IV push, each new drug|96376 IV push, same drug again
36415 Blood draw|36416 Finger or heel stick|36430 Blood transfusion|36556 Central line placed|36600 Artery blood draw|51702 Bladder catheter placed
92950 CPR|31500 Emergency breathing tube|94640 Breathing treatment|10060 Abscess drained, simple|10061 Abscess drained, complicated
12001 Stitches, simple, body, small cut|12002 Stitches, simple, body, medium cut|12011 Stitches, simple, face, small cut|12013 Stitches, simple, face, medium cut
90471 Vaccine given|90472 Vaccine given, each extra|90715 Tetanus booster (Tdap)|90686 Flu shot vaccine|G0008 Flu shot given""",
    "CT scans": """
70450 CT head, no contrast|70460 CT head with contrast|70470 CT head, without and with contrast|70486 CT sinuses and face|70491 CT neck with contrast|70496 CT angiogram, head
70498 CT angiogram, neck|71250 CT chest, no contrast|71260 CT chest with contrast|71275 CT angiogram, chest|72125 CT neck spine|72128 CT upper back|72131 CT lower back|72132 CT lower back with contrast
72192 CT pelvis, no contrast|72193 CT pelvis with contrast|73700 CT leg|74150 CT abdomen, no contrast|74160 CT abdomen with contrast|74170 CT abdomen, without and with contrast
74174 CT angiogram, abdomen and pelvis|74176 CT abdomen and pelvis, no contrast|74177 CT abdomen and pelvis with contrast|74178 CT abdomen and pelvis, without and with contrast|75571 Heart calcium scan""",
    "MRI scans": """
70543 MRI face and neck, without and with contrast|70544 MRI angiogram, head|70551 MRI brain, no contrast|70552 MRI brain with contrast|70553 MRI brain, without and with contrast
72141 MRI neck spine, no contrast|72146 MRI upper back, no contrast|72148 MRI lower back, no contrast|72156 MRI neck spine, without and with contrast|72157 MRI upper back, without and with contrast
72158 MRI lower back, without and with contrast|72195 MRI pelvis, no contrast|72197 MRI pelvis, without and with contrast|73218 MRI arm, no contrast|73221 MRI shoulder, elbow or wrist, no contrast
73222 MRI shoulder, elbow or wrist with contrast|73718 MRI leg, no contrast|73720 MRI leg, without and with contrast|73721 MRI knee, hip or ankle, no contrast|73722 MRI knee, hip or ankle with contrast
73723 MRI knee, hip or ankle, without and with contrast|74181 MRI abdomen, no contrast|74183 MRI abdomen, without and with contrast|77047 MRI both breasts, no contrast|77049 MRI both breasts, without and with contrast""",
    "X-rays": """
71045 Chest X-ray, 1 view|71046 Chest X-ray, 2 views|71047 Chest X-ray, 3 views|71048 Chest X-ray, 4 or more views|71100 Rib X-ray, one side|71101 Rib and chest X-ray|70030 Eye X-ray
72040 Neck X-ray, 2 or 3 views|72050 Neck X-ray, 4 or 5 views|72070 Upper back X-ray|72100 Lower back X-ray, 2 or 3 views|72110 Lower back X-ray, 4 or more views|73030 Shoulder X-ray
73080 Elbow X-ray|73110 Wrist X-ray|73130 Hand X-ray|73140 Finger X-ray|73502 Hip X-ray|73560 Knee X-ray, 1 or 2 views|73562 Knee X-ray, 3 views|73564 Knee X-ray, 4 or more views
73590 Lower leg X-ray|73610 Ankle X-ray|73630 Foot X-ray|74018 Belly X-ray, 1 view|74019 Belly X-ray, 2 views|74022 Belly and chest X-ray series""",
    "Ultrasounds and mammograms": """
76536 Ultrasound, neck or thyroid|76641 Ultrasound, breast, complete|76642 Ultrasound, breast, limited|76700 Ultrasound, abdomen, complete|76705 Ultrasound, abdomen, limited|76770 Ultrasound, kidneys, complete
76775 Ultrasound, kidneys, limited|76805 Pregnancy ultrasound, after 14 weeks|76811 Pregnancy ultrasound, detailed|76815 Pregnancy ultrasound, limited|76816 Pregnancy ultrasound, follow-up|76817 Pregnancy ultrasound, vaginal
76830 Ultrasound, vaginal|76856 Ultrasound, pelvis|76870 Ultrasound, scrotum|76882 Ultrasound, arm or leg, limited|93880 Ultrasound, neck arteries|93970 Ultrasound for clots, both legs or arms|93971 Ultrasound for clots, one side
93975 Ultrasound, belly blood flow, complete|93976 Ultrasound, belly blood flow, limited|93922 Leg circulation test|93925 Ultrasound, leg arteries|77063 3D screening mammogram, add-on|77065 Diagnostic mammogram, one breast
77066 Diagnostic mammogram, both breasts|77067 Screening mammogram|77080 Bone density scan""",
    "Heart, lung and sleep tests": """
93000 EKG, full service|93005 EKG tracing|93010 EKG reading by a doctor|93015 Stress test, full service|93017 Stress test tracing|93224 Heart monitor, up to 2 days, full service|93225 Heart monitor, hookup|93226 Heart monitor, scan
93270 Heart event monitor, hookup|93303 Heart ultrasound, birth defect|93306 Heart ultrasound, complete|93308 Heart ultrasound, limited|93312 Heart ultrasound through the throat|93350 Stress heart ultrasound|93351 Stress heart ultrasound with monitoring
78451 Nuclear stress test, one study|78452 Nuclear stress test, rest and stress|93798 Heart rehab session|94010 Breathing test|94060 Breathing test before and after medicine|94726 Lung volume test|94729 Lung gas transfer test|94761 Oxygen level checks
95806 Home sleep study|95810 Sleep study|95811 Sleep study with CPAP|95816 EEG, awake and drowsy|95819 EEG, awake and asleep|95886 Muscle nerve test, full limb|95910 Nerve conduction, 7 or 8 studies""",
    "Nuclear scans and cancer treatment": """
78226 Gallbladder nuclear scan|78306 Whole-body bone scan|78815 PET scan with CT|77301 Radiation treatment plan (IMRT)|77385 Radiation treatment (IMRT), simple|77386 Radiation treatment (IMRT), complex|77412 Radiation treatment, complex|77427 Radiation treatment management""",
    "Blood and urine tests": """
80048 Basic metabolic panel|80050 General health panel|80051 Electrolyte panel|80053 Comprehensive metabolic panel|80055 Pregnancy blood panel|80061 Cholesterol panel|80069 Kidney function panel|80074 Hepatitis panel|80076 Liver function panel
80305 Drug screen, simple|80307 Drug screen, lab machine|G0480 Drug test, confirmed, 1 to 7 classes|81001 Urinalysis, automated with microscope|81002 Urinalysis, manual|81003 Urinalysis, automated|81025 Urine pregnancy test
82043 Urine albumin|82150 Amylase|82248 Bilirubin, direct|82270 Stool blood test, 3 samples|82274 Stool blood test (FIT)|82306 Vitamin D|82550 CK (muscle enzyme)|82553 CK-MB (heart enzyme)|82565 Creatinine, blood|82570 Creatinine, urine
82607 Vitamin B12|82670 Estradiol|82728 Ferritin|82746 Folic acid|82803 Blood gases|82947 Blood sugar|82962 Blood sugar, fingerstick|82977 GGT (liver enzyme)|83001 FSH hormone|83002 LH hormone|83036 A1c (diabetes)|83540 Iron
83550 Iron binding capacity|83605 Lactic acid|83615 LDH|83690 Lipase|83735 Magnesium|83880 BNP (heart failure test)|83970 Parathyroid hormone|84075 Alkaline phosphatase|84100 Phosphorus|84132 Potassium|84145 Procalcitonin|84146 Prolactin
84153 PSA (prostate)|G0103 PSA screening (prostate)|84156 Protein, urine|84166 Protein pattern, urine|84295 Sodium|84300 Sodium, urine|84402 Testosterone, free|84403 Testosterone, total|84436 Thyroxine (T4), total|84439 Thyroxine (T4), free
84443 TSH (thyroid)|84450 AST (liver enzyme)|84460 ALT (liver enzyme)|84480 T3, total|84481 T3, free|84484 Troponin (heart attack test)|84520 BUN (kidney)|84550 Uric acid|84702 Pregnancy hormone, level|84703 Pregnancy hormone, yes or no
85007 Blood cell count by eye|85014 Hematocrit|85018 Hemoglobin|85025 Complete blood count with differential|85027 Complete blood count|85045 Reticulocyte count|85060 Blood smear review|85379 D-dimer (clot test)|85610 Clotting time (PT/INR)
85651 Sed rate, manual|85652 Sed rate, automated|85730 Clotting time (PTT)|86038 ANA (autoimmune)|86140 C-reactive protein|86141 C-reactive protein, high sensitivity|86431 Rheumatoid factor|86592 Syphilis test|86703 HIV test|86780 Syphilis antibody
86803 Hepatitis C antibody|86850 Blood antibody screen|86900 Blood type (ABO)|86901 Blood type (Rh)|87340 Hepatitis B antigen|88142 Pap test|88175 Pap test, automated""",
    "Infection tests and lab samples": """
87040 Blood culture|87070 Bacteria culture|87077 Bacteria identified|87081 Bacteria screening culture|87086 Urine culture|87088 Urine culture, bacteria identified|87186 Antibiotic sensitivity test|87389 HIV antigen and antibody test
87480 Yeast test (DNA)|87491 Chlamydia test|87591 Gonorrhea test|87624 HPV test|87635 COVID-19 test (PCR)|87637 COVID-19, flu and RSV test|87651 Strep test (DNA)|87804 Flu test, rapid|87807 RSV test, rapid|87880 Strep test, rapid
88304 Tissue exam, simple|88305 Tissue exam, standard biopsy|88307 Tissue exam, complex|88312 Special stain, infection|88342 Special stain, antibody""",
    "Therapy and counseling": """
92507 Speech therapy session|92610 Swallowing evaluation|96127 Short mental health questionnaire|97110 Therapeutic exercise, 15 minutes|97112 Balance and movement training, 15 minutes|97116 Walking training, 15 minutes
97140 Hands-on therapy, 15 minutes|97161 Physical therapy evaluation, simple|97162 Physical therapy evaluation, moderate|97163 Physical therapy evaluation, complex|97530 Functional activities, 15 minutes|97535 Self-care training, 15 minutes
97597 Wound cleaning|G0283 Electrical stimulation|90791 Mental health evaluation|90792 Mental health evaluation with medical care|90832 Therapy session, 30 minutes|90834 Therapy session, 45 minutes|90837 Therapy session, 60 minutes|90853 Group therapy""",
    "Colonoscopy, scopes and digestive": """
43235 Upper endoscopy|43239 Upper endoscopy with biopsy|43246 Feeding tube placed by scope|43249 Upper endoscopy with stretching|45378 Colonoscopy|45380 Colonoscopy with biopsy|45384 Colonoscopy, polyp removed by forceps|45385 Colonoscopy, polyp removed by snare
45390 Colonoscopy, large polyp removed|G0105 Screening colonoscopy, high risk|G0121 Screening colonoscopy|46221 Hemorrhoid banding|31231 Nose scope|31575 Throat scope""",
    "Surgery": """
47562 Gallbladder removal|47563 Gallbladder removal with X-ray|44970 Appendix removal|49505 Groin hernia repair|49585 Belly button hernia repair|49591 Belly hernia repair, small|49593 Belly hernia repair, medium|49650 Groin hernia repair, keyhole
43644 Gastric bypass|43775 Gastric sleeve|27446 Partial knee replacement|27447 Knee replacement|27130 Hip replacement|27236 Broken hip repair|23472 Shoulder replacement|23412 Rotator cuff repair, open|29827 Rotator cuff repair, keyhole
29823 Shoulder cleanup, keyhole|29876 Knee lining removal, keyhole|29880 Knee meniscus surgery, both sides|29881 Knee meniscus surgery|29888 ACL repair|25609 Broken wrist repair|26055 Trigger finger release|28296 Bunion surgery|64721 Carpal tunnel release
22551 Neck fusion|22558 Lower back fusion, front|22612 Lower back fusion, back|22630 Lower back fusion, between bones|22633 Lower back fusion, combined|63030 Herniated disc surgery|63047 Spinal pressure relief surgery
66984 Cataract surgery|66821 Laser after cataract surgery|42820 Tonsils and adenoids removed, under 12|42821 Tonsils and adenoids removed, 12 and over|42826 Tonsils removed, 12 and over|69436 Ear tubes|30520 Deviated septum repair|31255 Sinus surgery
19081 Breast biopsy, X-ray guided|19083 Breast biopsy, ultrasound guided|19120 Breast lump removal|19301 Partial mastectomy|19303 Mastectomy|38505 Lymph node needle biopsy|10005 Needle biopsy, ultrasound guided|60100 Thyroid needle biopsy|60240 Thyroid removal
11042 Wound cleaning, deep|11102 Skin biopsy, shave|11104 Skin biopsy, punch|17000 Skin spot removed, first|17110 Warts removed|11400 Skin growth removed|11730 Toenail removal|11750 Toenail removal, permanent
50590 Kidney stone shock treatment|52000 Bladder scope|52332 Ureter stent placed|52352 Kidney stone removed by scope|52356 Kidney stone laser removal with stent|55250 Vasectomy|55700 Prostate biopsy|54161 Circumcision""",
    "Pregnancy, birth and women's health": """
59000 Amniocentesis|59025 Baby heart monitoring (non-stress test)|59400 Pregnancy and vaginal birth, doctor's package|59409 Vaginal birth|59410 Vaginal birth with aftercare|59510 Pregnancy and C-section, doctor's package|59514 C-section
59812 Miscarriage treatment|59820 Missed miscarriage treatment|57288 Bladder sling surgery|57454 Cervix exam with biopsy|58100 Uterus lining biopsy|58300 IUD placed|58558 Uterus scope with biopsy or polyp removal
58571 Hysterectomy, keyhole|58573 Hysterectomy, keyhole, large uterus|58661 Ovaries or tubes removed, keyhole|58662 Endometriosis surgery, keyhole|58671 Tubes tied with clips""",
    "Pain injections": """
20552 Trigger point injection|20605 Joint injection, medium joint|20610 Joint injection, shoulder, hip or knee|27096 Sacroiliac joint injection|62321 Neck or upper back epidural|62323 Lower back epidural
64483 Lower back nerve root injection|64493 Lower back joint injection|64635 Lower back nerve burning""",
    "Heart and blood vessel procedures": """
33208 Pacemaker, two leads|33249 Defibrillator placed|33361 Heart valve replaced through artery (TAVR)|35476 Vein opened with balloon|36561 Chemo port placed|36569 PICC line placed|36573 PICC line placed with imaging|36589 Central line removed
37226 Leg artery stent|37241 Vein blocked off|92920 Heart artery balloon|92928 Heart stent|92960 Heart shock to fix rhythm|93452 Left heart catheterization|93455 Heart bypass artery X-ray|93458 Heart catheterization with artery X-ray|93460 Right and left heart catheterization
93653 Heart rhythm ablation|93656 Atrial fibrillation ablation|90935 Dialysis session|90999 Dialysis, other""",
    "Anesthesia": """
00300 Anesthesia, head or neck surgery|00740 Anesthesia, upper scope|00810 Anesthesia, colon scope|01996 Daily epidural management""",
}

GROUP_OF: dict[str, str] = {}
NAMES: dict[str, str] = {}
for _group, _text in _GROUPS.items():
    for _entry in _text.replace("\n", "|").split("|"):
        _code, _, _name = _entry.strip().partition(" ")
        if _code:
            NAMES[_code] = _name
            GROUP_OF[_code] = _group

GROUPS = list(_GROUPS)


def plain_name(code: str, fallback: str | None = None) -> str:
    return NAMES.get(code) or fallback or code
