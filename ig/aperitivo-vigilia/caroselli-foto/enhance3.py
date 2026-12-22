import cv2, numpy as np
SRC='/home/claude/naplessorted-media/ig/aperitivo-vigilia/foto/'; OUT='/home/claude/foto/enh3/'
import os; os.makedirs(OUT,exist_ok=True)
LIFT=np.array([18,23,30],np.float32)  # BGR di #1E1712
def lut(img, gamma=1.0, denoise=False, sepia=False):
    if denoise: img=cv2.fastNlMeansDenoisingColored(img,None,4,4,7,21)
    if sepia:
        g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.float32)
        img=np.dstack([g*0.80,g*0.93,g]).clip(0,255).astype(np.uint8)
    f=img.astype(np.float32)/255.0
    if gamma!=1.0: f=f**(1/gamma)
    # leggero contrasto morbido + calore (+8) + saturazione -10%
    f=f*255.0
    f[...,2]=f[...,2]*1.04+4; f[...,0]=f[...,0]*0.95
    hsv=cv2.cvtColor(np.clip(f,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[...,1]*=0.90; f=cv2.cvtColor(hsv.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    f=LIFT+f*(255-LIFT)/255.0
    out=np.clip(f,0,255).astype(np.uint8)
    bl=cv2.GaussianBlur(out,(0,0),0.6); out=cv2.addWeighted(out,1.15,bl,-0.15,0)  # nitidezza minima
    return out
CFG={'02-vomero_tassoalcolico.jpg':{'gamma':1.08},'04-quartieri-spagnoli_apiciospritz.jpg':{'sepia':True},
     '06-nola_yuriexperience.jpg':{'denoise':True},'10-avellino_sanalife.jpg':{'gamma':1.3},
     '09-cava-vietri_barmiramare.jpg':{'gamma':0.95},'03-centro-storico_botanicalnapoli.jpg':{},
     '05-salerno_suscettibilesa.jpg':{'gamma':1.65,'denoise':True},'08-aversa_luxloungebar.aversa.jpg':{'gamma':1.08}}
import glob
for p in glob.glob(SRC+'*.jpg'):
    f=os.path.basename(p); c=dict(CFG.get(f,{}))
    img=cv2.imread(p)
    if f=='04-quartieri-spagnoli_exsalumeria.jpg':
        m=np.zeros(img.shape[:2],np.uint8); cv2.circle(m,(80,805),46,255,-1); img=cv2.inpaint(img,m,9,cv2.INPAINT_TELEA)
    if f=='03-centro-storico_botanicalnapoli.jpg':
        # riduce la dominante verde-acqua
        lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB); l,a,b=cv2.split(lab); a=cv2.add(a,np.full_like(a,6)); b=cv2.add(b,np.full_like(b,8)); img=cv2.cvtColor(cv2.merge([l,a,b]),cv2.COLOR_LAB2BGR)
    if f=='09-cava-vietri_barmiramare.jpg':
        lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB); l,a,b=cv2.split(lab); b=cv2.add(b,np.full_like(b,6)); img=cv2.cvtColor(cv2.merge([l,a,b]),cv2.COLOR_LAB2BGR)
    if f=='07-caserta_frankbar.caserta.jpg':
        h,w=img.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),-12,1.25)
        img=cv2.warpAffine(img,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)[int(h*0.40):,:]
    if f=='07-caserta_vieux_carre.jpg':
        img=img[200:728,30:1056]  # solo il barman, senza le scritte del volantino
    if f=='10-castellammare_lungomarerestaurant.jpg':
        # foto intera su fondo sfocato: niente soggetti tagliati
        h,w=img.shape[:2]; W,H=1080,980; nh=H-60; nw=int(w*nh/h)
        bg=cv2.resize(img,(W,int(h*W/w))); y0=(bg.shape[0]-H)//2; bg=bg[y0:y0+H]
        bg=(cv2.GaussianBlur(bg,(0,0),30)*0.6).astype(np.uint8)
        x=(W-nw)//2; bg[0:nh,x:x+nw]=cv2.resize(img,(nw,nh)); img=bg
    if f=='05-pozzuoli_spinoffpozzuoli.jpg':
        img=img[:1235,:1120]  # toglie la scritta in basso
    if f=='08-aversa_diplomaticowinebar.jpg':
        img=img[:,:950]  # toglie la colonna sfocata a destra
    if f=='05-salerno_drinkopiteco_.jpg':
        img=img[:700,:]; W,H=1080,1000
        bg=(cv2.GaussianBlur(cv2.resize(img,(W,H)),(0,0),30)*0.5).astype(np.uint8)
        y=(H-700)//2; bg[y:y+700]=cv2.resize(img,(W,700)); img=bg
    if f=='06-nola_donguido.jpg':
        h,w=img.shape[:2]; W,H=1080,1000
        sh=int(h*W/w); bg=cv2.resize(img,(W,sh))[sh//2-H//2:sh//2+H//2]
        bg=(cv2.GaussianBlur(bg,(0,0),28)*0.55).astype(np.uint8)
        pw=int(w*H/h); bg[:,(W-pw)//2:(W-pw)//2+pw]=cv2.resize(img,(pw,H)); img=bg
    cv2.imwrite(OUT+f,lut(img,**c),[cv2.IMWRITE_JPEG_QUALITY,94])
img=cv2.imread('/home/claude/foto/rifugio_crop.jpg'); cv2.imwrite(OUT+'rifugio_crop.jpg',lut(img,denoise=True),[cv2.IMWRITE_JPEG_QUALITY,94])
for f in ['big_1567202450477-a007e5fa7c8f.jpg','big_1652731527727-482230226cb3.jpg','big_1762883469122-c15463bbce28.jpg','big_1647167444783-8026946a7de1.jpg','big_1767460775240-59eeeaaaf56e.jpg','big_vomero_elmo.jpg','big_1652731294937-742b3487354b.jpg','big_1743590296528-fea382f29f2f.jpg','brindisi.jpg','golfo2.jpg']:
    img=cv2.imread('/home/claude/foto/'+f)
    if f.startswith('big_1647'):  # Vietri: scalda il blu
        lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB); l,a,b=cv2.split(lab); b=cv2.add(b,np.full_like(b,14)); a=cv2.add(a,np.full_like(a,4)); img=cv2.cvtColor(cv2.merge([l,a,b]),cv2.COLOR_LAB2BGR)
    if f.startswith('big_1762'):  # spritz meno saturo
        hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).astype(np.float32); hsv[...,1]*=0.8; img=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
    cv2.imwrite(OUT+f,lut(img,gamma=0.9),[cv2.IMWRITE_JPEG_QUALITY,92])
print('ok')
