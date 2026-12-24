from fontTools.ttLib import TTFont
p='/home/user/HeikesMaerchenhof/Assets/_Project/Art/Fonts/Maerchenhof-Headline.ttf'; f=TTFont(p)
m={1:'Maerchenhof Headline',2:'Regular',3:'Maerchenhof-Headline 1.0',4:'Maerchenhof Headline',6:'Maerchenhof-Headline'}
f['name'].names=[n for n in f['name'].names if n.nameID not in(16,17,18,21,22,25)]
for n in list(f['name'].names):
    if n.nameID in m: f['name'].setName(m[n.nameID],n.nameID,n.platformID,n.platEncID,n.langID)
f.save(p); print([(n.nameID,str(n)[:80]) for n in TTFont(p)['name'].names if 'erienda' in str(n)])
