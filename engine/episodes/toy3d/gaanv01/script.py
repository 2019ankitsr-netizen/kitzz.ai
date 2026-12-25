SERIES='gaanv'
def L(i,t,p=.16,spk='N'):return(i,spk,t,t,1.0,p,i)
LINES=[
 L('h',"मेरे खेत की लौकी इतनी बड़ी थी, कि गाँव में दोपहर को ही अँधेरा हो गया!",.3),
 L('d',"पहले दिन उँगली जितनी, और दूसरे दिन, सीधे भैंस जितनी!"),
 L('m',"तीसरे दिन, मुर्गी उसके ऊपर चढ़ी, और आज तक नीचे नहीं आई।"),
 L('a',"काटने गए, तो आरी टूट गई, और कुल्हाड़ी ने इस्तीफ़ा दे दिया।"),
 L('b',"फिर हमने उसके अंदर, पूरी बारात ठहरा दी।"),
 L('s',"और सब्ज़ी? वो तो आज भी बन रही है!",.25),
 L('k',"चाचा, सच्ची में?",.2,'K'),
 L('y',"एकदम सच! लौकी ना मानो, तो कद्दू वाली सुनाऊँ?",.25),
 L('z',"उस दोस्त को भेजो, जो हर बात में इतना ही फेंकता है। और कहो,",.1)]
PVOICES={'N':("Aman speaks in a funny, boastful, highly animated and exaggerated storytelling voice at a fast pace, full of excitement and natural intonation",0,2),
 'K':("Divya speaks in a sweet, innocent and curious childlike voice at a moderate pace with a high pitch",3,1)}
HOOK=("घर से बड़ी","लौकी!");LABEL="गाँव की गप्पें · एपिसोड 1";SAVE=('a',"सेव कर लो");CTA=("जो सबसे ज़्यादा फेंके","उसे भेजो")
def SFX(T,E):
    d=E('d')-T('d');a=T('a');m=(E('a')-a)*.5
    return [('grow',.0,.7),('boing',.7,.6),('pop',T('d')+.2,.6),('grow',T('d')+d*.5-.1,.8),('boing',T('d')+d*.5+.55,.7),('cluck',T('m')+.6,.8),('cluck',T('m')+3,.7),('saw',a,.7),('snap',a+m*.62,.9),('boing',a+m+.1,.5),('boing',a+m+.6,.5),('pops',T('b')+.2,.4),('pops',T('b')+1.3,.4),('pour',T('s')+.2,.5),('pour',T('s')+1.3,.5),('grow',T('y')+(E('y')-T('y'))*.5,.8),('boom',T('y')+(E('y')-T('y'))*.78,.5)]
