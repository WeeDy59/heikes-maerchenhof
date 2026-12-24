import sys,glob,re
from PIL import Image,ImageDraw
D='/tmp/claude-0/s/238908589760/scratchpad/r3/raw/'
out,cols,cell=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=[f for p in sys.argv[4:] for f in sorted(glob.glob(D+'*.png')) if re.search(p,f.split('/')[-1][:-4])]
W=Image.new('RGB',(cols*cell,((len(fs)+cols-1)//cols)*cell),(120,172,70)); d=ImageDraw.Draw(W)
for i,f in enumerate(fs):
    a=Image.open(f).convert('RGBA'); a.thumbnail((cell-4,cell-14)); x,y=(i%cols)*cell,(i//cols)*cell; W.paste(a,(x+2,y+12),a); d.text((x+3,y+1),f.split('/')[-1][:-4],fill=(20,40,10))
W.save(out)
