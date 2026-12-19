import swisseph as swe
swe.set_sid_mode(swe.SIDM_LAHIRI)
jd=swe.julday(2003,7,21,15+20/60-5.5)
signs="Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()
nak="Ashwini Bharani Krittika Rohini Mrigashira Ardra Punarvasu Pushya Ashlesha Magha PPhalguni UPhalguni Hasta Chitra Swati Vishakha Anuradha Jyeshtha Mula Purvashadha Uttarashadha Shravana Dhanishta Shatabhisha PBhadra UBhadra Revati".split()
fl=swe.FLG_SIDEREAL|swe.FLG_SPEED
c,a=swe.houses_ex(jd,23.18,79.95,b'W',swe.FLG_SIDEREAL)
asc=a[0]
print("Lagna",signs[int(asc//30)],round(asc%30,2),nak[int(asc/(40/3))],int((asc%(40/3))/(10/3))+1)
names={0:"Sun",1:"Moon",4:"Mars",2:"Mercury",5:"Jupiter",3:"Venus",6:"Saturn",11:"Rahu"}
lons={}
for p,n in names.items():
    x=swe.calc_ut(jd,p,fl)[0]
    lons[n]=x[0]
    print(n,signs[int(x[0]//30)],round(x[0]%30,2),nak[int(x[0]/(40/3))],int((x[0]%(40/3))/(10/3))+1,"R" if x[3]<0 else "","house",(int(x[0]//30)-int(asc//30))%12+1)
k=(lons["Rahu"]+180)%360
print("Ketu",signs[int(k//30)],round(k%30,2),nak[int(k/(40/3))],"house",(int(k//30)-int(asc//30))%12+1)
# Vimshottari
m=lons["Moon"]; idx=int(m/(40/3)); lords=["Ketu","Venus","Sun","Moon","Mars","Rahu","Jupiter","Saturn","Mercury"]; yrs=[7,20,6,10,7,18,16,19,17]
li=idx%9; frac=(m%(40/3))/(40/3); bal=yrs[li]*(1-frac)
print("Moon dasha",lords[li],"balance yrs",round(bal,2))
import datetime
start=datetime.date(2003,7,21); t=start+datetime.timedelta(days=bal*365.25)
i=li
print(lords[i],"ends",t)
for j in range(1,9):
    i=(li+j)%9; e=t+datetime.timedelta(days=yrs[i]*365.25); print(lords[i],t,e); t=e
# navamsa
def nav(l):
    s=int(l//30); p=int((l%30)/(10/3)); st={0:0,1:9,2:6,3:3}[s%4]; return signs[(st+p)%12]
print("D9 lagna",nav(asc),{n:nav(l) for n,l in lons.items()},"Ketu",nav(k))
