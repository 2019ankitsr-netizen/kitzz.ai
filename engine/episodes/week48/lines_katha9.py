"""Dev Katha · Ep 9 · "Aasmaan ka wo taara jo kabhi nahi hilta, wo kaun hai?" (Dhruv) — voice + Hindi caption lines.
Story (Vishnu Purana 1.11-12, Bhagavata Purana Canto 4, ch. 8-9): King Uttanapada has two queens, Suniti (mother of Dhruva) and the
favoured Suruchi (mother of Uttama). Five-year-old Dhruva tries to sit on his father's lap; Suruchi pulls him away and taunts him
that only by worshipping the Lord could he earn that place. Suniti tells him to take refuge in Vishnu. Narada meets him, tests
his resolve, then gives the mantra "Om Namo Bhagavate Vasudevaya" and sends him to Madhuvan on the Yamuna. Dhruva's tapasya grows
harsher (fruit, then leaves, then only air, standing on one foot) until the worlds tremble. Vishnu appears and touches his cheek
with the conch; he grants Dhruva a fixed abode (Dhruvaloka) around which the stars revolve: the Pole Star, Dhruva Tara.
Script trimmed to fit 40-60 s (Suniti/Suruchi intro and the taunt merged). No festival this episode: the closing card is "find Dhruv Tara in the north sky tonight" (the two Saptarishi pointer stars line
up with it). Checked 24 Dec 2026 (Wikipedia: Dhruva). Phrased "कथा के अनुसार / मान्यता है"."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Line

V = os.environ.get("KATHA_VOICE", "parler:Rohit:tense")
HOOK_SAY = "आसमान का वो तारा, जो कभी अपनी जगह नहीं हिलता, वो कौन है?"
HOOK_CAP = "आसमान का वो तारा जो कभी अपनी जगह नहीं हिलता, वो कौन है?"
KATHA9 = [
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="hook", sfx="dingdong", gap=.25),
    Line(V, "कथा के अनुसार, राजा उत्तानपाद को, | छोटी रानी सुरुचि ज़्यादा प्यारी थीं।", "कथा के अनुसार, राजा उत्तानपाद को छोटी रानी सुरुचि ज़्यादा प्यारी थीं।", lang="hi", tag="family", sfx="whoosh"),
    Line(V, "एक दिन, पाँच साल का ध्रुव, पिता की गोद में बैठने आया, | तो सुरुचि ने उसे हटा दिया, और बोलीं, भगवान से माँगो!", "एक दिन 5 साल का ध्रुव पिता की गोद में बैठने आया… तो सुरुचि ने उसे हटा दिया और बोलीं: भगवान से माँगो!", lang="hi", tag="push", sfx="hit", drop=True),
    Line(V, "रोता हुआ ध्रुव, माँ सुनीति के पास गया। | माँ बोलीं, भगवान विष्णु ही, सच्चा सहारा हैं।", "रोता हुआ ध्रुव माँ सुनीति के पास गया। माँ बोलीं: भगवान विष्णु ही सच्चा सहारा हैं।", lang="hi", tag="mother", sfx="chime"),
    Line(V, "रास्ते में, नारद मुनि मिले, | पर ध्रुव, लौटने को तैयार नहीं हुए।", "रास्ते में नारद मुनि मिले… पर ध्रुव लौटने को तैयार नहीं हुए।", lang="hi", tag="narada", sfx="whoosh"),
    Line(V, "तब नारद ने मंत्र दिया, ओम नमो भगवते वासुदेवाय। | और मधुवन में, ध्रुव ने तप शुरू किया।", "तब नारद ने मंत्र दिया: ॐ नमो भगवते वासुदेवाय। और मधुवन में ध्रुव ने तप शुरू किया।", lang="hi", tag="mantra", sfx="chime"),
    Line(V, "पहले फल, फिर पत्ते, फिर सिर्फ़ हवा। | एक पैर पर खड़े ध्रुव के तप से, तीनों लोक काँप उठे!", "पहले फल, फिर पत्ते, फिर सिर्फ़ हवा। एक पैर पर खड़े ध्रुव के तप से तीनों लोक काँप उठे!", lang="hi", tag="tapas", sfx="hit"),
    Line(V, "तब प्रकट हुए, भगवान विष्णु! | उन्होंने अपने शंख से, ध्रुव का गाल छुआ।", "तब प्रकट हुए भगवान विष्णु! उन्होंने अपने शंख से ध्रुव का गाल छुआ।", lang="hi", tag="vishnu", sfx="chime"),
    Line(V, "मान्यता है, विष्णु ने ध्रुव को, अटल स्थान दिया, | जिसके चारों ओर, तारे घूमते हैं। ध्रुव तारा!", "मान्यता है, विष्णु ने ध्रुव को अटल स्थान दिया जिसके चारों ओर तारे घूमते हैं। ध्रुव तारा!", lang="hi", tag="boon", sfx="dingdong"),
    Line(V, "आज रात, उत्तर दिशा में, सप्तर्षि की सीध में देखो, | वही है, ध्रुव तारा।", "आज रात उत्तर दिशा में, सप्तर्षि की सीध में देखो… वही है ध्रुव तारा।", lang="hi", tag="date", sfx="chime"),
    Line(V, "ये कहानी, उस ज़िद्दी दोस्त को भेजो, जो कभी हार नहीं मानता, | और पूछना,", "ये कहानी उस ज़िद्दी दोस्त को भेजो जो कभी हार नहीं मानता… और पूछना,", lang="hi", tag="cta", sfx="pop", gap=.15),
    Line(V, HOOK_SAY, HOOK_CAP, lang="hi", tag="loop", gap=.05),
]
