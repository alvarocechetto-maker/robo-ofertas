from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageEnhance
import numpy as np,json,cv2
P=[(150,102),(250,112),(340,130),(422,155),(440,130),(520,118),(600,103),(700,95),(800,98),(900,110),(980,125),(1050,160),(1110,210),(1160,248),(1230,300),(1290,350),(1340,400),(1365,435),(1371,488),(1345,488),(1322,474),(1349,515),(1320,530),(1250,542),(1150,550),(1050,543),(965,527),(900,544),(800,547),(783,525),(800,508),(783,484),(700,466),(600,452),(540,427),(480,377),(440,332),(412,299),(350,291),(280,289),(190,291),(120,280),(118,262),(126,240),(148,160),(146,120)]
im=Image.open('9004436.jpg').convert('RGB');S=4/3
m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([(x*S,450+y*S) for x,y in P],fill=255)
al=Image.new('L',im.size,0);c=Image.open('c_9004436.png').getchannel('A');al.paste(c,(0,521))
big=m.filter(ImageFilter.MaxFilter(17));a=np.array(ImageChops.multiply(big,al));mm=np.array(m.filter(ImageFilter.GaussianBlur(2)));a[:,:int(480*S)]=mm[:,:int(480*S)]
im.putalpha(Image.fromarray(a));b=im.crop((int(110*S),450+int(85*S),int(1380*S),450+int(560*S)));b.save('fish.png');print('fish',b.size)
k=Image.open('c_29143375.png');k=k.filter(ImageFilter.UnsharpMask(2,80,2));A=np.array(k.getchannel('A'));
cs,_=cv2.findContours((A>120).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cc=max(cs,key=cv2.contourArea)[:,0]
mk=np.zeros_like(A);cv2.drawContours(mk,[cc],-1,255,-1);mk=cv2.GaussianBlur(cv2.erode(mk,np.ones((3,3))),(5,5),0);k.putalpha(Image.fromarray(mk))
k=ImageEnhance.Brightness(k).enhance(1.35);k.save('clam.png')
json.dump(cc[::6].tolist(),open('cont.json','w'));print('clam',k.size,len(cc))
t=Image.open('17975652.jpg').convert('RGB');print(t.size);t.crop((1050,60,2100,760)).save('coral.jpg')
v=Image.new('RGB',(1400,900),(120,0,120));v.paste(b.resize((1400,int(1400*b.height/b.width))),(0,0),b.resize((1400,int(1400*b.height/b.width))));v.save('v.jpg')
