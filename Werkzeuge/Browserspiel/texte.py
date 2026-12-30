"""Baut die Spieldaten fuer das Browserspiel aus den Daten des Originals.

Aus der festen Hauptfigur wird {name} (Genitiv {names}, Hofname {hof}); wo der Text sie anspricht oder beschreibt,
steht {sie-Form|er-Form|neutral}. Die Originaldaten bleiben unveraendert.   Aufruf: python texte.py
"""
import json,re,os,glob
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'..','..','Assets','_Project','Resources','Data'); Z=os.path.join(H,'..','..','Browserspiel','daten','spiel.json')
d={os.path.basename(f)[:-5]:json.load(open(f,encoding='utf8')) for f in sorted(glob.glob(D+'/*.json')) if 'github' not in f}
# ---------------------------------------------------------------- einzelne Stellen (alt -> neu), jede muss vorkommen
E={
 'Eine Dame zählt man nicht.':'{Eine Dame zählt man nicht nach.|Einen Herrn zählt man nicht nach.|So etwas zählt man nicht nach.}',
 'Alles gut, meine Liebe. Mach':'Alles gut, wirklich. Mach',
 'gibt es ein kleines Mädchen, das im Regen barfuß durch Pfützen springt. Sie heißt Heike.':'gibt es {ein kleines Mädchen, das|einen kleinen Jungen, der|ein Kind, das} im Regen barfuß durch Pfützen springt. {Sie|Er|Es} heißt {name}.',
 'Suche Mitspielerin für':'Suche jemanden zum Mitspielen für',
 'Eine Dame mit einer Gießkanne. Und':'{Eine Dame|Einen Herrn|Jemanden} mit einer Gießkanne. Und',
 'Grüß dich, Mädchen. Der Anton':'Grüß dich, {Mädchen|Junge|{name}}. Der Anton','Mädchen, meine Taschenuhr':'{Mädchen|Junge|{name}}, meine Taschenuhr','Weißt du, Mädchen, ich':'Weißt du, {Mädchen|Junge|{name}}, ich','Mädchen, zum Zirkus':'{Mädchen|Junge|{name}}, zum Zirkus','Mädchen, da führen':'{Mädchen|Junge|{name}}, da führen',
 'Mein liebes Mädchen, ich stricke':'{Mein liebes Mädchen|Mein lieber Junge|Hallo {name}}, ich stricke',
 'Sehr geehrte Frau Heike,':'{Sehr geehrte Frau|Sehr geehrter Herr|Guten Tag} {name},','Sehr geehrte Heike.':'{Sehr geehrte|Sehr geehrter|Guten Tag} {name}.','Sehr verehrte Heike,':'{Sehr verehrte|Sehr verehrter|Guten Tag} {name},','Liebe Frau Heike,':'{Liebe Frau|Lieber Herr|Hallo} {name},','Verehrtes Publikum, verehrte Heike!':'Verehrtes Publikum! {Verehrte|Verehrter|Hallo} {name}!',
 'Verehrteste Heike! Laut':'{Verehrteste|Verehrtester|Guten Tag} {name}! Laut','Liebe, gute Heike,':'{Liebe, gute|Lieber, guter|Hallo} {name},','Meine liebe Heike,':'{Meine liebe|Mein lieber|Hallo} {name},','Guten Tag, liebe Heike!':'Guten Tag, {liebe {name}|lieber {name}|{name}}!','Grüß dich, liebe Heike!':'Grüß dich, {liebe {name}|lieber {name}|{name}}!','Liebste Heike,':'{Liebste|Liebster|Hallo} {name},',
 'die Hof-Verehrteste':None,
 'Drei Hochrufe auf Heike, die Meisterin des Erdbeertals!':'Drei Hochrufe auf {name}, {die Meisterin|den Meister|das Herz} des Erdbeertals!',
 'Und eine Dame, die wie eine Erdbeere aussieht!':'Und {eine Dame, die|ein Herr, der|jemand, der} nach Erdbeeren duftet!',
 'Ich bin Heike, Rosalies Großnichte.':'Ich bin {name}, {Rosalies Großnichte|Rosalies Großneffe|aus Rosalies Familie}.',
 'dein Leben als Hüterin des Sternensees':'dein Leben als {Hüterin|Hüter|gute Seele} des Sternensees',
 'Dass ich eine Freundin habe, die mir dabei zusieht.':'Dass ich {eine Freundin habe, die|einen Freund habe, der|jemanden habe, der} mir dabei zusieht.',
 'Da steht „An die Hüterin“.':'Da steht „An {die Hüterin|den Hüter|die gute Seele} des Sees“.','„Liebe Hüterin“, steht da':'„{Liebe Hüterin|Lieber Hüter|Liebe gute Seele}“, steht da',
 'dass ich die Richtige bin? Für den Hof?':'dass ich {die Richtige|der Richtige|hier richtig} bin? Für den Hof?',
 'Für … eine Dame. Ungefähr':'Für … {eine Dame|einen Herrn|jemanden}. Ungefähr','Du bist die, die nur gießt.':'Du bist {die, die|der, der|die Seele, die} nur gießt.',
 'Alle wollten Heike sein. Am Ende war der Hund die Heike.':'Alle wollten {name} sein. Am Ende war es der Hund.',
 'zwei Schwäne, ein Huhn und eine Heike habe':'zwei Schwäne, ein Huhn und dazu noch {name} habe',
 'Heike schläft in dieser Nacht nicht. Sie liest alle':'{name} schläft in dieser Nacht nicht und liest alle',
 'stehen rosa Bäume um sie herum.':'stehen ringsum rosa Bäume.','Dann schreibt sie drei Wörter.':'Dann stehen da drei Wörter.',
 'genau in die Schürzentasche':'genau in die Hosentasche','einen Haken für deine Schürze':'einen Haken für deine Jacke',
 'dann fällt Heike eine Haselnuss':'dann fällt {name} eine Haselnuss',
 '„Heikes Märchenhof“.':'„{hof}“.',
 'Für die beste Mama der Welt.':None,
 'Tippe doppelt auf die Wiese, und die Kamera findet Heike wieder.':'Mit dem Finger ziehst du die Kamera herum, mit zwei Fingern zoomst du.',
 'Tippe auf den Bach, und Heike packt die Angel aus.':'Tippe auf Bach, See oder Meer, und du packst die Angel aus.',
 'Tippe auf einen':None,
 'Für die, die mit einem einzigen Beet angefangen hat.':'Weil alles mit einem einzigen Beet angefangen hat.',
 'Deinen Spielstand kannst du in den Einstellungen als Code sichern.':'Deinen Spielstand kannst du in den Einstellungen als Text sichern und woanders wieder einsetzen.',
 'Tante und Nichte':'{Tante und Nichte|Tante und Neffe|Eine Familie}',
}
E={k:v for k,v in E.items() if v}; benutzt=set()
TITEL={'Briefhüterin':('Briefhüter','Briefe-Schatz'),'Festkönigin':('Festkönig','Seele jedes Festes'),'Freundin der Gezeiten':('Freund der Gezeiten','Herz der Gezeiten'),'Freundin der Hühner':('Freund der Hühner','Lieblingsmensch der Hühner'),
 'Glöcknerin am Meer':('Glöckner am Meer','Glockenklang am Meer'),'Goldfinderin':('Goldfinder','Goldnase'),'Gärtnerin der Träume':('Gärtner der Träume','Grüner Daumen der Träume'),'Hofherrin mit Herz':('Hofherr mit Herz','Hofherz'),'Honigsammlerin':('Honigsammler','Honigschatz'),
 'Hüterin des Bachgartens':('Hüter des Bachgartens','Seele des Bachgartens'),'Königin aller Erdbeeren':('König aller Erdbeeren','Majestät aller Erdbeeren'),'Legende des Tals':('Legende des Tals',)*2,'Lichtungswandlerin':('Lichtungswandler','Licht der Lichtung'),'Liedersammlerin':('Liedersammler','Liederschatz'),
 'Märchenbäuerin':('Märchenbauer','Märchenhofherz'),'Märchenerzählerin':('Märchenerzähler','Märchenstimme'),'Nebelbezwingerin':('Nebelbezwinger','Nebelschreck'),'Neue Hofbesitzerin':('Neuer Hofbesitzer','Frischer Wind auf dem Hof'),'Seerosenfreundin':('Seerosenfreund','Seerosenherz'),
 'Sternenguckerin':('Sternengucker','Sternenguckauge'),'Sternengärtnerin':('Sternengärtner','Sternengartenherz'),'Weckerin der Feen':('Wecker der Feen','Weckruf der Feen'),'Meisterin der Töpfe':('Meister der Töpfe','Topfgenie'),'Freundin aller Tiere':('Freund aller Tiere','Liebling aller Tiere'),'Künstlerin des Gartens':('Künstler des Gartens','Gartenkunst')}
def t(x,sp):
    if x in TITEL and x not in(): m,n=TITEL[x]; return '{%s|%s|%s}'%(x,m,n) if m!=x else x
    for a,b in E.items():
        if a in x: x=x.replace(a,b); benutzt.add(a)
    if sp=='aurelius' and 'Verehrteste Rosalie' not in x: x=x.replace('Verehrteste','{Verehrteste|Verehrtester|{name}}')
    x=re.sub(r'\bLiebe Heike\b','{Liebe|Lieber|Hallo} {name}',x)
    x=re.sub(r'\bHeikes\b','{names}',x); return re.sub(r'\bHeike\b','{name}',x)
def geh(v,sp='',k=''):
    if isinstance(v,dict):
        s=v.get('speaker') or sp; return {a:geh(b,s,a) for a,b in v.items()}
    if isinstance(v,list): return [geh(x,sp,k) for x in v]
    if isinstance(v,str):
        if v=='heike' and k in('speaker','giver','teller'): return 'held'
        if v in('heikestatue','deko_heikestatue'): return v.replace('heikestatue','denkmal')
        return v if k in('id','target','item','mood','speaker') else t(v,sp)
    return v
d=geh(d)
for x in d['calendar']['days']:
    if x['id']=='muttertag': x.update(id='dankeherz',name='Tag der Dankeherzen',text='Ein Tag für alle, die sich immer um andere kümmern.',decoration='muttertagsherz')
for x in d['decorations']['decorations']:
    if x['id']=='muttertagsherz': x.update(name='Dankeherz',text='Ein großes Herz aus lauter Blumen, nur für dich.')
fehlt=[k for k in E if k not in benutzt]
if fehlt: print('Nicht gefunden:',fehlt)
r=json.dumps(d,ensure_ascii=False,separators=(',',':')); assert 'eike' not in r.replace('heikel',''),re.findall('.{40}eike.{30}',r)[:5]
os.makedirs(os.path.dirname(Z),exist_ok=True); open(Z,'w',encoding='utf8').write(r); print(len(r)//1024,'KB')
