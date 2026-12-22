"""Hospital names on file are in capitals and clipped to fit a form; people pick theirs from a list, so they have to read right."""

import pytest

from hospital_seo import _display_name


@pytest.mark.parametrize("filed, shown", [
    ("NY EYE AND EAR INFIRMARY OF MOUNT SINAI", "NY Eye and Ear Infirmary of Mount Sinai"),
    ("SHARP CORONADO HOSPITAL AND HLTHCR CTR", "Sharp Coronado Hospital and Healthcare Center"),
    ("UC SAN DIEGO HEALTH HILLCREST - HILLCREST MED CTR", "UC San Diego Health Hillcrest - Hillcrest Medical Center"),
    ("CONNECTICUT CHILDRENS MEDICAL CENTER", "Connecticut Children's Medical Center"),
    ("CHILDREN'S HOSPITAL OF ALABAMA", "Children's Hospital of Alabama"),
    ("HARLAN ARH HOSPITAL", "Harlan ARH Hospital"),
    ("LAC/OLIVE VIEW-UCLA MEDICAL CENTER", "LAC/Olive View-UCLA Medical Center"),
    ("HCA-HEALTHONE DBA SWEDISH MEDICAL CENTER", "Swedish Medical Center"),
    ("MOSES H. CONE MEMORIAL HOSPITAL, THE", "Moses H. Cone Memorial Hospital"),
    ("GOOD SAMARITAN HOSPITAL, LP", "Good Samaritan Hospital"),
    ("MC DONOUGH DISTRICT HOSPITAL", "McDonough District Hospital"),
    ("MCLEOD REGIONAL MEDICAL CENTER", "McLeod Regional Medical Center"),
    ("ST VINCENT'S MEDICAL CENTER", "St Vincent's Medical Center"),
    ("MT GRAHAM REGIONAL MEDICAL CENTER", "Mt Graham Regional Medical Center"),
    ("JOHN H STROGER JR HOSPITAL", "John H Stroger Jr Hospital"),
    ("JOHNS HOPKINS ALL CHILDREN'S HOSPITAL", "Johns Hopkins All Children's Hospital"),
    ("88TH MEDICAL GROUP (WRIGHT-PATTERSON AFB)", "88th Medical Group (Wright-Patterson AFB)"),
    ("IU HEALTH UNIVERSITY HOSPITAL", "IU Health University Hospital"),
    ("ED FRASER MEMORIAL HOSPITAL", "Ed Fraser Memorial Hospital"),
    ("Banner Del E. Webb Medical Center", "Banner Del E. Webb Medical Center"),
])
def test_names_read_the_way_the_hospital_writes_them(filed, shown):
    assert _display_name(filed) == shown
    assert _display_name(shown) == shown  # tidying twice changes nothing
