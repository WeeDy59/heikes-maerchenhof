import sys,glob
from PIL import Image
out,cols,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); fs=[f for p in sys.argv[5:] for f in sorted(glob.glob('shots/'+p+'*.png'))]
im=Image.new('RGB',(cols*w,((len(fs)+cols-1)//cols)*h))
for i,f in enumerate(fs): im.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(i%cols*w,i//cols*h))
im.save(out)
