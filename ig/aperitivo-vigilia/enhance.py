import cv2, numpy as np, os
SRC='/home/claude/naplessorted-media/ig/aperitivo-vigilia/foto/'; OUT='/home/claude/foto/enh/'
def grade(img, gamma=1.0, warm=1.0, denoise=False, sat=1.08, clahe=1.6, sepia=False):
    if denoise: img=cv2.fastNlMeansDenoisingColored(img,None,5,5,7,21)
    if sepia:
        g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        img=cv2.merge([np.clip(g*0.78,0,255).astype(np.uint8),np.clip(g*0.92,0,255).astype(np.uint8),g])
    if gamma!=1.0:
        lut=np.array([((i/255.0)**(1/gamma))*255 for i in range(256)]).astype(np.uint8); img=cv2.LUT(img,lut)
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB); l,a,b=cv2.split(lab)
    l=cv2.createCLAHE(clipLimit=clahe,tileGridSize=(8,8)).apply(l)
    b=cv2.add(b,np.full_like(b,int(4*warm))); a=cv2.add(a,np.full_like(a,int(1*warm)))
    img=cv2.cvtColor(cv2.merge([l,a,b]),cv2.COLOR_LAB2BGR)
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).astype(np.float32); hsv[...,1]=np.clip(hsv[...,1]*sat,0,255)
    img=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
    bl=cv2.GaussianBlur(img,(0,0),1.6); img=cv2.addWeighted(img,1.45,bl,-0.45,0)
    return img
CFG={
 '01-chiaia_barrilnapoli.jpg':{},
 '01-chiaia_flanagans_napoli.jpg':{},
 '01-chiaia_pacunapoli_inverno.jpg':{},
 '02-vomero_elevencocktailbar.jpg':{},
 '02-vomero_riversobistrot.jpg':{},
 '02-vomero_tassoalcolico.jpg':{'gamma':1.1},
 '03-centro-storico_botanicalnapoli.jpg':{},
 '03-centro-storico_primomaggio_bellini.jpg':{},
 '03-centro-storico_winecafedamario.jpg':{'warm':1.6},
 '04-quartieri-spagnoli_apiciospritz.jpg':{'sepia':True,'sat':1.0},
 '04-quartieri-spagnoli_exsalumeria.jpg':{'inpaint':(80,805,46)},
 '06-nola_labotterianola.jpg':{},
 '06-nola_yuriexperience.jpg':{'denoise':True},
 '06-nola_otoro_ishi_nola.jpg':{},
 '06-nola_kadaveofficial.jpg':{},
 '09-cava-vietri_barmiramare.jpg':{'clahe':2.2},
 '10-avellino_sanalife.jpg':{'gamma':1.35,'clahe':2.0},
 '05-pozzuoli_umd.bar.jpg':{},
}
for f,c in CFG.items():
    img=cv2.imread(SRC+f)
    if 'inpaint' in c:
        x,y,r=c.pop('inpaint'); m=np.zeros(img.shape[:2],np.uint8); cv2.circle(m,(x,y),r,255,-1)
        img=cv2.inpaint(img,m,9,cv2.INPAINT_TELEA)
    cv2.imwrite(OUT+f,grade(img,**c),[cv2.IMWRITE_JPEG_QUALITY,93])
img=cv2.imread('/home/claude/foto/rifugio_crop.jpg'); cv2.imwrite(OUT+'rifugio_crop.jpg',grade(img,denoise=True),[cv2.IMWRITE_JPEG_QUALITY,93])
# Don Guido: poster on blurred fill
img=cv2.imread(SRC+'06-nola_donguido.jpg'); h,w=img.shape[:2]
W,H=1080,900; bg=cv2.resize(img,(W,int(h*W/w)))[int(h*W/w)//2-H//2:int(h*W/w)//2+H//2]
bg=cv2.GaussianBlur(bg,(0,0),28); bg=(bg*0.55).astype(np.uint8)
ph=H; pw=int(w*ph/h); p=cv2.resize(img,(pw,ph)); x0=(W-pw)//2; bg[:,x0:x0+pw]=p
cv2.imwrite(OUT+'06-nola_donguido.jpg',grade(bg,clahe=1.2),[cv2.IMWRITE_JPEG_QUALITY,93])
# covers: evening grade
for f in ['big_1567202450477-a007e5fa7c8f.jpg','big_1652731527727-482230226cb3.jpg','big_1762883469122-c15463bbce28.jpg','big_1647167444783-8026946a7de1.jpg']:
    img=cv2.imread('/home/claude/foto/'+f); img=grade(img,gamma=0.82,warm=2.2,sat=1.05)
    cv2.imwrite(OUT+f,img,[cv2.IMWRITE_JPEG_QUALITY,92])
print('ok')
