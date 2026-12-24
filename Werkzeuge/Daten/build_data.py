import json,re,math,os,sys
OUT='/home/user/HeikesMaerchenhof/Assets/_Project/Resources/Data/'
os.makedirs(OUT,exist_ok=True)
def dump(n,o): json.dump(o,open(OUT+n+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
rd=lambda x: int(round(x))
def nice(x):
    if x<50: return max(1,rd(x))
    if x<300: return rd(x/5)*5
    if x<2000: return rd(x/10)*10
    return rd(x/50)*50
def cprice(m): return 4+1.6*m**.62
items=[]; IT={}
def item(id,name,cat,price,level,text,plural=None):
    d=dict(id=id,name=name,plural=plural or name,category=cat,price=rd(price),level=level,text=text); items.append(d); IT[id]=d
# ---------------------------------------------------------------- Pflanzen
C='''walderdbeere|Walderdbeere|Walderdbeeren|1|45|b|Klein, süß und voller Sommer. Mit ihr fängt im Erdbeertal alles an.
weizen|Weizen|Weizen|1|90||Goldene Ähren für Brot, Kuchen und zufriedene Hühner.
salat|Salat|Salatköpfe|2|180||Knackig, grün und immer ein bisschen gut gelaunt.
karotte|Karotte|Karotten|2|240||Leuchtet sogar unter der Erde. Kaninchen schwören darauf.
radieschen|Radieschen|Radieschen|3|300||Außen rund und rot, innen ein kleiner Frechdachs.
klee|Klee|Klee|3|360||Wer lange genug hinschaut, findet immer ein Blatt mehr.
hafer|Hafer|Hafer|4|480||Raschelt so schön, dass man darüber einschlafen könnte.
sonnenblume|Sonnenblume|Sonnenblumen|4|600||Dreht den Kopf stets dorthin, wo es warm ist.
tulpe|Tulpe|Tulpen|5|720||Ein Frühlingsgruß, der sich nie vordrängelt.
kamille|Kamille|Kamille|6|900||Tröstet Bäuche, Herzen und müde Müller.
himbeere|Himbeere|Himbeeren|6|1200|b|Weich wie ein Kissen und morgens voller Tautropfen.
kartoffel|Kartoffel|Kartoffeln|7|1500||Bescheiden, freundlich und zu fast allem zu gebrauchen.
tomate|Tomate|Tomaten|8|1800||Hat den ganzen Tag Sonne getankt, und das schmeckt man.
mais|Mais|Maiskolben|9|2400||Jeder Kolben trägt eine Goldkette aus Körnern.
lavendel|Lavendel|Lavendel|10|3000||Duftet nach Abendruhe und frisch bezogenen Betten.
kuerbis|Kürbis|Kürbisse|11|3600||Der gemütlichste Bewohner des ganzen Gartens.
mondbeere|Mondbeere|Mondbeeren|12|3600|bm|Sie schimmert silbern, weil sie nachts gelernt hat zu reifen.
pfefferminze|Pfefferminze|Pfefferminze|13|2700||Einmal schnuppern, und die Welt ist wieder frisch.
blaubeere|Blaubeere|Blaubeeren|14|4500|b|Färbt Finger, Zungen und gute Laune blau.
sternenblume|Sternenblume|Sternenblumen|15|5400|m|In jeder Blüte steckt der Rest eines Wunsches.
vergissmeinnicht|Vergissmeinnicht|Vergissmeinnicht|16|4800||Wächst am liebsten dort, wo jemand an jemanden denkt.
honigklee|Honigklee|Honigklee|17|5400|m|Die Bienen tanzen vor Freude, wenn er aufgeht.
rose|Rose|Rosen|18|7200||Rosalies Lieblingsblume. Sie weiß es und ist sehr stolz darauf.
kristallmohn|Kristallmohn|Kristallmohn|19|7200|m|Seine Tautropfen klingen, wenn der Wind sie anstupst.
wassermelone|Wassermelone|Wassermelonen|20|9000||Ein grüner Schatz mit rosarotem Sommer darin.
gluehkuerbis|Glühkürbis|Glühkürbisse|21|9000|m|Leuchtet von innen. Eine Laterne, die man essen kann.
gold_erdbeere|Golderdbeere|Golderdbeeren|21|10800|b|Schmeckt, als hätte jemand die Morgensonne eingezuckert.
goldene_erdbeere|Die Goldene Erdbeere|Goldene Erdbeeren|24|1800|bms|Sie blüht nur dort, wo Menschen miteinander lachen.
pfingstrose|Pfingstrose|Pfingstrosen|25|10800||So viele Blütenblätter wie Komplimente, die man ihr macht.
traumweizen|Traumweizen|Traumweizen|26|9000|m|Wer daneben einnickt, träumt vom Fliegen.
wolkenwolle|Wolkenwolle|Wolkenwolle|28|12600|m|Kleine Wolken, die beschlossen haben, sesshaft zu werden.
feenorchidee|Feenorchidee|Feenorchideen|30|14400|m|Feen benutzen sie als Hut. Nur sonntags.
regenbogentulpe|Regenbogentulpe|Regenbogentulpen|30|12600|m|Sie konnte sich nicht für eine Farbe entscheiden. Zum Glück.
mondlilie|Mondlilie|Mondlilien|34|16200|m|Öffnet sich erst, wenn der erste Stern Guten Abend sagt.
sonnenmelone|Sonnenmelone|Sonnenmelonen|35|18000|m|Man sollte sie nicht zu lange ansehen. Sie wird sonst verlegen.
zauberlavendel|Zauberlavendel|Zauberlavendel|42|21600|m|Sein Duft vertreibt den dichtesten Nebel.'''
crops=[]
for l in C.split('\n'):
    i,n,pl,lv,s,f,t=l.split('|'); lv=int(lv); s=int(s); m=s/60; p=cprice(m)*(1.12 if 'm' in f else 1)
    st='s' in f
    if st: p=250
    crops.append(dict(id=i,name=n,plural=pl,level=lv,seconds=s,seedCost=0 if st else max(1,rd(p*(.45 if lv<4 else .6))),ep=25 if st else rd(2+1.15*m**.60),yieldAmount=1 if st else 4,berry='b' in f,magic='m' in f,storyOnly=st,text=t))
    item(i,n,'feld',p,lv,t,pl)
dump('crops',dict(crops=crops)); CR={c['id']:c for c in crops}
# ---------------------------------------------------------------- Baeume
T='''apfelbaum|Apfelbaum|apfel|Apfel|Äpfel|4|30|260|Trägt unermüdlich und freut sich über jeden Besuch.
kirschbaum|Kirschbaum|kirsche|Kirsche|Kirschen|6|40|420|Im Frühling ein Blütenmeer, danach ein Wettspucken.
birnbaum|Birnbaum|birne|Birne|Birnen|8|50|640|Seine Früchte kichern, wenn man sie pflückt.
walnussbaum|Walnussbaum|walnuss|Walnuss|Walnüsse|10|60|900|Weise, knorrig und ein guter Zuhörer.
pflaumenbaum|Pflaumenbaum|pflaume|Pflaume|Pflaumen|11|60|1100|Blau bereift wie ein Morgen im September.
haselnuss|Haselnussstrauch|haselnuss|Haselnuss|Haselnüsse|13|70|1500|Eichhörnchen führen über ihn genau Buch.
honiglinde|Honiglinde|lindenbluete|Lindenblüte|Lindenblüten|14|75|1800|Summt im Sommer ganz von allein.
erdbeerbaum|Erdbeerbaum|baumerdbeere|Baumerdbeere|Baumerdbeeren|16|80|2300|Ja, es gibt ihn wirklich. Nur im Erdbeertal.
orangenbaum|Orangenbaum|orange|Orange|Orangen|19|90|3100|Hat die Sonne eingeladen, über Nacht zu bleiben.
sternenkirsche|Sternkirschbaum|sternkirsche|Sternkirsche|Sternkirschen|20|100|3600|Bei jeder Sternschnuppe wächst ihm eine Kirsche mehr.
zauberholunder|Zauberholunder|holunderbeere|Holunderbeere|Holunderbeeren|22|100|4300|Unter ihm wohnen, so sagt man, die besten Ideen.
pfirsichbaum|Pfirsichbaum|pfirsich|Pfirsich|Pfirsiche|23|110|4800|Seine Früchte tragen einen Pelz, falls es kühl wird.
goldapfelbaum|Goldapfelbaum|goldapfel|Goldapfel|Goldäpfel|27|130|6500|Ein Apfel wie ein kleiner Sonnenaufgang.
silbermandel|Silbermandelbaum|silbermandel|Silbermandel|Silbermandeln|33|150|9500|Seine Blätter klingen im Wind wie winzige Glöckchen.'''
trees=[]
for l in T.split('\n'):
    i,n,f,fn,fp,lv,mi,c,t=l.split('|'); lv=int(lv); mi=int(mi)
    trees.append(dict(id=i,name=n,level=lv,cost=int(c),fruit=f,amount=4,seconds=mi*60,growSeconds=600 if lv<10 else 1800,ep=rd(4+1.5*mi**.6),text=t)); item(f,fn,'obst',cprice(mi)*1.05,lv,'Frisch gepflückt vom '+(n if not n.endswith('strauch') else n)+'.' if i!='honiglinde' else 'Frisch gepflückt von der Honiglinde.',fp)
dump('trees',dict(trees=trees)); TR={t['id']:t for t in trees}
# ---------------------------------------------------------------- Tiere
A='''huhn|Hühnerstall|Huhn|Hühner|ei|Ei|Eier|futter_koerner|2|5|120|Sie gackern über alles, am liebsten über sich selbst.|Noch warm und mit Stolz gelegt.|Das Huhn plustert sich vor Freude auf.
kaninchen|Kaninchenbau|Kaninchen|Kaninchen|flauschwolle|Flauschwolle|Flauschwolle|futter_klee|4|12|280|Weiche Ohren, schnelle Nasen und ein Bau voller Geheimnisse.|So weich, dass man sie kaum spürt.|Das Kaninchen wackelt mit der Nase.
kuh|Kuhstall|Kuh|Kühe|milch|Milch|Milch|futter_heu|5|15|520|Große Augen, großes Herz, große Milchkanne.|Frisch, sahnig und mit einem Muh dazu.|Die Kuh stupst dich sanft mit der Nase an.
ente|Ententeich|Ente|Enten|entenfeder|Entenfeder|Entenfedern|futter_koerner|6|20|680|Kopf unter Wasser, Schwänzchen in die Höh!|Leicht wie ein guter Gedanke.|Die Ente schnattert dir ein Geheimnis zu.
biene|Bienenstock|Biene|Bienen|honig|Honig|Honig|futter_blueten|8|25|980|Ein kleines, summendes Königreich.|Flüssiges Gold aus tausend Blüten.|Die Bienen tanzen eine Runde um deinen Kopf.
ziege|Ziegengehege|Ziege|Ziegen|ziegenmilch|Ziegenmilch|Ziegenmilch|futter_klee|9|30|1300|Klettern auf alles, auch auf Dinge, die dafür nicht gedacht sind.|Mild, frisch und ein kleines bisschen frech.|Die Ziege knabbert zärtlich an deiner Schleife.
schaf|Schafweide|Schaf|Schafe|schafwolle|Schafwolle|Schafwolle|futter_heu|11|40|1900|Wandernde Wolken mit sehr ruhigem Gemüt.|Warm, wollig und voller Winterträume.|Das Schaf seufzt zufrieden: „Mäh.“
schwein|Schweinestall|Schwein|Schweine|trueffel|Trüffel|Trüffel|futter_ruebe|13|45|2600|Feinschmecker mit Ringelschwanz und Schlammpackung.|Eine Kostbarkeit, erschnüffelt mit rosa Nase.|Das Schwein grunzt vor Glück.
eule|Märchen-Eulenbaum|Eule|Eulen|sternenfeder|Sternenfeder|Sternenfedern|futter_stern|15|60|3500|Sie kennen jedes Märchen, auch die, die noch keiner erzählt hat.|Wer sie ans Ohr hält, hört die Nacht flüstern.|Die Eule schließt ganz langsam beide Augen.
pony|Pony-Koppel|Pony|Ponys|glueckshufeisen|Glückshufeisen|Glückshufeisen|futter_ruebe|17|75|4600|Kleine Hufe, große Abenteuer.|Bringt Glück, wenn man es verschenkt.|Das Pony schnaubt dir warm in die Hand.
igel|Igelburg|Igel|Igel|waldpilz|Waldpilz|Waldpilze|futter_ruebe|20|80|6000|Außen stachelig, innen butterweich.|Heimlich gesammelt, stolz überreicht.|Der Igel rollt sich auf und lächelt.
schwan|Schwanensee|Schwan|Schwäne|schwanenfeder|Schwanenfeder|Schwanenfedern|futter_koerner|26|90|9000|Sie gleiten so leise, dass sogar das Wasser lauscht.|Rein wie der erste Schnee.|Der Schwan neigt würdevoll den Kopf.
alpaka|Alpaka-Wiese|Alpaka|Alpakas|alpakawolle|Alpakawolle|Alpakawolle|futter_heu|30|100|12000|Die Frisur sitzt immer. Fast immer.|Weicher als ein Sonntagmorgen.|Das Alpaka summt leise vor sich hin.
einhorn|Einhornhain|Einhorn|Einhörner|regenbogenstaub|Regenbogenstaub|Regenbogenstaub|futter_stern|34|150|17000|Sie kommen nur zu Menschen, die noch staunen können.|Ein Hauch davon, und alles glitzert.|Das Einhorn legt seinen Kopf an deine Schulter.'''
animals=[]
for l in A.split('\n'):
    i,st,n,pl,p,pn,pp,fe,lv,mi,c,t,pt,pet=l.split('|'); lv=int(lv); mi=int(mi)
    animals.append(dict(id=i,name=n,plural=pl,stable=st,level=lv,cost=int(c),product=p,amount=2,feed=fe,seconds=mi*60,ep=rd(4+1.7*mi**.6),text=t,petText=pet)); item(p,pn,'tier',cprice(mi)*1.9,lv,pt,pp)
dump('animals',dict(animals=animals)); AN={a['id']:a for a in animals}
item('hofmist','Hof-Mist','besonderes',6,1,'Riecht nach Arbeit und wirkt Wunder: Pflanzen reifen damit schneller.')
item('feenduenger','Feen-Dünger','besonderes',90,1,'Eine Prise davon, und die Pflanze ist sofort reif.')
item('zaubergiesskanne','Zaubergießkanne','besonderes',120,1,'Ein Guss daraus verdoppelt die nächste Ernte.','Zaubergießkannen')
# ---------------------------------------------------------------- Werkstuben + Rezepte
W='''muehle|Windmühle|2|0|Mahlt Futter für alle Tiere und klappert dabei gemütlich.|230
ws_marmelade|Erdbeer-Marmeladenküche|4|1|Hier blubbert der Sommer im Kupferkessel.|300
ws_baeckerei|Dorf-Bäckerei|4|2|Der Duft weckt das ganze Tal, sogar Fridolin.|380
ws_kaeserei|Hof-Käserei|7|3|Kühl, sauber und voller runder Schätze.|950
ws_binderei|Blumen- & Kranzbinderei|10|4|Bänder, Blüten und sehr viel Fingerspitzengefühl.|1700
ws_teestube|Kräuter-Teestube|14|5|Ein Plätzchen, an dem die Zeit gern sitzen bleibt.|3000
ws_strickstube|Kuschel-Strickstube|18|6|Zwei rechts, zwei links, und der Winter kann kommen.|5200
ws_kerzen|Kerzenzieherei|22|7|Hier wird Licht für dunkle Abende gemacht.|7800'''
workshops=[dict(id=i,name=n,level=int(l),cost=int(c),text=t) for i,n,l,_,t,c in (x.split('|') for x in W.split('\n'))]
R='''futter_koerner|muehle|Körnerfutter|2|2|weizen 2|3|Hühner, Enten und Schwäne picken es am liebsten.
futter_klee|muehle|Kleefutter|4|3|klee 2|3|Frisch und saftig für Kaninchen und Ziegen.
futter_heu|muehle|Heu-Mischung|5|4|hafer 2,klee 1|3|Duftet nach Sommerwiese. Für Kühe, Schafe und Alpakas.
futter_blueten|muehle|Blütenschmaus|8|5|sonnenblume 1|3|Ein Festessen für fleißige Bienen.
futter_ruebe|muehle|Rübchen-Mix|11|6|karotte 2|3|Knackig! Für Schweine, Ponys und Igel.
futter_stern|muehle|Sternenfutter|15|12|mondbeere 1,sternenblume 1|3|Glitzert im Napf. Für Eulen und Einhörner.
erdbeermarmelade|ws_marmelade|Erdbeermarmelade|4|5|walderdbeere 3|1|Ein Löffel davon, und der Tag fängt noch einmal von vorn an.
apfelmus|ws_marmelade|Apfelmus|5|10|apfel 3|1|Schmeckt wie früher bei Oma.
waldbeergelee|ws_marmelade|Waldbeerengelee|14|25|himbeere 2,blaubeere 2|1|Der ganze Waldrand in einem Glas.
goldkonfituere|ws_marmelade|Gold-Konfitüre|21|60|gold_erdbeere 3,honig 1|1|Sie leuchtet auf dem Frühstückstisch.
sternengelee|ws_marmelade|Sternengelee|23|45|sternkirsche 2,mondbeere 2|1|Prickelt auf der Zunge wie eine klare Nacht.
bauernbrot|ws_baeckerei|Bauernbrot|4|8|weizen 4|1|Außen knusprig, innen Geborgenheit.
erdbeerkuchen|ws_baeckerei|Heikes Erdbeerkuchen|4|15|weizen 2,walderdbeere 3,ei 1|1|Das berühmteste Stück Glück im ganzen Tal.
honigkuchen|ws_baeckerei|Honigkuchen|8|20|weizen 2,honig 1,ei 1|1|In Herzform, weil es gar nicht anders geht.
kuerbistorte|ws_baeckerei|Kürbistorte|11|30|kuerbis 2,ei 1,milch 1|1|Schmeckt nach buntem Laub und Kaminfeuer.
beerentoertchen|ws_baeckerei|Beerentörtchen|15|30|blaubeere 2,butter 1,weizen 2|1|Klein genug, um zwei zu essen.
mondtorte|ws_baeckerei|Mondtorte|26|60|traumweizen 2,mondbeere 2,butter 1|1|Wer ein Stück isst, denkt schöne Gedanken.
butter|ws_kaeserei|Frische Butter|7|10|milch 2|1|Mit Gänseblümchen gestempelt.
ziegenkaese|ws_kaeserei|Ziegenkäse|9|20|ziegenmilch 2|1|Cremig und ein kleines bisschen eigensinnig.
kraeuterkaese|ws_kaeserei|Kräuterkäse|10|30|milch 2,kamille 1|1|Eine ganze Wiese, liebevoll verpackt.
sahneeis|ws_kaeserei|Sahneeis|12|20|milch 1,himbeere 2,honig 1|1|Drei Kugeln Sommer, bitte!
fruehlingsstrauss|ws_binderei|Frühlingsstrauß|10|12|tulpe 2,sonnenblume 2|1|Sagt „Ich hab dich lieb“, ganz ohne Worte.
lavendelsaeckchen|ws_binderei|Lavendelsäckchen|11|20|lavendel 3|1|Unters Kopfkissen gelegt, bringt es sanfte Träume.
sternenkranz|ws_binderei|Sternenkranz|15|40|sternenblume 3,entenfeder 1|1|Glimmt im Dunkeln wie ein stilles Versprechen.
rosenkranz|ws_binderei|Rosenkranz|18|35|rose 3,klee 2|1|Aus Rosalies Lieblingsrosen gewunden.
kamillentee|ws_teestube|Kamillentee|14|10|kamille 2|1|Eine Umarmung in der Tasse.
pfefferminztee|ws_teestube|Pfefferminztee|15|15|pfefferminze 2,honig 1|1|Macht wache Augen und warme Hände.
apfelpunsch|ws_teestube|Apfelpunsch|19|25|apfel 2,orange 1|1|Dampft, duftet und macht gesprächig.
mondscheintee|ws_teestube|Mondscheintee|38|50|mondlilie 2,holunderbeere 1|1|Schmeckt am besten, wenn man dabei schweigt.
kuschelsocken|ws_strickstube|Kuschelsocken|18|20|flauschwolle 2|1|Kalte Füße haben ab heute frei.
wollschal|ws_strickstube|Wollschal|19|30|schafwolle 2|1|Lang genug für zwei.
alpakadecke|ws_strickstube|Alpakadecke|31|60|alpakawolle 3|1|Wer daruntersitzt, will nie wieder aufstehen.
wolkenpulli|ws_strickstube|Wolkenpulli|32|75|wolkenwolle 2,schafwolle 1|1|So leicht, dass man ihn an windigen Tagen festhalten muss.
honigkerze|ws_kerzen|Honigkerze|22|15|honig 2|1|Brennt mit goldener, ruhiger Flamme.
rosenseife|ws_kerzen|Rosenseife|23|30|rose 2,ziegenmilch 1|1|Duftet wie ein Spaziergang durch den Ziergarten.
lavendelkerze|ws_kerzen|Lavendelkerze|24|25|lavendel 2,honig 1|1|Für Abende, die ein wenig länger dauern dürfen.
sternenlicht|ws_kerzen|Sternenlicht im Glas|34|60|sternenfeder 1,silbermandel 1,honig 1|1|Ein eingefangenes Funkeln. Es ist freiwillig geblieben.'''
PL=dict(bauernbrot='Bauernbrote',honigkuchen='Honigkuchen',kuerbistorte='Kürbistorten',mondtorte='Mondtorten',fruehlingsstrauss='Frühlingssträuße',sternenkranz='Sternenkränze',rosenkranz='Rosenkränze',wollschal='Wollschals',alpakadecke='Alpakadecken',wolkenpulli='Wolkenpullis',honigkerze='Honigkerzen',lavendelkerze='Lavendelkerzen',rosenseife='Rosenseifen',erdbeerkuchen='Erdbeerkuchen',sternenlicht='Sternenlichter')
recipes=[]
RL=R.split('\n'); RL.sort(key=lambda l:0 if l.startswith(('futter_','butter|')) else 1)
for l in RL:
    i,w,n,lv,mi,ing,am,t=l.split('|'); lv=int(lv); mi=int(mi); am=int(am)
    ig=[dict(item=a,amount=int(b)) for a,b in (x.split() for x in ing.split(','))]
    base=sum(IT[g['item']]['price']*g['amount'] for g in ig)
    if w=='muehle': p=max(2,base/am*1.05)
    else: p=base*1.45+3*mi**.6
    recipes.append(dict(id=i,workshop=w,name=n,level=lv,seconds=mi*60,amount=am,ep=rd((3+1.9*mi**.6)*(.5 if w=='muehle' else 1)),ingredients=ig)); item(i,n,'futter' if w=='muehle' else 'leckerei',p,lv,t,PL.get(i,n))
dump('workshops',dict(workshops=workshops,recipes=recipes)); RE={r['id']:r for r in recipes}; WS={w['id']:w for w in workshops}
# ---------------------------------------------------------------- Bauwerke
B=[('haus','Heikes Häuschen',1,0,4,3,1,False,'Dein Zuhause. Klein, windschief und voller guter Geister.'),
('brunnen','Alter Brunnen',1,0,2,2,1,False,'Füllt deine Gießkanne, so oft du magst.'),
('scheune','Scheune',1,30,4,3,1,True,'Hier lagert deine Ernte. Platz ist immer genug!'),
('muehle','Windmühle',2,WS['muehle']['cost'],2,2,1,True,WS['muehle']['text']),
('stand','Verkaufsstand',2,90,3,2,1,True,'Hier klingeln die Kunden aus dem Dorf mit ihren Wünschen.'),
('markt','Marktstand',4,320,3,2,1,True,'Claras Lieblingsplatz: Alles, was du verkaufst, bringt 10 % mehr ein.'),
('kompost','Komposthaufen',5,260,2,2,2,True,'Macht aus Blättern und Geduld ganz von allein Hof-Mist.'),
('silo','Futtersilo',12,1600,2,2,1,True,'Die Mühle bekommt zwei zusätzliche Plätze in der Warteschlange.')]
buildings=[dict(id=i,name=n,level=l,cost=c,w=w,h=h,max=m,buyable=b,text=t) for i,n,l,c,w,h,m,b,t in B]
upg=[dict(target='haus',stage=2,level=11,cost=2600,stars=0,name='Das Fachwerkhaus',text='Mehr Zimmer, rote Ziegel und Platz für Gäste. Du bekommst +5 % Erfahrung auf alles.'),
 dict(target='haus',stage=3,level=40,cost=48000,stars=0,name='Das Hofhaus mit Türmchen',text='Mit einem runden Fenster bis zum See. Du bekommst +10 % Erfahrung auf alles.')]
dump('buildings',dict(buildings=buildings,upgrades=upg)); BU={b['id']:b for b in buildings}
# ---------------------------------------------------------------- Dekorationen
D='''holzzaun|Holzzaun|1|8|1|1||r|Hält nichts auf, sieht aber gemütlich aus.
sandweg|Sandweg|1|5|1|1||p|Hier spaziert man gern barfuß.
steinweg|Steinweg|3|12|1|1||p|Stein für Stein zum Lieblingsplatz.
blumenbeet|Blumenbeet|1|25|3|1|||Ein kleiner Farbklecks für zwischendurch.
heuballen|Heuballen|2|35|3|1|||Zum Anlehnen, Hüpfen und Träumen.
wegweiser|Wegweiser|2|45|4|1|||Zeigt nach „Hier“, „Dort“ und „Kuchen“.
gartenzwerg|Gartenzwerg|3|60|5|1|||Er passt auf. Meistens mit geschlossenen Augen.
vogelhaus|Vogelhäuschen|3|80|5|1|||Pünktchen hat bereits eine Reservierung.
giesskanne_deko|Blumen-Gießkanne|4|95|6|1|||Aus der alten Kanne wächst jetzt neues Glück.
vogelscheuche|Vogelscheuche|5|120|7|1|||Die Vögel finden sie ausgesprochen nett.
laterne|Hoflaterne|5|140|8|1|||Leuchtet abends warm und freundlich.
rosenzaun|Rosenzaun|6|40|3|1||r|Ein Zaun, der lieber ein Strauß geworden wäre.
gartenbank|Gartenbank|6|180|9|1|||Für zwei Menschen oder einen sehr müden.
windrad|Buntes Windrad|7|200|10|1|||Dreht sich schon, wenn man nur daran denkt.
blumenkarren|Blumenkarren|8|280|12|1|||Er wollte Heu holen und kam mit Blüten zurück.
maerchenpilz|Märchenpilz|9|260|12|1|||Klopf ruhig an. Manchmal antwortet jemand.
picknick|Picknickdecke|10|340|14|1|||Mit Erdbeeren, Saft und einer verdächtigen Ameise.
rosenbogen|Rosenbogen|11|460|18|1|||Wer hindurchgeht, darf sich etwas wünschen.
schmetterlingsbusch|Schmetterlingsbusch|12|480|18|1|||Der Treffpunkt für alles, was flattert.
sonnenuhr|Sonnenuhr|13|540|20|1|||Geht immer richtig, wenn man Zeit hat.
kleiner_teich|Kleiner Teich|14|900|30|2|||Mit Seerosen und einem Frosch, der gern singt.
erdbeer_statue|Erdbeer-Statue|15|980|30|1|||Zu Ehren der wichtigsten Frucht der Welt.
eulenstatue|Eulenstatue|16|1050|32|1|||Sie blinzelt. Aber nur, wenn keiner hinsieht.
buecherkiste|Bücherkiste|17|1100|33|1|||Nimm eins, lies es, bring ein Lächeln zurück.
schaukel|Blumenschaukel|18|1900|48|2|||Für Beine, die gern in der Luft baumeln.
feenbrunnen|Feenbrunnen|19|2400|56|2|||Sein Wasser klingt wie ein leises Lied.
erdbeer_pavillon|Erdbeer-Pavillon|20|3200|70|2|||Der schönste Ort für Tee, Kuchen und lange Gespräche.
sternenlaterne|Sternenlaterne|21|1700|46|1|||In ihr wohnt ein sehr kleiner, sehr netter Stern.
teich_boot|Blumenboot|26|2600|58|1|||Zur See gefahren ist es nie. Es träumt aber davon.
wunschbaum|Wunschbaum|29|5200|90|1|||An jedem Bändchen hängt ein guter Gedanke.
musikpavillon|Musikpavillon|32|7800|130|2|||Hier spielt der Wind an lauen Abenden Geige.
erdbeer_ballon|Erdbeer-Ballon|24|0:18|110|1|||Startklar für die ganz großen Träume.
osternest|Osternest|3|150|12|1|fruehling||Bunt gefüllt und gut versteckt. Na ja, fast gut.
erdbeerfahne|Erdbeerwimpel|3|150|12|1|sommer||Weht nur bei guter Laune. Also immer.
kuerbislaterne|Kürbislaterne|3|150|12|1|herbst||Sie grinst, weil sie einen Witz kennt.
schneemann|Schneemann|3|150|12|1|winter||Schmilzt nicht. Er hat es versprochen.
lichterbaum|Lichterbaum|3|420|26|1|winter||Hundert Lichter gegen eine einzige Dunkelheit.'''
decos=[]
for l in D.split('\n'):
    i,n,lv,c,ch,sz,se,fl,t=l.split('|'); st=0
    if ':' in c: c,st=c.split(':')
    decos.append(dict(id=i,name=n,level=int(lv),cost=int(c),stars=int(st),charm=int(ch),size=int(sz),season=se,rotatable='r' in fl,path='p' in fl,text=t))
dump('decorations',dict(decorations=decos)); DE={d['id']:d for d in decos}
# ---------------------------------------------------------------- Level
TITLES={1:'Neue Hofbesitzerin',3:'Fleißiges Gartenkind',5:'Freundin der Hühner',8:'Honigsammlerin',10:'Hofherrin mit Herz',12:'Lichtungswandlerin',15:'Sternengärtnerin',18:'Hüterin des Bachgartens',21:'Goldfinderin',24:'Festkönigin',26:'Seerosenfreundin',30:'Briefhüterin',34:'Sternenguckerin',38:'Liedersammlerin',42:'Nebelbezwingerin',46:'Seele des Erdbeertals',50:'Märchenbäuerin',60:'Gärtnerin der Träume',75:'Legende des Tals',90:'Herz des Sternensees',100:'Königin aller Erdbeeren'}
def need(n): return rd((22+15*n+4.4*n**1.9)/1)
levels=[]; tt=''
for n in range(1,101):
    tt=TITLES.get(n,tt); levels.append(dict(level=n,ep=need(n) if n<=50 else rd(need(50)*(1+.035*(n-50))),taler=nice(15*n+3*n**1.35),stars=3 if n%10==0 else 2 if n%5==0 else 1,title=tt))
dump('levels',dict(levels=levels))
# ---------------------------------------------------------------- Zonen
zones=[dict(id=1,name='Heikes Hauptwiese',level=1,cost=0,text='Hier hat alles angefangen.',bonus='',parcelCost=60,parcelLevel=2),
dict(id=2,name='Der Erdbeer-Hain',level=6,cost=800,text='Alte Bäume, süße Beeren und leises Blätterrauschen.',bonus='Beeren und Obstbäume tragen hier 15 % mehr.',parcelCost=300,parcelLevel=6),
dict(id=3,name='Die Märchen-Lichtung',level=12,cost=3000,text='Wo Pilze leuchten und Eulen Geschichten erzählen.',bonus='Magische Pflanzen wachsen hier 20 % schneller und tragen 15 % mehr.',parcelCost=800,parcelLevel=12),
dict(id=4,name='Der Ziergarten am Bach',level=18,cost=8000,text='Rosalies verwunschener Garten zum Verweilen.',bonus='Dekorationen zaubern hier doppelt so viel Hof-Charme.',parcelCost=1700,parcelLevel=18),
dict(id=5,name='Der Spiegelsee',level=26,cost=18000,text='So still, dass sich die Wolken darin kämmen.',bonus='Tiere schenken dir hier 20 % mehr.',parcelCost=3200,parcelLevel=26),
dict(id=6,name='Der Sternenhügel',level=34,cost=32000,text='Näher kommt man den Sternen zu Fuß nicht.',bonus='Magische Pflanzen wachsen hier 20 % schneller und tragen 15 % mehr.',parcelCost=5200,parcelLevel=34)]
rep=[dict(id='brunnen',name='Der alte Brunnen',zone=1,cost=25,level=1,items=[],text='Ein neues Seil, eine neue Kurbel, und das Wasser singt wieder.'),
dict(id='bruecke',name='Die Holzbrücke',zone=1,cost=450,level=6,items=[],text='Sie führt über den Bach hinüber in den Erdbeer-Hain.'),
dict(id='quelle',name='Die versiegte Quelle',zone=4,cost=5000,level=18,items=[],text='Hinter Laub und Steinen wartet das Wasser schon ungeduldig.'),
dict(id='bootshaus',name='Das Bootshaus',zone=5,cost=12000,level=28,items=[],text='Neue Bretter, neue Taue, und die „Seerose“ schwimmt wieder.'),
dict(id='sternwarte',name='Die Sternwarte',zone=6,cost=24000,level=34,items=[],text='Eine neue Linse, damit der Himmel wieder näher rückt.')]
dump('zones',dict(zones=zones,repairs=rep)); ZO={z['id']:z for z in zones}; RP={r['id']:r for r in rep}
dump('items',dict(items=items))
# ---------------------------------------------------------------- Geschichte
SP=dict(h='heike',p='puenktchen',f='fridolin',b='berta',l='flora',j='jonas',c='clara',o='lotte',k='hinnerk',a='aurelius',r='rosalie',e='erzaehler'); MO={'+':'froehlich','?':'neugierig','~':'geruehrt','!':'stolz','*':'ueberrascht'}
def line(s,ctx):
    m=re.match(r'^([hpfbljcokare])([+?~!*]) (.+)$',s)
    if not m: raise SystemExit(f'Zeile kaputt [{ctx}]: {s!r}')
    return dict(speaker=SP[m[1]],mood=MO[m[2]],text=m[3])
def goals(s):
    out=[]
    for g in s.split(','):
        q=g.strip().split(':'); out.append(dict(type=q[0],target=q[1] if len(q)==3 else '',amount=int(q[-1])))
    return out
chapters=[]; cur=None; q=None; mode=None
for bk in(1,2):
    for no,ln in enumerate(open(f'book{bk}.txt',encoding='utf-8').read().split('\n'),1):
        ctx=f'book{bk}:{no}'; ln=ln.rstrip()
        if not ln: continue
        if ln.startswith('## '):
            n,t,lv,o=[x.strip() for x in ln[3:].split('|')]; cur=dict(number=int(n),title=t,level=int(lv),place=o,intro=[],quests=[],outro=[]); chapters.append(cur); mode=None
        elif ln=='I': mode=cur['intro']
        elif ln=='O': mode=cur['outro']
        elif ln.startswith('Q '):
            t,g,go=[x.strip() for x in ln[2:].split('|')]; q=dict(id=f"k{cur['number']}_{len(cur['quests'])+1}",title=t,giver=g,goals=goals(go),start=[],done=[]); cur['quests'].append(q); mode=q['start']
        elif ln=='--': mode=q['done']
        else: mode.append(line(ln,ctx))
for c in chapters:
    L=c['level']
    for q in c['quests']:
        if c['number']==15:
            for g in q['goals']:
                if g['type']=='level': g['amount']=36
        q['taler']=nice(20+16*L**1.32); q['ep']=max(12,rd(need(L)*.20)); q['stars']=0
    c['quests'][-1]['stars']=2; c['rewardStars']=3+c['number']//4; c['rewardTaler']=nice(60+45*L**1.3)
dump('story_chapters',dict(chapters=chapters))
# ---------------------------------------------------------------- Freundschaft, Tagebuch
NAMES=dict(fridolin='Opa Fridolin',berta='Bäckerin Berta',flora='Kräuterfee Flora',jonas='Schreiner Jonas',clara='Markthändlerin Clara',lotte='Lotte',hinnerk='Kapitän Hinnerk',aurelius='Aurelius',rosalie='Großtante Rosalie')
MEET=dict(fridolin=1,jonas=1,berta=3,clara=3,flora=6,lotte=11,hinnerk=12,aurelius=15,rosalie=19)
WHERE=dict(fridolin='Plaudert gern über früher und spielt auf dem Kamm.',berta='Backt mit Herz und schimpft mit verbranntem Kuchen.',flora='Spricht leise, weil das Moos so gut zuhört.',jonas='Sagt wenig und baut dafür umso mehr.',clara='Handelt mit allem, am liebsten mit guter Laune.',lotte='Stellt fünfhundertzwölf Fragen am Tag.',hinnerk='Ein alter Seebär mit weichem Kern.',aurelius='Zählt Sterne und verlegt gelegentlich welche.',rosalie='Hat dir das schönste Geschenk der Welt gemacht.')
friends=[]
for ln in open('friends.txt',encoding='utf-8').read().split('\n'):
    if not ln.strip(): continue
    if ln[0]=='@': i,g=[x.strip() for x in ln[1:].split('|')]; fr=dict(id=i,name=NAMES[i],chapter=MEET[i],text=WHERE[i],gifts=[x.strip() for x in g.split(',')],episodes=[]); friends.append(fr)
    elif re.match(r'^\d ',ln): fr['episodes'].append(dict(title=ln[2:],lines=[]))
    else: fr['episodes'][-1]['lines'].append(line(ln,'friends'))
diary=[dict(title=a,text=b) for a,b in (l.split('|') for l in open('diary.txt',encoding='utf-8').read().strip().split('\n'))]
dump('friends',dict(friends=friends)); dump('diary',dict(pages=diary))
# ---------------------------------------------------------------- Feste
def ev(id,name,months,text,letter,tasks,dec,effect): return dict(id=id,name=name,months=months,text=text,letter=letter,effect=effect,decorations=dec,tasks=[dict(id=f'{id}_{k+1}',title=t,goal=goals(g)[0],taler=0,ep=0,stars=s) for k,(t,g,s) in enumerate(tasks)])
events=[ev('fruehling','Frühlingsblüte',[3,4,5],'Das Tal reibt sich die Augen und zieht sein schönstes Kleid an.','Liebe Heike, die ersten Blüten sind da! Komm, wir schmücken das Tal, bis sogar die Schnecken staunen. Deine Clara',[('Blütenmeer','harvest:tulpe:20',1),('Frühjahrsputz','clear:6',1),('Durstige Knospen','water:40',1),('Osterüberraschung','collect:ei:16',1),('Ein Nest im Gras','build:deko_osternest:2',2)],['osternest'],'blueten'),
ev('sommer','Das große Erdbeerfest',[6,7,8],'Alles ist rot, süß und voller Lachen.','Mein liebes Kind, heute ist kein Tag für Sorgen. Heute ist ein Tag für Erdbeeren! Deine Berta',[('Rote Berge','harvest:walderdbeere:60',1),('Marmeladenzeit','craft:erdbeermarmelade:6',1),('Kuchen für alle','craft:erdbeerkuchen:3',1),('Festgäste','order:8',1),('Wimpel im Wind','build:deko_erdbeerfahne:2',2)],['erdbeerfahne'],'erdbeeren'),
ev('herbst','Goldener Herbst',[9,10,11],'Die Blätter tanzen, und in jeder Küche duftet es.','Heike! Die Blätter fallen, und ich habe jedes einzeln begrüßt. Hilfst du mir beim Ernten? Dein Fridolin',[('Goldene Felder','harvest:weizen:60',1),('Apfelernte','collect:apfel:12',1),('Körbe voller Karotten','harvest:karotte:30',1),('Gemütliche Tiere','pet:15',1),('Leuchtende Gesichter','build:deko_kuerbislaterne:2',2)],['kuerbislaterne'],'laub'),
ev('winter','Winterzauber',[12,1,2],'Sanfte Flocken fallen, und in jedem Fenster steht ein Licht.','Liebste Heike, wenn es draußen still wird, hört man das Glück am besten. Zünde ein Licht an. Deine Flora',[('Wärme verschenken','order:8',1),('Brot für den Winter','craft:bauernbrot:6',1),('Vorräte für die Tiere','craft:futter_koerner:12',1),('Kuschelstunde','pet:20',1),('Ein Freund aus Schnee','build:deko_schneemann:2',2)],['schneemann','lichterbaum'],'schnee')]
dump('events',dict(events=events))
# ---------------------------------------------------------------- Erfolge
ACH='''ernten|Grüner Daumen|harvest|50,300,1500,6000|Ernte {0} Feldfrüchte.
giessen|Regenmacherin|water|40,250,1200,5000|Gieße {0}-mal eine Pflanze.
backen|Meisterin der Töpfe|craft|10,60,300,1200|Stelle {0} Leckereien und Futter her.
tiere|Freundin aller Tiere|pet|15,100,500,2000|Streichle Tiere {0}-mal.
fuettern|Volle Näpfe|feed|10,80,400,1500|Füttere Tiere {0}-mal.
sammeln|Körbchen voll Glück|collect|20,150,800,3000|Sammle {0} Tierprodukte und Früchte.
bestellung|Herz des Marktes|order|5,40,200,800|Erfülle {0} Bestellungen.
verkaufen|Kluge Händlerin|sell|40,300,2000,8000|Verkaufe {0} Waren.
aufraeumen|Klar Schiff|clear|10,40,120,300|Räume {0} Hindernisse fort.
land|Weites Land|land|3,12,30,50|Lege {0} Flecken Wildnis frei.
deko|Künstlerin des Gartens|build:deko|5,20,60,150|Stelle {0} Dekorationen auf.
charme|Verzauberter Hof|charme|50,250,800,2000|Erreiche {0} Hof-Charme.
tagebuch|Rosalies Spuren|diary|3,8,16,24|Finde {0} Tagebuchseiten.
freunde|Ein Tal voller Freunde|friend|2,8,20,36|Erlebe {0} Freundschaftsgeschichten.
geschichte|Das Geheimnis des Erdbeertals|quest|12,36,60,120|Erlebe {0} Aufgaben der Geschichte.'''
dump('achievements',dict(achievements=[dict(id=i,name=n,goal=g,steps=[int(x) for x in s.split(',')],text=t) for i,n,g,s,t in (l.split('|') for l in ACH.split('\n'))]))
# ---------------------------------------------------------------- Kundschaft, Nebenaufgaben
cust=dict(greetings=['Guten Tag! Hier duftet es ja herrlich. Hättest du das hier für mich?','Grüß dich, liebe Heike! Ich bin extra deinetwegen den Hügel heraufgekommen.','Meine Kinder reden von nichts anderem als deinem Hof. Darf ich ihnen etwas mitbringen?','Ich bekomme heute Besuch und möchte so gern etwas Feines auf den Tisch stellen.','Man sagt, bei dir schmeckt alles nach Sommer. Das muss ich prüfen!','Hallo! Ich habe einen kleinen Wunsch und einen großen Korb.','Psst, es soll eine Überraschung werden. Hilfst du mir?','Meine Großmutter hat Geburtstag. Sie wird neunzig und isst noch immer für drei.','Ich war gerade in der Nähe. Na gut, ich bin eine Stunde gelaufen. Aber gern!','Ob du mir wohl ein bisschen Glück einpacken könntest?','Der Weg hierher ist so hübsch geworden! Da bringt man gern etwas mit nach Hause.','Ich habe heute frei und möchte einmal so richtig schlemmen.','Meine Nachbarin hat mir gestern geholfen. Jetzt möchte ich Danke sagen.','Einmal alles Gute zum Mitnehmen, bitte!','Bei uns gibt es heute ein Festessen. Fehlt nur noch das Beste.','Ich sammle schöne Augenblicke. Und dazu würde das hier gut passen.'],
thanks=['Du bist ein Schatz! Hab vielen, vielen Dank.','Genau so habe ich es mir gewünscht!','Oh, wie das duftet! Ich erzähle allen von dir.','Das ist ja noch schöner als erhofft. Danke!','Damit rettest du meinen Tag.','Herzlichen Dank! Und grüß mir die Hühner.','Ich komme bald wieder, versprochen!','So viel Liebe in einem kleinen Korb. Danke dir!'],
goodbyes=['Kein Problem! Ich schaue ein andermal wieder vorbei.','Ach, das macht gar nichts. Der Spaziergang war es wert!','Alles gut, meine Liebe. Mach dir einen schönen Tag!','Dann komme ich eben bald wieder. Darauf freue ich mich jetzt schon.'],
names=['Frau Sommerwind','Herr Haferkorn','Die kleine Ida','Oma Käthe','Herr Brombeer','Frau Silberbach','Der Postbote Emil','Tante Trude','Herr Wiesengrund','Frau Lindenblatt','Der junge Matz','Fräulein Morgenrot','Herr Eichhorn','Frau Honigmann','Onkel Balduin','Die kleine Mia'])
dump('customers',cust)
SQ='''fridolin|harvest|Fridolins kleiner Hunger|Sag, Heike, hättest du Zeit für einen alten Müller? Ich brauche ein wenig Nachschub.|Prächtig! Dafür spiele ich dir heute Abend etwas auf dem Kamm vor.
fridolin|feed|Volle Bäuche|Mir ist, als hätte ich heute Nacht einen Magen knurren hören. Meiner war es nicht.|So klingt ein zufriedener Stall. Wie Musik!
berta|craft|Ofenwarm|Mein Teig ist heute störrisch, und die Leute stehen Schlange. Hilfst du mir aus, Kindchen?|Du bist meine Rettung! Hier, ein Küsschen auf jede Wange.
berta|harvest|Zutaten gesucht|In meiner Vorratskammer sitzt nur noch eine Maus. Und die guckt vorwurfsvoll.|Die Maus und ich danken dir von Herzen!
flora|water|Leises Wasser|Die Wurzeln flüstern heute besonders deutlich. Sie wünschen sich ein bisschen Regen aus deiner Kanne.|Hörst du? Jetzt summen sie.
flora|harvest|Für meine Kräuterkammer|Ich sammle Vorräte für stille Tage. Magst du mir etwas mitbringen?|Das wird viele kleine Kümmernisse heilen.
jonas|clear|Platz schaffen|Da liegt einiges herum. Zu zweit geht das schneller.|Sauber. Sehr sauber.
jonas|collect|Etwas für die Werkbank|Bräuchte was Bestimmtes. Für ein Geschenk. Mehr sage ich nicht.|Danke. Wird schön. Du wirst sehen.
clara|sell|Marktfieber|Der Markt brummt! Bring alles unter die Leute, was du entbehren kannst!|Fantastisch! Du bist ein Naturtalent, und ich muss es wissen.
clara|order|Treue Kundschaft|Die Leute fragen nach dir! Kümmerst du dich um ein paar Bestellungen?|Sie schwärmen alle. Einer hat sogar geseufzt!
clara|craft|Etwas Besonderes|Ein Händler aus der Ferne sucht das Außergewöhnliche. Da dachte ich sofort an dich.|Er hat zweimal hingeschaut und dreimal bezahlt!
puenktchen|pet|Streichelstunde|Piep! Die Tiere haben sich beschwert. Es wird zu wenig gestreichelt! Ich habe es mir aufgeschrieben.|Alle glücklich! Und ich? Na gut, einmal Köpfchen kraulen bitte.
puenktchen|harvest|Pünktchens Einkaufszettel|Ich habe eine Liste gemacht. Nun ja. Ich habe darauf herumgepickt. Aber man kann noch alles lesen!|Perfekt! Ich habe nur ganz wenig davon gekostet.
lotte|collect|Lottes Sammlung|Ich lege eine Sammlung an! Von was, weiß ich noch nicht genau. Aber DAVON brauche ich etwas!|Das kommt auf den Ehrenplatz! Gleich neben den Stein, der aussieht wie ein Pfannkuchen.
lotte|pet|Alle liebhaben|Ich habe ausgerechnet, dass jedes Tier mindestens drei Streichler am Tag braucht. Hilfst du mir?|Geschafft! Meine Hände riechen jetzt nach allem gleichzeitig!
hinnerk|craft|Proviant an Bord|Ohne ordentlichen Proviant legt kein Schiff ab. Hättest du etwas Gutes für mich, min Deern?|Aye! Damit komme ich dreimal um den See.
hinnerk|harvest|Kombüsendienst|In meiner Kombüse herrscht Flaute. Etwas Frisches wäre fein.|Jetzt gibt es Eintopf. Und du bist eingeladen.
aurelius|craft|Eine wissenschaftliche Angelegenheit|Für meine heutige Beobachtung benötige ich dringend etwas Stärkendes. Rein wissenschaftlich, versteht sich.|Hervorragend! Das Ergebnis lautet: köstlich.
aurelius|harvest|Seltene Studien|Dürfte ich um ein paar Exemplare bitten? Ich möchte sie vermessen. Und dann vermutlich essen.|Erstaunlich! Sie sind genau so groß wie ihre Schatten!
rosalie|harvest|Rosalies Körbchen|Meine Knie sind heute ein wenig müde, mein Herz. Pflückst du für mich mit?|Danke, mein Schatz. Du machst das alles so viel schöner, als ich es je konnte.
rosalie|craft|Wie früher|Ich hätte solche Lust auf etwas, das nach zu Hause schmeckt.|Genau so. Ein bisschen schief und voller Liebe.'''
sq=[dict(giver=a,type=b,title=c,start=d,done=e) for a,b,c,d,e in (l.split('|') for l in SQ.split('\n'))]
DQ='''harvest|Ernte {0} {1}.
water|Gieße {0}-mal deine Pflanzen.
order|Erfülle {0} Bestellungen.
pet|Streichle deine Tiere {0}-mal.
sell|Verkaufe {0} Waren.
feed|Füttere deine Tiere {0}-mal.
craft|Stelle {0} Dinge in Mühle oder Werkstuben her.
collect|Sammle {0} Tierprodukte oder Früchte.'''
dump('side_quests',dict(sideQuests=sq,daily=[dict(type=a,text=b) for a,b in (l.split('|') for l in DQ.split('\n'))]))
tips=['Bei Regen werden alle Pflanzen von ganz allein gegossen.','Ein größeres Beet spart Saatgut, viele kleine Beete geben zusammen mehr Ernte.','Alles, was du baust, kannst du später verschieben, drehen oder ins Lager legen.','Am Markt ist jeden Tag etwas anderes besonders gefragt.','Tippe doppelt auf die Wiese, und die Kamera findet Heike wieder.','Pausen schaden nie. Deine Pflanzen warten geduldig und welken nicht.','In der Wildnis verstecken sich Seiten aus Rosalies Tagebuch.','Freunde freuen sich jeden Tag über ein kleines Geschenk.','Je mehr Hof-Charme, desto häufiger bringt Pünktchen dir Überraschungen.','Mit Hof-Mist reifen Pflanzen schneller. Tiere machen ihn ganz umsonst.','Magische Pflanzen fühlen sich auf der Märchen-Lichtung am wohlsten.','Deinen Spielstand kannst du in den Einstellungen als Code sichern.']
dump('tips',dict(tips=tips))
if not os.path.exists(OUT+'github_config.json'): dump('github_config',dict(repoOwner='',repoName='',branch='main',enableUpdateCheck=True,enableRemoteContent=True))
# ================================================================ Pruefung
err=[]; LV={i['id']:i['level'] for i in items}
def avail(i): # effektives Level inkl. Zutaten, Gebaeude, Futter
    if i in CR: return CR[i]['level']
    for t in trees:
        if t['fruit']==i: return t['level']
    for a in animals:
        if a['product']==i: return max(a['level'],avail(a['feed']))
    if i in RE: r=RE[i]; return max([r['level'],WS[r['workshop']]['level']]+[avail(g['item']) for g in r['ingredients']])
    return 1
for i in items:
    if avail(i['id'])>i['level']: err.append(f"Item {i['id']} L{i['level']} erst ab {avail(i['id'])} machbar")
def chk(g,L,w):
    t,x=g['type'],g['target']
    if t in('plant','harvest'):
        if x and x not in CR: err.append(f'{w}: Pflanze {x}?')
        elif x and CR[x]['level']>L: err.append(f'{w}: {x} erst L{CR[x]["level"]} > {L}')
    elif t=='collect':
        if x and x not in IT: err.append(f'{w}: {x}?')
        elif x and (IT[x]['category'] not in('obst','tier')): err.append(f'{w}: collect {x} {IT[x]["category"]}')
        elif x and avail(x)>L: err.append(f'{w}: {x} erst L{avail(x)} > {L}')
    elif t=='craft':
        if x and x not in RE: err.append(f'{w}: Rezept {x}?')
        elif x and avail(x)>L: err.append(f'{w}: {x} erst L{avail(x)} > {L}')
    elif t=='feed':
        if x and (x not in AN or AN[x]['level']>L): err.append(f'{w}: feed {x}')
    elif t=='repair':
        if x not in RP or RP[x]['level']>L: err.append(f'{w}: repair {x}')
    elif t=='zone':
        if ZO[g['amount']]['level']>L: err.append(f'{w}: zone')
    elif t=='upgrade':
        u=[u for u in upg if u['target']==x and u['stage']==g['amount']]
        if not u or u[0]['level']>L: err.append(f'{w}: upgrade {x}')
    elif t=='build':
        k=x
        l=None
        if k=='deko': l=1
        elif k.startswith('deko_'): l=DE[k[5:]]['level']
        elif k.startswith('stall_'): l=AN[k[6:]]['level']
        elif k.startswith('baum_'): l=TR[k[5:]]['level']
        elif k in WS: l=WS[k]['level']
        elif k in BU: l=BU[k]['level']
        else: err.append(f'{w}: build {k}?')
        if l and l>L: err.append(f'{w}: {k} erst L{l} > {L}')
    elif t not in('water','clear','level','sell','order','pet','charme','land'): err.append(f'{w}: Typ {t}?')
for i,c in enumerate(chapters):
    if c['number']!=i+1: err.append('Kapitelfolge')
    if len(c['quests'])!=6: err.append(f"Kap {i+1}: {len(c['quests'])} Aufgaben")
    if not c['intro'] or not c['outro']: err.append(f'Kap {i+1} ohne Intro/Outro')
    L=c['level']
    for q in c['quests']:
        if not q['start'] or not q['done']: err.append(q['id']+' ohne Text')
        if q['giver'] not in SP.values(): err.append(q['id']+' giver')
        for g in q['goals']:
            if g['type']=='level': L=max(L,g['amount'])
        for g in q['goals']: chk(g,L,q['id'])
for f in friends:
    if len(f['episodes'])!=4: err.append(f['id']+' Episoden')
    for g in f['gifts']:
        if g not in IT: err.append(f"{f['id']} Geschenk {g}")
for e in events:
    for t in e['tasks']: chk(t['goal'],99,t['id'])
names=[i['id'] for i in items]
if len(set(names))!=len(names): err.append('doppelte Items')
raw='/tmp/claude-0/s/238908589760/scratchpad/r3/raw/'
for i in items:
    if not os.path.exists(raw+f"item_{i['id']}.png"): err.append('Bild item_'+i['id'])
alltext=''.join(open(OUT+f,encoding='utf-8').read() for f in os.listdir(OUT) if f.endswith('.json'))
print('Zeichen:',''.join(sorted(set(alltext))))
print(len(crops),'Pflanzen',len(trees),'Baeume',len(animals),'Tiere',len(recipes),'Rezepte',len(decos),'Deko',len(items),'Items',sum(len(c['quests']) for c in chapters),'Aufgaben',len(diary),'Seiten',len(friends),'Freunde')
print('FEHLER' if err else 'OK'); print('\n'.join(err))
if '-v' in sys.argv:
    for i in items: print(i['id'],i['level'],i['price'],i['category'],end=' | ')
