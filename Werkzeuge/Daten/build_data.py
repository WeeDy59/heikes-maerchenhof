import json,re,math,os,sys
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Assets','_Project','Resources','Data','')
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
C+='''
rhabarber|Rhabarber|Rhabarber|5|840||Sauer? Er doch nicht. Er guckt nur so, bis der Zucker kommt.
gurke|Gurke|Gurken|7|1320||Kühl, gelassen und durch nichts aus der Ruhe zu bringen.
zwiebel|Zwiebel|Zwiebeln|8|1650||Bringt alle zum Weinen und meint es nur gut.
johannisbeere|Johannisbeere|Johannisbeeren|9|2100|b|Hängt in kleinen roten Ketten, als wollte sie auf den Ball.
margerite|Margerite|Margeriten|10|2700||Er liebt mich, er liebt mich. Das „nicht“ hat sie abgeschafft.
paprika|Paprika|Paprikaschoten|11|3300||Rot, gelb oder orange? Sie probiert gern alles einmal an.
rotkohl|Rotkohl|Rotkohlköpfe|13|3900||Heißt rot, ist lila und streitet darüber mit niemandem.
brombeere|Brombeere|Brombeeren|15|4500|b|Verteidigt ihren Strauch, gibt aber nach, wenn man nett fragt.
hortensie|Hortensie|Hortensien|22|9000||Rosa oder blau, je nachdem, was die Erde ihr erzählt.
aurorarose|Aurorarose|Aurorarosen|48|25200|m|In ihren Blättern tanzt das Nordlicht, auch bei Tage.
laternenblume|Laternenblume|Laternenblumen|50|23400|m|Sie leuchtet, sobald jemand freundlich zu ihr ist.
klangglocke|Klangglocke|Klangglocken|52|28800|m|Wer sie gießt, bekommt ein kleines Konzert.'''
C+='''
artischocke|Artischocke|Artischocken|58|18000||Blatt für Blatt ein kleines Geduldspiel, und ganz innen sitzt das Herz.
strandrose|Strandrose|Strandrosen|61|19800||Blüht im Sand, trotzt dem Wind und duftet nach Ferien.
perlenblume|Perlenblume|Perlenblumen|66|27000|m|In jeder Blüte liegt eine Perle aus Licht. Sie mag Geschichten vom Meer.
zuckererbse|Zuckererbse|Zuckererbsen|69|21600||Wächst in schnurgeraden Reihen. Frieda ist völlig begeistert.
traumbeere|Traumbeere|Traumbeeren|76|28800|bm|Wer davon nascht, findet mit geschlossenen Augen ins Feental.
regenbogenrose|Regenbogenrose|Regenbogenrosen|84|32400|m|Sie wächst dort, wo jemand gleichzeitig lacht und weint.
morgenstern|Morgenstern|Morgensterne|90|34200|m|Öffnet sich genau in der Minute zwischen Nacht und Tag.'''
C='\n'.join(sorted(C.split('\n'),key=lambda l:int(l.split('|')[3])))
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
T+='''
zitronenbaum|Zitronenbaum|zitrone|Zitrone|Zitronen|21|95|3900|Lächelt sauer und duftet süß.
feigenbaum|Feigenbaum|feige|Feige|Feigen|29|135|7400|Kam aus dem Süden, wollte nur kurz bleiben und fand es schön.
laternenbaum|Laternenbaum|leuchtfrucht|Leuchtfrucht|Leuchtfrüchte|50|170|11000|Ein Geschenk aus dem Apfeltal. Damit sich Freunde auch im Dunkeln finden.'''
T+='''
herzapfelbaum|Herzapfelbaum|herzapfel|Herzapfel|Herzäpfel|57|180|13000|Aus Mathildes Apfelkern gewachsen. Trägt nur, wo viel gelacht wird.
olivenbaum|Olivenbaum|olive|Olive|Oliven|64|190|15500|Kam mit einem Schiff und wartete hinter dem Schuppen, bis jemand fragte.
zuckerwattebaum|Zuckerwattebaum|zuckerwatte|Zuckerwatte|Zuckerwatte|78|210|21000|Bei Wind sollte man den Mund offen lassen.'''
T='\n'.join(sorted(T.split('\n'),key=lambda l:int(l.split('|')[5])))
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
A+='''
reh|Rehwiese|Reh|Rehe|gluecksklee|Glücksklee|Glücksklee|futter_klee|23|85|7200|Scheu, neugierig und mit den längsten Wimpern des Waldes.|Vier Blätter, eins für jeden, den man gernhat.|Das Reh legt dir für einen Moment den Kopf auf die Schulter.
pfau|Pfauengarten|Pfau|Pfauen|pfauenfeder|Pfauenfeder|Pfauenfedern|futter_koerner|28|95|10500|Er weiß, dass er schön ist. Er freut sich aber, wenn es jemand sagt.|Schillert in allen Farben, die ein See sich ausdenken kann.|Der Pfau schlägt ein Rad, nur für dich.'''
A+='''
robbe|Robbenbucht|Robbe|Robben|muschel|Muschel|Muscheln|fischbrot|63|170|22000|Sie liegt gern in der Sonne und hat zu allem eine Meinung.|Wer sie ans Ohr hält, nimmt das Meer mit nach Hause.|Die Robbe legt dir ganz ernst eine Flosse auf den Fuß.
pinguin|Pinguin-Iglu|Pinguin|Pinguine|schneekristall|Schneekristall|Schneekristalle|fischbrot|71|190|28000|Kleine Herren im Frack, die an einer Kreuzung nicht aufgepasst haben.|Schmilzt nicht. Er hat beschlossen zu bleiben.|Der Pinguin verbeugt sich und sagt: „Mööp.“'''
A='\n'.join(sorted(A.split('\n'),key=lambda l:int(l.split('|')[8])))
animals=[]
for l in A.split('\n'):
    i,st,n,pl,p,pn,pp,fe,lv,mi,c,t,pt,pet=l.split('|'); lv=int(lv); mi=int(mi)
    animals.append(dict(id=i,name=n,plural=pl,stable=st,level=lv,cost=int(c),product=p,amount=2,feed=fe,seconds=mi*60,ep=rd(4+1.7*mi**.6),text=t,petText=pet)); item(p,pn,'tier',cprice(mi)*1.9,lv,pt,pp)
dump('animals',dict(animals=animals)); AN={a['id']:a for a in animals}
item('hofmist','Hof-Mist','besonderes',6,1,'Riecht nach Arbeit und wirkt Wunder: Pflanzen reifen damit schneller.')
item('feenduenger','Feen-Dünger','besonderes',90,1,'Eine Prise davon, und die Pflanze ist sofort reif.')
item('zaubergiesskanne','Zaubergießkanne','besonderes',120,1,'Ein Guss daraus verdoppelt die nächste Ernte.','Zaubergießkannen')
# ---------------------------------------------------------------- Fische
# id|Name|Mehrzahl|Ort|Tageszeit|Level|Haeufigkeit|Zuege|cm von|cm bis|Preis|Text
FI='''stichling|Stichling|Stichlinge|bach||4|30|1|4|9|14|Winzig, aber mit drei Stacheln und sehr viel Mut.
elritze|Elritze|Elritzen|bach||4|28|1|5|12|12|Kommt nie allein. Ihre beste Freundin ist immer dabei.
bachforelle|Bachforelle|Bachforellen|bach||5|20|2|18|45|26|Ihre roten Punkte zählt sie jeden Abend nach.
flusskrebs|Bachkrebs|Bachkrebse|bach||7|13|2|7|16|34|Geht rückwärts, weil er so gern noch einmal hinschaut.
regenbogenforelle|Regenbogenforelle|Regenbogenforellen|bach||10|12|3|22|60|42|Trägt ein Stück Abendrot auf der Seite spazieren.
goldfisch|Goldfisch|Goldfische|bach|tag|12|5|3|8|25|90|Hat angeblich ein schlechtes Gedächtnis. Dich vergisst er nie.
mondaal|Mondaal|Mondaale|bach|nacht|15|7|4|40|110|120|Zeigt sich nur, wenn es dunkel wird. Der Mond ist sein Nachtlicht.
rotauge|Rotauge|Rotaugen|see||26|28|1|12|35|46|Hat nicht geweint. Es schaut immer so gerührt.
flussbarsch|Flussbarsch|Flussbarsche|see||26|24|2|15|45|60|Trägt Streifen, weil sie schlank machen.
karpfen|Karpfen|Karpfen|see||26|16|3|35|90|95|Der gemütlichste Fisch im See. Er seufzt vor dem Schwimmen.
hecht|Hecht|Hechte|see||28|12|4|50|125|140|Schaut streng und meint es überhaupt nicht so.
seerosenwels|Seerosenwels|Seerosenwelse|see||30|6|5|80|190|220|Trägt sonntags eine Blüte. Es ist immer Sonntag.
sternenfisch|Sternenfisch|Sternenfische|see|nacht|32|7|5|20|50|260|Als die Sterne im See badeten, blieb einer von ihnen einfach da.
regenbogenfisch|Regenbogenfisch|Regenbogenfische|see|tag|34|4|5|20|60|400|Nach jedem Sommerregen bekommt er eine Farbe dazu.
hering|Hering|Heringe|meer||62|30|1|18|35|110|Schwimmt nie allein. Er hat dreitausend Cousins.
scholle|Scholle|Schollen|meer||62|22|2|25|60|150|Liegt flach und tut so, als wäre sie ein Teppich.
makrele|Makrele|Makrelen|meer||62|20|3|25|55|190|Trägt Wellen auf dem Rücken, damit sie ihr Zuhause nicht vergisst.
krabbe|Strandkrabbe|Strandkrabben|meer||64|13|3|6|15|230|Läuft seitwärts, weil es dort auch schön ist.
seepferdchen|Seepferdchen|Seepferdchen|meer|tag|66|7|5|8|22|380|Das kleinste Pony der Welt. Mila möchte ihm einen Sattel nähen.
mondfisch|Mondfisch|Mondfische|meer|nacht|68|6|6|90|260|460|Rund, freundlich und ein bisschen verschlafen. Der Mond ist sein Onkel.
theodor|Der alte Theodor|Der alte Theodor|see||36|1|7|180|240|0|So alt wie der See selbst. Die Mütze stand schon immer ihm am besten.'''
fish=[]
for l in FI.split('\n'):
    i,n,pl,wo,z,lv,w,zug,a,b,p,t=l.split('|'); fish.append(dict(id=i,name=n,spot=wo,time=z,level=int(lv),weight=int(w),pulls=int(zug),min=int(a),max=int(b),text=t))
    if i!='theodor': item(i,n,'fisch',int(p),int(lv),t,pl)
FL='''Wer dies findet, hat heute einen schönen Tag. Falls nicht: Es ist noch früh!
Ich habe meine Socke verloren. Links, blau, mit Loch. Sie hört auf den Namen Bertram.
Rezept für gute Laune: ein Löffel Marmelade, zwei Minuten Sonne, niemandem davon erzählen.
An alle Fische: Bitte weitersagen, dass das Wasser im Bach heute besonders weich ist.
Ich sitze am anderen Ufer und winke. Wink ruhig zurück, dann winken wir beide.
Heute eine Wolke gesehen, die aussah wie eine Kuh. Dann kam eine Kuh, die aussah wie eine Wolke.
Falls du traurig bist: Setz dich ans Wasser. Es hat schon viele Geschichten gehört und noch keine weitererzählt.
Suche Mitspielerin für „Mensch ärgere dich nicht“. Ich ärgere mich wirklich nie.
Achtung, wichtige Durchsage: Du machst das sehr gut.
Schatzkarte: Geh nach Hause. Setz dich zu jemandem, den du magst. Fertig, Schatz gefunden.
Ich habe versucht, das Meer auszutrinken. Es war ein See. Mir ist trotzdem schlecht.
Wenn der Mond im Wasser liegt, darf man ihn nicht herausfischen. Ich habe es probiert. Er rutscht.
Liebe Grüße an deine Hühner. Wir kennen uns nicht, aber man hört nur Gutes.
Eines Tages findet jemand diese Flasche und lächelt. Na siehst du, hat geklappt.
Das hier ist meine siebte Flaschenpost. Auf die sechste hat ein Frosch geantwortet.
Danke, dass du auf das Tal aufpasst. Man merkt es sogar hier unten am Wasser.'''
dump('fish',dict(fish=fish,letters=FL.split('\n'))); FS={f['id']:f for f in fish}
# ---------------------------------------------------------------- Werkstuben + Rezepte
W='''muehle|Windmühle|2|0|Mahlt Futter für alle Tiere und klappert dabei gemütlich.|230
ws_marmelade|Erdbeer-Marmeladenküche|4|1|Hier blubbert der Sommer im Kupferkessel.|300
ws_baeckerei|Dorf-Bäckerei|4|2|Der Duft weckt das ganze Tal, sogar Fridolin.|380
ws_fischer|Fischerstube|8|3|Hier duftet es nach Rauch, Dill und Seemannsgeschichten.|1200
ws_gemuese|Gemüseküche|6|2|Hier köchelt, brutzelt und duftet der halbe Garten.|760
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
fischbrot|muehle|Fischbrot|4|2|weizen 2|4|Kleine Brotkugeln für die Angel. Die Fische sprechen von nichts anderem.
erdbeermarmelade|ws_marmelade|Erdbeermarmelade|4|5|walderdbeere 3|1|Ein Löffel davon, und der Tag fängt noch einmal von vorn an.
apfelmus|ws_marmelade|Apfelmus|5|10|apfel 3|1|Schmeckt wie früher bei Oma.
waldbeergelee|ws_marmelade|Waldbeerengelee|14|25|himbeere 2,blaubeere 2|1|Der ganze Waldrand in einem Glas.
goldkonfituere|ws_marmelade|Gold-Konfitüre|21|60|gold_erdbeere 3,honig 1|1|Sie leuchtet auf dem Frühstückstisch.
sternengelee|ws_marmelade|Sternengelee|23|45|sternkirsche 2,mondbeere 2|1|Prickelt auf der Zunge wie eine klare Nacht.
johannisgelee|ws_marmelade|Johannisbeergelee|9|15|johannisbeere 3|1|Zittert ein bisschen, aber nur vor Freude.
brombeermarmelade|ws_marmelade|Brombeermarmelade|15|25|brombeere 3|1|Dunkel wie eine Sommernacht und genauso süß.
gemuesesuppe|ws_gemuese|Gemüsesuppe|7|10|karotte 2,kartoffel 2,radieschen 1|1|Wärmt von innen, sogar die Ohren.
gurkensalat|ws_gemuese|Gurkensalat|7|12|gurke 3,kamille 1|1|So frisch, dass man beim Essen eine Brise spürt.
zwiebelkuchen|ws_gemuese|Zwiebelkuchen|8|18|zwiebel 3,weizen 2,ei 1|1|Man weint beim Schneiden und strahlt beim Essen.
ofengemuese|ws_gemuese|Buntes Ofengemüse|11|25|paprika 2,tomate 2,zwiebel 1|1|Brunos Spezialität. Er wirft es vorher dreimal in die Luft.
omas_rotkohl|ws_gemuese|Omas Rotkohl|13|30|rotkohl 2,apfel 1|1|Muss lange schmoren und wird von jedem Umrühren besser.
hochzeitssuppe|ws_gemuese|Hochzeitssuppe|15|35|karotte 2,kartoffel 1,ei 2,butter 1|1|Nach Elsbeths Rezept. Mit viel Petersilie und noch mehr Liebe.
feigensenf|ws_gemuese|Feigensenf|29|45|feige 2,honig 1|1|Süß und scharf zugleich, wie alle guten Geschichten.
rhabarberkuchen|ws_baeckerei|Rhabarberkuchen|6|16|rhabarber 2,weizen 2,ei 1|1|Außen Zucker, innen ein kleiner Schelm.
hochzeitstorte|ws_baeckerei|Hochzeitstorte|30|90|ei 3,butter 2,erdbeermarmelade 2,rose 2|1|Mehrere Stockwerke Glück. Bitte in der Nähe nicht niesen!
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
fischbroetchen|ws_fischer|Fischbrötchen|8|12|bachforelle 1,weizen 3,salat 1|1|Schmeckt nach Hafen, auch wenn hier gar keiner ist.
raeucherforelle|ws_fischer|Räucherforelle|9|20|bachforelle 2|1|Golden geräuchert über Apfelholz und guten Wünschen.
fischsuppe|ws_fischer|Fischersuppe|10|20|stichling 2,elritze 2,kartoffel 2|1|Ein Teller davon, und selbst der Regen klingt gemütlich.
krebssuppe|ws_fischer|Krebssüppchen|11|25|flusskrebs 2,karotte 2,milch 1|1|Rot wie ein Sonnenuntergang und mindestens so warm.
kraeuterfisch|ws_fischer|Kräuterforelle|13|30|regenbogenforelle 1,pfefferminze 1,kamille 1|1|Liegt auf dem Teller wie auf einer Sommerwiese.
hechtkloesschen|ws_fischer|Hechtklößchen|28|45|hecht 1,ei 1,weizen 2|1|So luftig, dass man sie festhalten sollte.
sternenpastete|ws_fischer|Sternenpastete|32|75|sternenfisch 1,traumweizen 2,butter 1|1|Beim Anschneiden funkelt es ein kleines bisschen.
fruehlingsstrauss|ws_binderei|Frühlingsstrauß|10|12|tulpe 2,sonnenblume 2|1|Sagt „Ich hab dich lieb“, ganz ohne Worte.
lavendelsaeckchen|ws_binderei|Lavendelsäckchen|11|20|lavendel 3|1|Unters Kopfkissen gelegt, bringt es sanfte Träume.
sternenkranz|ws_binderei|Sternenkranz|15|40|sternenblume 3,entenfeder 1|1|Glimmt im Dunkeln wie ein stilles Versprechen.
rosenkranz|ws_binderei|Rosenkranz|18|35|rose 3,klee 2|1|Aus Rosalies Lieblingsrosen gewunden.
kamillentee|ws_teestube|Kamillentee|14|10|kamille 2|1|Eine Umarmung in der Tasse.
pfefferminztee|ws_teestube|Pfefferminztee|15|15|pfefferminze 2,honig 1|1|Macht wache Augen und warme Hände.
apfelpunsch|ws_teestube|Apfelpunsch|19|25|apfel 2,orange 1|1|Dampft, duftet und macht gesprächig.
zitronenlimonade|ws_teestube|Zitronenlimonade|21|20|zitrone 2,honig 1|1|Prickelt wie der erste Ferientag.
mondscheintee|ws_teestube|Mondscheintee|38|50|mondlilie 2,holunderbeere 1|1|Schmeckt am besten, wenn man dabei schweigt.
kuschelsocken|ws_strickstube|Kuschelsocken|18|20|flauschwolle 2|1|Kalte Füße haben ab heute frei.
wollschal|ws_strickstube|Wollschal|19|30|schafwolle 2|1|Lang genug für zwei.
alpakadecke|ws_strickstube|Alpakadecke|31|60|alpakawolle 3|1|Wer daruntersitzt, will nie wieder aufstehen.
wolkenpulli|ws_strickstube|Wolkenpulli|32|75|wolkenwolle 2,schafwolle 1|1|So leicht, dass man ihn an windigen Tagen festhalten muss.
honigkerze|ws_kerzen|Honigkerze|22|15|honig 2|1|Brennt mit goldener, ruhiger Flamme.
rosenseife|ws_kerzen|Rosenseife|23|30|rose 2,ziegenmilch 1|1|Duftet wie ein Spaziergang durch den Ziergarten.
lavendelkerze|ws_kerzen|Lavendelkerze|24|25|lavendel 2,honig 1|1|Für Abende, die ein wenig länger dauern dürfen.
sternenlicht|ws_kerzen|Sternenlicht im Glas|34|60|sternenfeder 1,silbermandel 1,honig 1|1|Ein eingefangenes Funkeln. Es ist freiwillig geblieben.'''
R+='''
gefuellte_artischocke|ws_gemuese|Gefüllte Artischocke|58|50|artischocke 2,ziegenkaese 1|1|Außen Blätter, innen Käse, und in der Mitte ein Herz.
herzapfelkuchen|ws_baeckerei|Herzapfelkuchen|59|55|herzapfel 2,butter 1,weizen 2|1|Hält sich eine Woche, wenn man ihn gut versteckt.
strandrosentee|ws_teestube|Strandrosentee|61|40|strandrose 2,honig 1|1|Rosa wie der Abendhimmel über dem Meer.
olivenbrot|ws_baeckerei|Olivenbrot|64|45|weizen 3,olive 2|1|Geknetet mit vier Händen und einem alten Streit.
fischpfanne|ws_fischer|Fietes Fischpfanne|66|60|makrele 1,olive 1,tomate 2|1|Fiete sagt: „Schmeckt.“ Mehr Lob gibt es nicht.
muschelkette|ws_binderei|Muschelkette|66|55|muschel 2,perlenblume 1|1|Ein kleines Stück Meer zum Umhängen.
erbsensuppe|ws_gemuese|Erbsensuppe|70|45|zuckererbse 3,karotte 2|1|Genau abgezählt, damit jeder gleich viele Erbsen bekommt.
traumbeergelee|ws_marmelade|Traumbeergelee|76|60|traumbeere 3|1|Ein Löffel davon, und die Nacht wird weich.
schneelicht|ws_kerzen|Schneelicht|71|65|schneekristall 1,honig 1|1|Ein Licht aus Schnee, das nicht schmilzt.
zuckerwatteeis|ws_kaeserei|Zuckerwatteeis|78|60|zuckerwatte 2,milch 1|1|Eine Wolke in der Waffel.
maerchenmantel|ws_strickstube|Märchenmantel|86|120|wolkenwolle 2,alpakawolle 1,traumbeere 2|1|Er passt immer genau der, für die er gemacht wurde.
morgensternkuchen|ws_baeckerei|Morgensternkuchen|92|90|morgenstern 2,butter 1,ei 1|1|Er leuchtet so hell, dass man beim Essen keine Lampe braucht.'''
PL=dict(gefuellte_artischocke='Gefüllte Artischocken',herzapfelkuchen='Herzapfelkuchen',strandrosentee='Strandrosentee',olivenbrot='Olivenbrote',fischpfanne='Fischpfannen',muschelkette='Muschelketten',erbsensuppe='Erbsensuppen',traumbeergelee='Traumbeergelees',schneelicht='Schneelichter',maerchenmantel='Märchenmäntel',morgensternkuchen='Morgensternkuchen',gemuesesuppe='Gemüsesuppen',gurkensalat='Gurkensalate',zwiebelkuchen='Zwiebelkuchen',johannisgelee='Johannisbeergelees',brombeermarmelade='Brombeermarmeladen',hochzeitssuppe='Hochzeitssuppen',hochzeitstorte='Hochzeitstorten',zitronenlimonade='Zitronenlimonaden',raeucherforelle='Räucherforellen',fischsuppe='Fischersuppen',kraeuterfisch='Kräuterforellen',sternenpastete='Sternenpasteten',krebssuppe='Krebssüppchen',bauernbrot='Bauernbrote',honigkuchen='Honigkuchen',kuerbistorte='Kürbistorten',mondtorte='Mondtorten',fruehlingsstrauss='Frühlingssträuße',sternenkranz='Sternenkränze',rosenkranz='Rosenkränze',wollschal='Wollschals',alpakadecke='Alpakadecken',wolkenpulli='Wolkenpullis',honigkerze='Honigkerzen',lavendelkerze='Lavendelkerzen',rosenseife='Rosenseifen',erdbeerkuchen='Erdbeerkuchen',sternenlicht='Sternenlichter')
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
hundehuette|Hundehütte|3|180|10|1|||Mit rotem Dach und weichem Stroh. Hier wird von Knochen geträumt.
katzenkorb|Katzenkörbchen|6|240|12|1|||Mittagsschlaf, Nachmittagsschlaf, Abendschlaf: alles in einem Korb.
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
lichterbaum|Lichterbaum|3|420|26|1|winter||Hundert Lichter gegen eine einzige Dunkelheit.
feuerwerkskiste|Feuerwerkskiste|1|180|14|1|neujahr||Einmal antippen, und der Himmel lacht. Ganz ohne Streichhölzer.
glueckskleetopf|Glücksklee im Topf|1|120|11|1|neujahr||Vier Blätter: eins für dich, drei zum Verschenken.'''
D+='''
waescheleine|Wäscheleine|4|110|6|1|||Hier trocknen Socken, Schürzen und die Wolken von gestern.
briefkasten|Roter Briefkasten|5|130|7|1|||Nimmt nur gute Nachrichten an.
vogelbad|Vogelbad|7|210|10|1|||Pünktchens Badezimmer. Bitte vorher anklopfen.
lagerfeuer|Lagerfeuer|8|260|12|1|||Knistert leise und kennt alle alten Geschichten.
kraeuterspirale|Kräuterspirale|10|380|15|1|||Ein kleiner Spaziergang für die Nase.
buchsbaum_herz|Herzbäumchen|12|480|18|1|||Wird jeden Sonntag mit der Nagelschere frisiert.
buchsbaum_hase|Buchsbaum-Hase|14|640|22|1|||Er rührt sich nicht. Aber die Karotten werden weniger.
haengematte|Hängematte|15|920|29|2|||Wer sich hineinlegt, hat für heute frei.
strandkorb|Strandkorb|17|1200|35|1|||Das Meer ist weit. Der Strandkorb findet das nicht schlimm.
kaffeetafel|Kaffeetafel|19|1800|44|1|||Für drei gedeckt. Es passen aber immer alle dazu.
gewaechshaus|Gewächshaus|23|3600|74|2|||Hier drin ist immer ein kleines bisschen Mai.
baumhaus|Baumhaus|27|4800|88|2|||Zutritt nur mit Losung. Die Losung lautet „Keks“.
gluecksschwein|Glücksschweinchen|5|2500|40|1|||Tipp es ab und zu an. Es versteckt für sein Leben gern Geschenke.
teleskop|Kleines Teleskop|34|4200|82|1|||Aurelius sagt, der Mond winkt manchmal zurück.
leuchtturm|Leuchtturm|38|9000|140|1|||Sein Licht sagt jeden Abend: „Ich bin da.“
glockenbaum|Glockenbaum|44|9800|145|1|||Bei Wind spielt er ein Lied, das jeder von irgendwoher kennt.
karussell|Sternenkarussell|46|13500|190|2|||Dreht sich mit Musik. Das gelbe Pferdchen ist immer besetzt.'''
D+='''
postfahrrad|Luise, das Postrad|57|14000|200|1||r|Gelb, quietschvergnügt und nach dem Parken viel schneller.
anker|Hinnerks Anker|58|15000|210|1||r|Vierzig Jahre lang blank geputzt. Hält Boote und Brüder zusammen.
sandburg|Sandburg|60|16000|220|1||r|Mit sieben Türmen und einem Zimmer für jeden.
wetterhahn|Wetterhahn|62|17000|230|1|||Dreht sich in jede Richtung und bleibt trotzdem, wo er wohnt.
muschelbrunnen|Muschelbrunnen|64|24000|330|2|||Wer daran lauscht, hört das Meer und manchmal Fiete.
riesenbuch|Das große Buch|68|21000|270|1||r|Aufgeschlagen auf der Seite, die gerade die schönste ist.
feenhaus|Feenhäuschen|72|23000|290|1|||Hier wohnt Linnea. Bitte leise anklopfen.
spieluhr|Spieluhr|76|25000|310|1|||Sie kennt zwei Lieder. Das zweite ist noch nicht fertig.
regenbogen|Regenbogen|80|34000|430|2||r|Gut erzogen. Und ja, man kann darauf rutschen.
riesenrad|Riesenrad|86|42000|520|2||r|Von ganz oben sieht man, wie groß alles geworden ist.
heikestatue|Das Denkmal|96|50000|640|1|||Für die, die mit einem einzigen Beet angefangen hat.
maibaum|Maibaum|1|1|60|1|tag||Zwei Grad schief. Genau richtig.
muttertagsherz|Muttertagsherz|1|1|90|1|tag||Für die beste Mama der Welt.
geburtstagstorte|Geburtstagstorte|1|1|80|1|tag||Diese hier wird nie alle.
nikolausstiefel|Nikolausstiefel|1|1|60|1|tag||Ordentlich geputzt. Meistens.
adventskranz|Adventskranz|1|1|80|1|tag||Vier Kerzen, tausend Plätzchenkrümel.'''
_d=D.split('\n'); D='\n'.join(sorted([l for l in _d if not l.split('|')[6]],key=lambda l:int(l.split('|')[2]))+[l for l in _d if l.split('|')[6]])
decos=[]
for l in D.split('\n'):
    i,n,lv,c,ch,sz,se,fl,t=l.split('|'); st=0
    if ':' in c: c,st=c.split(':')
    decos.append(dict(id=i,name=n,level=int(lv),cost=int(c),stars=int(st),charm=int(ch),size=int(sz),season=se,rotatable='r' in fl,path='p' in fl,text=t))
dump('decorations',dict(decorations=decos)); DE={d['id']:d for d in decos}
# ---------------------------------------------------------------- Level
TITLES={1:'Neue Hofbesitzerin',3:'Fleißiges Gartenkind',5:'Freundin der Hühner',8:'Honigsammlerin',10:'Hofherrin mit Herz',12:'Lichtungswandlerin',15:'Sternengärtnerin',18:'Hüterin des Bachgartens',21:'Goldfinderin',24:'Festkönigin',26:'Seerosenfreundin',30:'Briefhüterin',34:'Sternenguckerin',38:'Liedersammlerin',42:'Nebelbezwingerin',46:'Seele des Erdbeertals',50:'Märchenbäuerin',60:'Gärtnerin der Träume',75:'Legende des Tals',57:'Freundin der Gezeiten',66:'Glöcknerin am Meer',78:'Weckerin der Feen',84:'Märchenerzählerin',90:'Herz des Sternensees',96:'Die mit dem Buch ohne Ende',100:'Königin aller Erdbeeren'}
def need(n): return rd((22+15*n+4.4*n**1.9)/1)
# Ab Level 10 braucht jedes Level mehr Zeit, damit neue Dinge ueber Monate verteilt freigeschaltet werden
def slow(n): return 1+max(0,min(n,25)-10)*.1+max(0,min(n,95)-25)*.24
levels=[]; tt=''
for n in range(1,101):
    tt=TITLES.get(n,tt); w_=need(n) if n<=50 else rd(need(50)*(1+.035*(n-50))); levels.append(dict(level=n,ep=rd(w_*slow(n)),worth=w_,taler=nice(15*n+3*n**1.35),stars=3 if n%10==0 else 2 if n%5==0 else 1,title=tt))
dump('levels',dict(levels=levels))
# ---------------------------------------------------------------- Zonen
zones=[dict(id=1,name='Heikes Hauptwiese',level=1,cost=0,text='Hier hat alles angefangen.',bonus='',parcelCost=60,parcelLevel=2),
dict(id=2,name='Der Erdbeer-Hain',level=6,cost=800,text='Alte Bäume, süße Beeren und leises Blätterrauschen.',bonus='Beeren und Obstbäume tragen hier 15 % mehr.',parcelCost=300,parcelLevel=6),
dict(id=3,name='Die Märchen-Lichtung',level=12,cost=3000,text='Wo Pilze leuchten und Eulen Geschichten erzählen.',bonus='Magische Pflanzen wachsen hier 20 % schneller und tragen 15 % mehr.',parcelCost=800,parcelLevel=12),
dict(id=4,name='Der Ziergarten am Bach',level=18,cost=8000,text='Rosalies verwunschener Garten zum Verweilen.',bonus='Dekorationen zaubern hier doppelt so viel Hof-Charme.',parcelCost=1700,parcelLevel=18),
dict(id=5,name='Der Spiegelsee',level=26,cost=18000,text='So still, dass sich die Wolken darin kämmen.',bonus='Tiere schenken dir hier 20 % mehr.',parcelCost=3200,parcelLevel=26),
dict(id=6,name='Der Sternenhügel',level=34,cost=32000,text='Näher kommt man den Sternen zu Fuß nicht.',bonus='Magische Pflanzen wachsen hier 20 % schneller und tragen 15 % mehr.',parcelCost=5200,parcelLevel=34),
dict(id=7,name='Die Sonnenfelder',level=10,cost=2200,text='Goldenes Korn bis zum Horizont, und mittendrin ganz viel Unkraut.',bonus='Feldpflanzen ohne Magie, auch Getreide und Gemüse, tragen hier 15 % mehr. Nur Beeren mögen es lieber schattig.',parcelCost=450,parcelLevel=10),
dict(id=8,name='Der alte Pilzwald',level=22,cost=13000,text='So dicht, dass sogar die Sonne anklopfen muss.',bonus='An den Fundstellen im Wald sammelst du doppelt so viel.',parcelCost=2200,parcelLevel=22),
dict(id=9,name='Das Winterwunderland',level=46,cost=60000,text='Hier liegt das ganze Jahr Schnee, und keiner weiß, warum.',bonus='In der klaren Luft arbeiten Werkstätten 20 % schneller.',parcelCost=7500,parcelLevel=46),
dict(id=10,name='Das Apfeltal',level=54,cost=90000,text='Hinter dem Berg, wo Jettes Oma Mathilde wohnt.',bonus='Obstbäume tragen hier 25 % mehr.',parcelCost=11000,parcelLevel=54),
dict(id=11,name='Die Muschelbucht',level=62,cost=130000,text='Wo der Bach endlich ankommt und das Land aufhört.',bonus='Im Meer beißen besondere Fische, und Tiere schenken dir hier 20 % mehr.',parcelCost=15000,parcelLevel=62),
dict(id=12,name='Das Feental',level=78,cost=190000,text='Man findet es nur mit geschlossenen Augen.',bonus='Magische Pflanzen wachsen hier 25 % schneller und tragen 25 % mehr.',parcelCost=20000,parcelLevel=78)]
NEEDS={2:1,3:2,4:3,5:4,6:5,7:2,8:4,9:6,10:6,11:8,12:8}
FINDS={1:'klee walderdbeere kamille himbeere',2:'himbeere johannisbeere brombeere haselnuss holunderbeere',3:'mondbeere sternenblume blaubeere waldpilz honigklee',4:'pfefferminze margerite lavendel vergissmeinnicht lindenbluete',5:'entenfeder schwanenfeder pfefferminze holunderbeere vergissmeinnicht',6:'sternenblume sternkirsche silbermandel mondlilie regenbogenstaub',7:'weizen hafer sonnenblume mais klee',8:'waldpilz haselnuss brombeere walnuss trueffel blaubeere',9:'haselnuss kristallmohn silbermandel sternenfeder gluecksklee',10:'apfel birne holunderbeere goldapfel gluecksklee',11:'strandrose hering schwanenfeder lavendel margerite muschel',12:'traumbeere feenorchidee mondbeere regenbogenstaub wolkenwolle zuckerwatte'}
for z in zones: z['needs']=NEEDS.get(z['id'],0); z['chapter']={8:7,9:20,10:27,11:31,12:39}.get(z['id'],0); z['finds']=FINDS[z['id']].split(); z['hello']=[]
rep=[dict(id='brunnen',name='Der alte Brunnen',zone=1,cost=25,level=1,items=[],text='Ein neues Seil, eine neue Kurbel, und das Wasser singt wieder.'),
dict(id='bruecke',name='Die Holzbrücke',zone=1,cost=450,level=6,items=[],text='Sie führt über den Bach hinüber in den Erdbeer-Hain.'),
dict(id='quelle',name='Die versiegte Quelle',zone=4,cost=5000,level=18,items=[],text='Hinter Laub und Steinen wartet das Wasser schon ungeduldig.'),
dict(id='bootshaus',name='Das Bootshaus',zone=5,cost=12000,level=28,items=[],text='Neue Bretter, neue Taue, und die „Seerose“ schwimmt wieder.'),
dict(id='sternwarte',name='Die Sternwarte',zone=6,cost=24000,level=34,items=[],text='Eine neue Linse, damit der Himmel wieder näher rückt.'),
dict(id='fischerhaus',name='Fietes Fischerhaus',zone=11,cost=60000,level=62,items=[],text='Links ein neues Dach, rechts ein neues Dach und in der Mitte zwei Brüder.'),
dict(id='feenbaum',name='Der Feenbaum',zone=12,cost=85000,level=78,items=[],text='Neue Treppen, sehr kleine Türen und ganz oben ein sehr großes Buch.')]
ZO={z['id']:z for z in zones}; RP={r['id']:r for r in rep}
dump('items',dict(items=items))
# ---------------------------------------------------------------- Geschichte
SP=dict(h='heike',p='puenktchen',f='fridolin',b='berta',l='flora',j='jonas',c='clara',o='lotte',k='hinnerk',a='aurelius',r='rosalie',e='erzaehler',K='knut',F='frieda',A='anton',M='mila',O='oskar',G='greta',B='bruno',J='jette',m='mathilde',u='pauline',n='enno',i='fiete',t='linnea'); MO={'+':'froehlich','?':'neugierig','~':'geruehrt','!':'stolz','*':'ueberrascht'}
def line(s,ctx):
    m=re.match(r'^([hpfbljcokareKFAMOGBJmunit])([+?~!*]) (.+)$',s)
    if not m: raise SystemExit(f'Zeile kaputt [{ctx}]: {s!r}')
    md=MO[m[2]]
    if m[1].isupper(): md=dict(geruehrt='froehlich',ueberrascht='neugierig').get(md,md)  # Helfer haben drei Gesichter
    return dict(speaker=SP[m[1]],mood=md,text=m[3])
def goals(s):
    out=[]
    for g in s.split(','):
        q=g.strip().split(':'); out.append(dict(type=q[0],target=q[1] if len(q)==3 else '',amount=int(q[-1])))
    return out
chapters=[]; cur=None; q=None; mode=None
for bk in(1,2,3,4,5):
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
        q['taler']=nice(20+16*L**1.32); q['ep']=max(12,rd(need(L)*.20*(1+(slow(L)-1)*.5))); q['stars']=0
    c['quests'][-1]['stars']=2; c['rewardStars']=3+c['number']//4; c['rewardTaler']=nice(60+45*L**1.3)
dump('story_chapters',dict(chapters=chapters))
# ---------------------------------------------------------------- Freundschaft, Tagebuch
NAMES=dict(fridolin='Opa Fridolin',berta='Bäckerin Berta',flora='Kräuterfee Flora',jonas='Schreiner Jonas',clara='Markthändlerin Clara',lotte='Lotte',hinnerk='Kapitän Hinnerk',aurelius='Aurelius',rosalie='Großtante Rosalie',mathilde='Oma Mathilde',pauline='Postbotin Pauline',enno='Enno',fiete='Fiete',linnea='Linnea')
MEET=dict(fridolin=1,jonas=1,berta=3,clara=3,flora=6,lotte=11,hinnerk=12,aurelius=15,rosalie=19,mathilde=29,pauline=29,enno=31,fiete=32,linnea=39)
WHERE=dict(fridolin='Plaudert gern über früher und spielt auf dem Kamm.',berta='Backt mit Herz und schimpft mit verbranntem Kuchen.',flora='Spricht leise, weil das Moos so gut zuhört.',jonas='Sagt wenig und baut dafür umso mehr.',clara='Handelt mit allem, am liebsten mit guter Laune.',lotte='Stellt fünfhundertzwölf Fragen am Tag.',hinnerk='Ein alter Seebär mit weichem Kern.',aurelius='Zählt Sterne und verlegt gelegentlich welche.',rosalie='Hat dir das schönste Geschenk der Welt gemacht.',mathilde='Spuckt Apfelkerne weiter als jede andere.',pauline='Siebzehn Hügel, zwei Fahrräder und nie ein Brief zu spät.',enno='Zählt Wellen, am liebsten bis elf.',fiete='Sagt erst einmal Nö. Und meint oft Ja.',linnea='Passt in eine Teetasse und hat Platz für alle Geschichten.')
friends=[]
for ln in open('friends.txt',encoding='utf-8').read().split('\n'):
    if not ln.strip(): continue
    if ln[0]=='@': i,g=[x.strip() for x in ln[1:].split('|')]; fr=dict(id=i,name=NAMES[i],chapter=MEET[i],text=WHERE[i],gifts=[x.strip() for x in g.split(',')],episodes=[]); friends.append(fr)
    elif re.match(r'^\d ',ln): _t=[x.strip() for x in ln[2:].split('|')]; fr['episodes'].append(dict(title=_t[0],chapter=int(_t[1]) if len(_t)>1 else 0,lines=[]))
    else: fr['episodes'][-1]['lines'].append(line(ln,'friends'))
diary=[dict(title=a,text=b) for a,b in (l.split('|') for l in open('diary.txt',encoding='utf-8').read().strip().split('\n'))]
dump('friends',dict(friends=friends)); dump('diary',dict(pages=diary))
# ---------------------------------------------------------------- Hofgeschichten: kleine Augenblicke zwischendurch
HLV=dict(knut=3,frieda=4,anton=5,mila=7,oskar=9,greta=12,bruno=16,jette=20)
moments=[]; mo=None
for ln in open('momente.txt',encoding='utf-8').read().split('\n'):
    if not ln.strip(): continue
    if ln.startswith('# '):
        p=[x.strip() for x in ln[2:].split('|')]; it,n=p[2].split(); nd=p[3].split() if len(p)>3 else []
        mo=dict(id='m%02d'%(len(moments)+1),title=p[0],level=int(p[1]),chapter=1,helpers=[x for x in nd if x in HLV],pets=[x for x in nd if x in('hund','katze')],fishing='angel' in nd,zone=max([0]+[int(x[6:]) for x in nd if x.startswith('gebiet')]),item=it,count=int(n),taler=nice(20+12*int(p[1])),lines=[]); moments.append(mo)
    else: mo['lines'].append(line(ln,'momente'))
for m in moments:
    for l in m['lines']:
        if l['speaker'] in MEET: m['chapter']=max(m['chapter'],MEET[l['speaker']]+1)
        if l['speaker'] in HLV and l['speaker'] not in m['helpers']: raise SystemExit('Helfer fehlt: '+m['title'])
    if m['zone']: m['level']=max(m['level'],ZO[m['zone']]['level'])
    m['level']=max([m['level']]+[HLV[h] for h in m['helpers']])
zo=None
for ln in open('gebiete.txt',encoding='utf-8').read().split('\n'):
    if ln.startswith('# '): zo=next(z for z in zones if z['id']==int(ln[2:].split('|')[0]))
    elif ln.strip(): zo['hello'].append(line(ln,'gebiete'))
dump('zones',dict(zones=zones,repairs=rep))
moments.sort(key=lambda m:m['level'])
dump('moments',dict(moments=moments))
# ---------------------------------------------------------------- Post, Maerchen, besondere Tage, Advent
def stack(t): i,n=t.split(); return dict(id=i,count=int(n))
def blocks(f):
    out=[]
    for ln in open(f,encoding='utf-8').read().split('\n'):
        if ln.startswith('@ '): out.append(([x.strip() for x in ln[2:].split('|')],[]))
        elif ln.strip(): out[-1][1].append(ln)
    return out
letters=[]
for (von,wer,kap,it),t in blocks('post.txt'): letters.append(dict(id='p%02d'%(len(letters)+1),sender=von,portrait=wer,chapter=max(int(kap),MEET.get(wer,0)+1 if wer in MEET else 0),text='\n'.join(t),gift=stack(it)))
letters.sort(key=lambda l:l['chapter'])
teile={}; k_=None
for ln in open('postteile.txt',encoding='utf-8').read().split('\n'):
    if ln in('A','M','Z'): k_=teile.setdefault(ln,[])
    elif ln.strip(): k_.append(ln)
dump('letters',dict(letters=letters,hello=teile['A'],middle=teile['M'],bye=teile['Z']))
tales=[]
for (ti,wer,bild),t in blocks('maerchen.txt'): tales.append(dict(id='s%02d'%(len(tales)+1),title=ti,teller=wer,picture=bild,pages=t))
dump('tales',dict(tales=tales))
days=[]
for (i,n,regel,dauer,deko,gab,eff,tx),t in blocks('tage.txt'):
    d=dict(id=i,name=n,text=tx,date=0,easter=-999,month=0,weekday=0,nth=0,length=int(dauer),decoration=deko,gifts=[stack(x) for x in gab.split(',')],effect=eff,lines=[line(x,'tage') for x in t])
    if regel.startswith('ostern'): d['easter']=int(regel[6:])
    elif '.' in regel: m_,_,n_=regel.split('.'); d['month']=int(m_); d['nth']=int(n_)
    else: d['date']=int(regel)
    d['chapter']=max([0]+[MEET.get(l['speaker'],0)+(1 if l['speaker'] in MEET else 0) for l in d['lines'] if l['speaker'] not in('heike','puenktchen','erzaehler')])
    days.append(d)
advent=[dict(day=k+1,gift=stack(a),text=b) for k,(a,b) in enumerate(l.split('|') for l in open('advent.txt',encoding='utf-8').read().strip().split('\n'))]
BD='''e* An diesem Morgen ist der Hof verdächtig still. Alle Fensterläden sind zu, und hinter der Scheune kichert jemand.
p! ÜBERRASCHUNG!
e+ Aus jedem Busch springt jemand hervor. Sogar aus dem Regenfass. Das war Fridolin, und er bereut es ein wenig.
b+ Alles Gute zum Geburtstag, Kindchen! Drei Stockwerke! Und die Kerzen habe ich nicht gezählt. Eine Dame zählt man nicht.
j~ Alles Gute, Heike. Schön, dass es dich gibt.
p~ Ich habe das ganze Jahr überlegt, was ich dir schenke. Und dann ist mir eingefallen: Du hast mir ja schon alles geschenkt. Ein Nest. Und dich.
h~ Ach, ihr Lieben. Mehr als das hier habe ich mir nie gewünscht.
e~ Und dann singt das ganze Tal. Fridolin zu tief, Clara zu laut und Pünktchen am allerschönsten.'''
dump('calendar',dict(days=days,advent=advent,birthday=[line(x,'geburtstag') for x in BD.split('\n')]))
# ---------------------------------------------------------------- Feste
def ev(id,name,months,text,letter,tasks,dec,effect): return dict(id=id,name=name,months=months,text=text,letter=letter,effect=effect,decorations=dec,tasks=[dict(id=f'{id}_{k+1}',title=t,goal=goals(g)[0],taler=0,ep=0,stars=s) for k,(t,g,s) in enumerate(tasks)])
events=[ev('fruehling','Frühlingsblüte',[3,4,5],'Das Tal reibt sich die Augen und zieht sein schönstes Kleid an.','Liebe Heike, die ersten Blüten sind da! Komm, wir schmücken das Tal, bis sogar die Schnecken staunen. Deine Clara',[('Blütenmeer','harvest:tulpe:20',1),('Frühjahrsputz','clear:6',1),('Durstige Knospen','water:40',1),('Osterüberraschung','collect:ei:16',1),('Ein Nest im Gras','build:deko_osternest:2',2)],['osternest'],'blueten'),
ev('sommer','Das große Erdbeerfest',[6,7,8],'Alles ist rot, süß und voller Lachen.','Mein liebes Kind, heute ist kein Tag für Sorgen. Heute ist ein Tag für Erdbeeren! Deine Berta',[('Rote Berge','harvest:walderdbeere:60',1),('Marmeladenzeit','craft:erdbeermarmelade:6',1),('Kuchen für alle','craft:erdbeerkuchen:3',1),('Festgäste','order:8',1),('Wimpel im Wind','build:deko_erdbeerfahne:2',2)],['erdbeerfahne'],'erdbeeren'),
ev('herbst','Goldener Herbst',[9,10,11],'Die Blätter tanzen, und in jeder Küche duftet es.','Heike! Die Blätter fallen, und ich habe jedes einzeln begrüßt. Hilfst du mir beim Ernten? Dein Fridolin',[('Goldene Felder','harvest:weizen:60',1),('Apfelernte','collect:apfel:12',1),('Körbe voller Karotten','harvest:karotte:30',1),('Gemütliche Tiere','pet:15',1),('Leuchtende Gesichter','build:deko_kuerbislaterne:2',2)],['kuerbislaterne'],'laub'),
ev('winter','Winterzauber',[12,1,2],'Sanfte Flocken fallen, und in jedem Fenster steht ein Licht.','Liebste Heike, wenn es draußen still wird, hört man das Glück am besten. Zünde ein Licht an. Deine Flora',[('Wärme verschenken','order:8',1),('Brot für den Winter','craft:bauernbrot:6',1),('Vorräte für die Tiere','craft:futter_koerner:12',1),('Kuschelstunde','pet:20',1),('Ein Freund aus Schnee','build:deko_schneemann:2',2)],['schneemann','lichterbaum'],'schnee'),
ev('neujahr','Neujahrsfest',[],'Das neue Jahr klopft an, und der Himmel zieht sein Glitzerkleid an.','Liebe Heike, ein neues Jahr ist wie ein frisch geharktes Beet: Alles ist möglich. Ich wünsche dir Sonne, Regen zur rechten Zeit und jeden Tag etwas zum Lachen. Dein Fridolin',[('Klee für alle','harvest:klee:20',1),('Süß ins neue Jahr','craft:erdbeermarmelade:4',1),('Guter Vorsatz: mehr Wasser','water:30',1),('Alles Gute, ihr Lieben','pet:12',1),('Es darf funkeln','build:deko_feuerwerkskiste:1',2)],['feuerwerkskiste','glueckskleetopf'],'feuerwerk')]
for e in events: e.update({'from':0,'to':0,'hello':[],'again':[]})
events[-1].update({'from':1228,'to':110,'hello':[line(x,'neujahr') for x in '''e* Über der Mühle zischt etwas. Und dann ist der ganze Himmel voller Sterne.
p! FEUERWERK! Heike! Das neue Jahr klopft an! Es ist noch ganz frisch! Noch nicht einmal ausgepackt!
h~ Dann auf ein gutes neues Jahr, Pünktchen.
p+ Ich habe ein Geschenk für dich! Es hat vier Beine und einen Hut und quiekt nicht. Meistens.
h* Ein Glücksschweinchen!
p! Es bringt Glück! Tipp es ab und zu an. Es versteckt nämlich Geschenke!'''.split('\n')],'again':[line(x,'neujahr') for x in '''e* Über der Mühle zischt etwas. Und dann ist der ganze Himmel voller Sterne.
p! FEUERWERK! Heike! Schon wieder ein neues Jahr! Und wir sind immer noch da!
h~ Und das ist das Allerschönste daran.
p+ Ich habe Glücksklee gepflückt. Für jeden Monat ein Blatt. Und dann habe ich mich verzählt. Es sind mehr.'''.split('\n')]})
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
land|Weites Land|land|3,12,30,50,80|Lege {0} Flecken Wildnis frei.
deko|Künstlerin des Gartens|build:deko|5,20,60,150|Stelle {0} Dekorationen auf.
charme|Verzauberter Hof|charme|50,250,800,2000|Erreiche {0} Hof-Charme.
tagebuch|Rosalies Spuren|diary|3,8,16,24|Finde {0} Tagebuchseiten.
angeln|Petri Heil|fish|10,50,200,600|Angle {0} Fische.
fischbuch|Das große Fischbuch|fishbook|4,7,11,15,21|Entdecke {0} verschiedene Fische.
helfer|Viele fleißige Hände|helper|25,200,1000,4000|Lass deine Helfer {0}-mal mit anpacken.
freunde|Ein Tal voller Freunde|friend|2,8,20,36,70,112|Erlebe {0} Freundschaftsgeschichten.
geschichte|Das Geheimnis des Erdbeertals|quest|12,36,60,120,168,228,288|Erlebe {0} Aufgaben der Geschichte.
post|Die volle Briefkiste|post|3,15,40,80|Bekomme {0} Briefe.
maerchen|Es war einmal|tale|2,8,16,24|Lies {0} Märchen.
augenblicke|Kleine Augenblicke|moment|3,10,20,37,60,80|Erlebe {0} kleine Hofgeschichten.'''
dump('achievements',dict(achievements=[dict(id=i,name=n,goal=g,steps=[int(x) for x in s.split(',')],text=t) for i,n,g,s,t in (l.split('|') for l in ACH.split('\n'))]))
# ---------------------------------------------------------------- Helfer
# id|Name|Level|Lohnfaktor|Koennen|Text
HE='''knut|Knut|3|1|giessen|Ein Bär von einem Mann, der mit jeder Blume leise spricht.
frieda|Frieda|4|1|saeen|Sät so schnurgerade, dass die Regenwürmer staunen.
anton|Anton|5|1|ernten|Erntet seit fünfzig Sommern und freut sich noch über jede Beere.
mila|Mila|7|1.2|tiere|Alle Tiere laufen ihr nach. Sogar die Schnecken geben sich Mühe.
oskar|Oskar|9|1.2|obst|Klettert schneller als jedes Eichhörnchen und ist sehr stolz darauf.
greta|Greta|12|1.15|saeen giessen|Singt beim Säen und pfeift beim Gießen. Meistens dasselbe Lied.
bruno|Bruno|16|1.15|giessen ernten|War früher Zirkuskoch. Jongliert heimlich mit Tomaten.
jette|Jette|20|1.3|saeen giessen ernten|Kann einfach alles und sagt trotzdem immer: „Ach, das bisschen.“'''
HL='''knut
k+ Moin. Ich bin Knut. Große Hände, große Kanne, viel Geduld.
h? Und du möchtest wirklich all meine Pflanzen gießen?
k! Alle. Ich sag jeder einzeln Guten Morgen. Sonst schmeckt das Wasser nicht.
frieda
k+ Hallo Heike! Ich bin die Frieda. In meiner Schürze ist Platz für dreihundert Samenkörner.
h* Dreihundert? Hast du sie gezählt?
k! Zweimal. Beim zweiten Mal waren es dreihundertzwei. Zwei hatten sich versteckt.
anton
k+ Grüß dich, Mädchen. Der Anton bin ich. Man sagt, hier gibt es was zu ernten.
h+ Und ob! Schaffst du das denn mit deinem Rücken?
k! Mein Rücken beschwert sich nur, wenn er nichts zu tun hat. Her mit dem Korb!
mila
k+ Hallo! Ich bin Mila. Deine Hühner haben mir schon alles über dich erzählt.
h* Ach herrje. Was denn?
k? Dass du sehr gut kraulst. Beim Frühstück könntest du allerdings schneller sein. Ich übernehme das gern!
oskar
k+ Hallo Heike! Ich bin Oskar, und ich klettere auf jeden Baum im Tal. Auf manche sogar zweimal.
h? Und kommst du auch wieder herunter?
k! Bisher schon! Und immer mit vollen Taschen. Die Früchte teile ich ehrlich, versprochen.
greta
k+ Da bin ich! Greta. Ich säe, ich gieße, und dazu wird gesungen.
h+ Wie schön! Kennst du viele Lieder?
k? Eins. Aber das kann ich richtig gut.
bruno
k+ Seid gegrüßt! Bruno, ehemals Zirkus Sternenzelt. Ich gieße, ich ernte, und ich lasse fast nie etwas fallen.
h? Fast nie?
k! Einmal eine Torte. Seitdem mögen mich die Ponys.
jette
k+ Hallo Heike, ich bin die Jette. Säen, gießen, ernten: Ich nehm einfach alles.
h* Alles auf einmal? Wie schaffst du das nur?
k+ Ach, das bisschen. Hauptsache, du setzt dich mal in den Schatten und trinkst einen Tee.'''
HS='''knut|Guten Morgen, Tulpe. Guten Morgen, Karotte. Oh, guten Morgen, Heike!|Die da hinten hatte Durst. Hat sie mir selbst gesagt.|Langsam gießen. Pflanzen verschlucken sich sonst.
frieda|Immer schön zwei Fingerbreit Abstand. Auch Samen brauchen ihre Ruhe.|Ich habe ein Korn verloren. Wenn hier morgen etwas wächst, war ich das.|Riechst du das? So duftet Erde, die sich freut.
anton|Reif ist, was von selbst in die Hand fällt. Der Rest braucht noch ein Märchen.|Eine für den Korb, eine für … nein, nein, alle für den Korb.|Früher war alles schwerer. Vor allem die Kürbisse.
mila|Pst, das Schaf erzählt gerade von seinem Traum.|Alle satt, alle gekrault, alle gezählt. Eines hat zweimal gerufen.|Ich habe Stroh im Haar? Das ist Absicht. Falls jemand Hunger bekommt.
oskar|Von da oben sieht man bis zum Mittagessen!|Ein Apfel ist mir auf den Kopf gefallen. Mir fiel dabei leider gar nichts ein.|Rate mal, wie viele Kerne in meiner Hosentasche sind!
greta|La la la, wachs für mich! Weiter geht der Text nicht.|Der Refrain ist für die Radieschen. Die mögen es rhythmisch.|Wer singt, wird beim Gießen nur halb so nass.
bruno|Und jetzt: drei Tomaten gleichzeitig! Ohne Netz! Nein, keine Sorge.|Applaus ist nicht nötig. Na gut, ein kleiner.|Im Zirkus hatte ich einen Löwen. Er hieß Gurke.
jette|Setz dich ruhig, ich hab das hier.|Ach, das bisschen! Das mach ich doch vor dem Frühstück.|Schön hast du es hier. Wirklich. Das wollte ich nur einmal sagen.'''
helpers=[]
for l in HE.split('\n'):
    i,n,lv,w,sk,t=l.split('|'); helpers.append(dict(id=i,name=n,level=int(lv),wage=float(w),text=t,skills=sk.split(),hello=[],sayings=[]))
HP={h['id']:h for h in helpers}; cur=None
for l in HL.split('\n'):
    if l in HP: cur=HP[l]
    else: cur['hello'].append(dict(speaker='heike' if l[0]=='h' else cur['id'],mood={'+':'froehlich','?':'neugierig','!':'stolz','*':'ueberrascht'}[l[1]],text=l[3:]))
for l in HS.split('\n'): p=l.split('|'); HP[p[0]]['sayings']=p[1:]
dump('helpers',dict(helpers=helpers))
# ---------------------------------------------------------------- Hund und Katze
P=lambda x:[dict(speaker={'h':'heike','p':'puenktchen','e':'erzaehler'}[l[0]],mood={'+':'froehlich','?':'neugierig','~':'geruehrt','!':'stolz','*':'ueberrascht'}[l[1]],text=l[3:]) for l in x.split('\n')]
pets=[dict(id='hund',name='Krümel',level=3,house='hundehuette',title='Ein Gast am Gartenzaun',lines=P('''p* Piep! Heike! Da sitzt jemand am Gartenzaun. Mit Ohren!
e+ Ein kleiner Hund schaut herüber. Sein Schwanz wedelt so schnell, dass man ihn kaum sieht.
h~ Na, du? Hast du dich verlaufen?
e+ Der Hund legt den Kopf schief, setzt sich auf Heikes Füße und bleibt dort einfach sitzen.
p? Ich glaube, er hat sich nicht verlaufen. Ich glaube, er ist angekommen.
h+ Dann heißt du ab heute Krümel. Willkommen zu Hause, mein Kleiner!'''),
 texts=['{0} wirft sich auf den Rücken: Bauch, bitte!','{0} wedelt so doll, dass der ganze Hund mitwackelt.','{0} drückt die Nase in deine Hand. Feucht, aber herzlich.','{0} hat dir etwas Wichtiges zu sagen: Wuff!','{0} bringt dir einen Stock. Es ist der beste Stock der Welt.'],
 find='{0} hat etwas für dich ausgebuddelt:'),
 dict(id='katze',name='Mimi',level=6,house='katzenkorb',title='Samtpfoten',lines=P('''p* Heike, nicht bewegen! Auf deinem Strohhaufen liegt eine … eine … KATZE!
h+ Oh, wie hübsch sie ist! Keine Angst, Pünktchen. Sie schläft doch.
e+ Die Katze öffnet ein Auge, betrachtet das Rotkehlchen und schließt es wieder. Zu viel Aufwand.
p! Sie hat mich angesehen. Ich glaube, wir haben uns auf Frieden geeinigt.
h~ Möchtest du bleiben, kleine Mimi? Hier ist es warm, und Milch gibt es auch.
e+ Mimi gähnt, streckt sich und streicht einmal um Heikes Beine. Das heißt: Ja.'''),
 texts=['{0} schnurrt wie eine kleine Mühle.','{0} blinzelt dir langsam zu. Das ist Katzensprache für „Ich hab dich lieb“.','{0} erlaubt dir drei Streichler. Na gut, vier.','{0} hat heute schon viel geschlafen und ist davon sehr müde.','{0} tut so, als wäre das Zufall gewesen, und kommt noch einmal vorbei.'],
 find='{0} legt dir ein Geschenk vor die Füße:')]
dump('pets',dict(pets=pets))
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
hinnerk|fish|Seemannsgarn und Angelschnur|Meine Angel und ich sind heute beide ein büschen steif, min Deern. Fängst du mir ein paar?|Donnerwetter! So einen Fang hatte ich zuletzt, als ich noch Haare auf dem Kopf hatte.
lotte|fish|Fische zählen|Ich will wissen, wie viele Fische im Wasser sind! Wir müssen sie nur alle einmal kurz herausholen und zählen.|Das waren schon ganz viele! Den Rest schätze ich. Ungefähr eine Million.
puenktchen|fish|Ein Vogel am Wasser|Piep! Ich bin ein Rotkehlchen und kein Reiher. Aber neugierig bin ich trotzdem. Angelst du ein bisschen?|Hui, wie die zappeln! Ich bleibe lieber bei Krümeln.
hinnerk|harvest|Kombüsendienst|In meiner Kombüse herrscht Flaute. Etwas Frisches wäre fein.|Jetzt gibt es Eintopf. Und du bist eingeladen.
aurelius|craft|Eine wissenschaftliche Angelegenheit|Für meine heutige Beobachtung benötige ich dringend etwas Stärkendes. Rein wissenschaftlich, versteht sich.|Hervorragend! Das Ergebnis lautet: köstlich.
aurelius|harvest|Seltene Studien|Dürfte ich um ein paar Exemplare bitten? Ich möchte sie vermessen. Und dann vermutlich essen.|Erstaunlich! Sie sind genau so groß wie ihre Schatten!
rosalie|harvest|Rosalies Körbchen|Meine Knie sind heute ein wenig müde, mein Herz. Pflückst du für mich mit?|Danke, mein Schatz. Du machst das alles so viel schöner, als ich es je konnte.
rosalie|craft|Wie früher|Ich hätte solche Lust auf etwas, das nach zu Hause schmeckt.|Genau so. Ein bisschen schief und voller Liebe.'''
SQ+='''
mathilde|collect|Mathildes Obstkorb|Kindchen, mein Korb ist leer, und mit leerem Korb laufe ich schief.|So. Jetzt laufe ich wieder gerade. Na ja. Fast.
mathilde|craft|Für den Berg|Ich muss heute noch über den Berg. Mit nichts im Magen? Das kannst du mir nicht antun!|Ich nehme die Hälfte für unterwegs. Und die andere Hälfte jetzt.
pauline|order|Eilige Zustellung|Heike! Alle fragen, wann deine Lieferungen kommen! Und ich bin nur eine! Mit zwei Luisen!|Zugestellt! Und ich habe nur EINE Hecke mitgenommen!
pauline|sell|Paketwetter|Bei schönem Wetter verschicken alle Pakete. Hilfst du mir, die Körbe voll zu machen?|Luise quietscht schon vor Freude! Oder wegen der Kette. Danke!
enno|fish|Weiter als elf|Ich will heute mehr Fische fangen als elf! Aber ab elf brauche ich Hilfe beim Zählen!|Das waren ja VIEL mehr! Ich habe zweimal bis elf gezählt und dann noch ein bisschen!
enno|collect|Schätze suchen|Ich sammle Schätze! Schätze sind Sachen, die man mag. Bringst du mir welche?|Boah! Die kommen in den Stiefel! Kalle passt darauf auf!
fiete|fish|Fisch|Brauch Fisch.|Guter Fisch.
fiete|craft|Nix Besonderes|Hätt gern was Warmes. Muss nix Besonderes sein. … Kann aber.|Hm. War was Besonderes. Sag's keinem.
linnea|harvest|Ein Blütenbett|Mein Bett ist verwelkt! Das passiert, wenn man in Blumen schläft. Hilfst du mir, ein neues zu machen?|Es ist so weich! Und wenn ich mich umdrehe, duftet es!
linnea|water|Der leise Regen|Wenn du gießt, setze ich mich manchmal heimlich unter ein Blatt. Das klingt so schön. Gießt du heute ein bisschen mehr?|Das war das schönste Konzert der Woche! Ich bin nur ein kleines bisschen nass.'''
sq=[dict(giver=a,type=b,title=c,start=d,done=e) for a,b,c,d,e in (l.split('|') for l in SQ.split('\n'))]
DQ='''harvest|Ernte {0} {1}.
water|Gieße {0}-mal deine Pflanzen.
order|Erfülle {0} Bestellungen.
fish|Angle {0} Fische.
pet|Streichle deine Tiere {0}-mal.
sell|Verkaufe {0} Waren.
feed|Füttere deine Tiere {0}-mal.
craft|Stelle {0} Dinge in Mühle oder Werkstuben her.
collect|Sammle {0} Tierprodukte oder Früchte.'''
dump('side_quests',dict(sideQuests=sq,daily=[dict(type=a,text=b) for a,b in (l.split('|') for l in DQ.split('\n'))]))
tips=['Bei Regen werden alle Pflanzen von ganz allein gegossen.','Ein größeres Beet spart Saatgut, viele kleine Beete geben zusammen mehr Ernte.','Alles, was du baust, kannst du später verschieben, drehen oder ins Lager legen.','Am Markt ist jeden Tag etwas anderes besonders gefragt.','Tippe doppelt auf die Wiese, und die Kamera findet Heike wieder.','Pausen schaden nie. Deine Pflanzen warten geduldig und welken nicht.','In der Wildnis verstecken sich Seiten aus Rosalies Tagebuch.','Freunde freuen sich jeden Tag über ein kleines Geschenk.','Je mehr Hof-Charme, desto häufiger bringt Pünktchen dir Überraschungen.','Mit Hof-Mist reifen Pflanzen schneller. Tiere machen ihn ganz umsonst.','Magische Pflanzen fühlen sich auf der Märchen-Lichtung am wohlsten.','Deinen Spielstand kannst du in den Einstellungen als Code sichern.','Tippe auf den Bach, und Heike packt die Angel aus.','Manche Fische zeigen sich nur am Tag, andere erst, wenn es dunkel wird.','Fischbrot für die Angel backst du in der Windmühle aus Weizen.','Deine Helfer arbeiten auch dann weiter, wenn du gerade nicht im Spiel bist.','Helfer werden nach Stunden bezahlt. In der Pause bleibt die Uhr stehen.','In der Wildnis wachsen Pilze, Beeren und Kräuter immer wieder nach. Schau öfter mal vorbei!','Wer ein Stück Wildnis freilegt, findet im Gestrüpp jedes Mal etwas Brauchbares.','Ein großes Beet ist für Helfer nur ein einziger Handgriff.']
dump('tips',dict(tips=tips))
if not os.path.exists(OUT+'github_config.json'): dump('github_config',dict(repoOwner='',repoName='',branch='main',enableUpdateCheck=True,enableRemoteContent=True))
# ================================================================ Pruefung
err=[]; LV={i['id']:i['level'] for i in items}
def avail(i): # effektives Level inkl. Zutaten, Gebaeude, Futter
    if i in CR: return CR[i]['level']
    if i in FS: return FS[i]['level']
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
    elif t not in('fish','helper','water','clear','level','sell','order','pet','charme','land'): err.append(f'{w}: Typ {t}?')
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
for m in moments:
    if m['item'] not in IT: err.append('Moment '+m['title']+': '+m['item'])
    elif avail(m['item'])>m['level']+6: err.append(f"Moment {m['title']} L{m['level']}: {m['item']} erst L{avail(m['item'])}")
for l in letters:
    if l['gift']['id'] not in IT: err.append('Brief '+l['id']+' '+l['gift']['id'])
    if len(l['text'])>330: err.append('Brief lang '+l['id']+f" {len(l['text'])}")
for t in tales:
    if t['picture'] not in IT: err.append('Maerchen '+t['title'])
    err+=[f"Maerchen {t['title']} Absatz {len(p)}" for p in t['pages'] if len(p)>330]
for d in days:
    for g in d['gifts']:
        if g['id'] not in IT: err.append('Tag '+d['id']+' '+g['id'])
    if d['decoration'] and d['decoration'] not in DE: err.append('Tag '+d['id']+' '+d['decoration'])
if len(advent)!=24: err.append('Advent')
for a in advent:
    if a['gift']['id'] not in IT and a['gift']['id'] not in('taler','stars'): err.append('Advent '+a['gift']['id'])
for f in friends:
    if len(f['episodes'])!=8: err.append(f['id']+' Episoden')
    for g in f['gifts']:
        if g not in IT: err.append(f"{f['id']} Geschenk {g}")
for e in events:
    for t in e['tasks']: chk(t['goal'],99,t['id'])
names=[i['id'] for i in items]
if len(set(names))!=len(names): err.append('doppelte Items')
raw=os.path.join(OUT,'..','..','Art','World','Waren','')
for i in items:
    if not os.path.exists(raw+f"item_{i['id']}.png"): err.append('Bild item_'+i['id'])
alltext=''.join(open(OUT+f,encoding='utf-8').read() for f in os.listdir(OUT) if f.endswith('.json'))
print('Zeichen:',''.join(sorted(set(alltext))))
print(len(crops),'Pflanzen',len(trees),'Baeume',len(animals),'Tiere',len(recipes),'Rezepte',len(decos),'Deko',len(items),'Items',sum(len(c['quests']) for c in chapters),'Aufgaben',len(diary),'Seiten',len(friends),'Freunde')
for n in ['theodor','pose','steg','helfer']:
    if not os.path.exists(raw+f'item_{n}.png'): err.append('Bild item_'+n)
art=os.path.join(OUT,'..','..','Art','World','')
for h in helpers:
    need=[f"Figuren/npc_{h['id']}_{k}" for k in('0','1','2','w0','w1','w2','w3')]+[f"Portraits/portrait_{h['id']}_{m}" for m in('froehlich','neugierig','stolz')]
    need+=[f"Figuren/npc_{h['id']}_{q}_{k}" for x in h['skills'] for q in {'saeen':['saeen'],'giessen':['giessen'],'ernten':['ernten'],'obst':['ernten'],'tiere':['ernten','streicheln']}[x] for k in(0,1)]
    if len(h['hello'])!=3 or len(h['sayings'])!=3: err.append('Helfer '+h['id'])
    err+=['Bild '+x for x in need if not os.path.exists(art+x+'.png')]
for p in('hund','katze'): err+=[f'Bild ani_{p}_{f}' for f in range(6) if not os.path.exists(art+f'Figuren/ani_{p}_{f}.png')]
print('FEHLER' if err else 'OK'); print('\n'.join(err))
if '-v' in sys.argv:
    for i in items: print(i['id'],i['level'],i['price'],i['category'],end=' | ')
