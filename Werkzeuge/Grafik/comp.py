from sky import *
HZ=dict(karte=(.07,1),karte2=(.07,1),menu=(.30,1))
def comp(n,src=None,dst=None):
    hz,k=HZ[n]; A=np.asarray(Image.open(src or R+f'raw/{n}.png').convert('RGBA'),float);hh,w=A.shape[:2];a=A[...,3:]/255;I=A[...,:3]*a+sky(w,hh,hh*hz,k)*(1-a);Image.fromarray(np.clip(grade(I)+paper(hh,w,1.6),0,255).astype(np.uint8)).save(dst or R+f'fin_{n}.png')
if __name__=='__main__':
    for n in sys.argv[1:]: comp(n)
