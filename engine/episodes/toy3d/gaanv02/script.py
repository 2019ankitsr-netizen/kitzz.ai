SERIES='gaanv'
def L(i,t,p=.16,spk='N'):return(i,spk,t,t,1.0,p,i)
LINES=[
 L('h',"इतनी ठंड पड़ी, कि मेरी आवाज़, मुँह से निकलते ही, बर्फ़ बन गई!",.3),
 L('d',"मैंने बोला नमस्ते, और नमस्ते बर्फ़ बनकर, सीधा मेरे पैर पर गिरा!"),
 L('m',"चाय का कुल्हड़ उल्टा किया, पर चाय नीचे गिरी ही नहीं!"),
 L('a',"पूरे गाँव की बातें जम गईं, और हम बोरियों में भरते गए!"),
 L('b',"फिर आई गर्मी, और सारी बातें, एक साथ पिघलने लगीं!"),
 L('c',"पूरा गाँव सुन रहा था, किसने किसके बारे में क्या बोला था।"),
 L('s',"तभी मेरी बात पिघली, कि लौकी तो मैंने ही चुराई थी!",.25),
 L('k',"चाचा जी, ये बात सच्ची है क्या?",.2,'K'),
 L('y',"अरे नहीं नहीं! वो तो, मेरी भैंस ने बोला था!",.25),
 L('z',"उस दोस्त को भेजो, जो नहाने के नाम से ही काँप जाता है। और कहो,",.1)]
PVOICES={'N':("Aman speaks in a funny, boastful, highly animated and exaggerated storytelling voice at a fast pace, full of excitement and natural intonation",0,2),
 'K':("Divya speaks in a sweet, innocent and curious childlike voice at a slow pace with very clear pronunciation and a high pitch",3,1)}
HOOK=("आवाज़ भी","जम गई!");LABEL="गाँव की गप्पें · एपिसोड 2";SAVE=('a',"सेव कर लो");CTA=("जो नहाने से डरे","उसे भेजो")
def SFX(T,E):
    d=lambda i:E(i)-T(i);a=T('a');b=T('b');c=T('c');s=T('s')
    return [('shiver',.0,.5),('freeze',d('h')*.62,.7),('freeze',T('d')+d('d')*.3,.6),('icedrop',T('d')+d('d')*.8,.9),('boing',T('d')+d('d')*.86,.6),
     ('creak',T('m')+.5,.4),('icedrop',T('m')+d('m')*.8,.4)]+[('icedrop',a+.3+i*.5,.45) for i in range(int(d('a')/.5))]+[
     ('birds',b,.5),('drips',b+d('b')*.45,.7),('pops',c+.2,.35),('drips',c+.8,.5),('pops',c+2.0,.3),('drips',s+.3,.6),('magic',s+d('s')*.35,.4),('boing',E('s')-.3,.7),
     ('moo',T('y')+d('y')*.8,.55),('shiver',T('z')+.2,.45)]
