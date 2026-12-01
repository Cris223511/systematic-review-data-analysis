import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Rectangle
W=H=780
fig=plt.figure(figsize=(10,10),dpi=300);ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,W);ax.set_ylim(H,0);ax.axis('off')
FS=11.2;F='DejaVu Sans'
def box(x,y,w,h,t,dashed=False,lw=1.6):
    ax.add_patch(Rectangle((x,y),w,h,fill=True,fc='white',ec='black',lw=lw,ls='--' if dashed else '-'))
    ax.text(x+9,y+h/2,t,va='center',ha='left',fontsize=FS,family=F,linespacing=1.25)
def side(y,h,t):
    ax.add_patch(FancyBboxPatch((8,y),26,h,boxstyle='round,pad=0,rounding_size=6',fc='#9DC3E6',ec='black',lw=1.4))
    ax.text(21,y+h/2,t,rotation=90,va='center',ha='center',fontsize=FS,family=F,weight='bold')
def arr(x1,y1,x2,y2): ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',color='black',lw=1.1,shrinkA=0,shrinkB=0,mutation_scale=11))
ax.add_patch(FancyBboxPatch((46,4),730,34,boxstyle='round,pad=0,rounding_size=6',fc='#FFC000',ec='#B8860B',lw=1.4))
ax.text(411,21,'Identification of studies via databases and registers',ha='center',va='center',fontsize=FS,family=F,weight='bold')
side(50,166,'Identification');side(246,426,'Screening');side(696,80,'Included')
box(46,50,268,166,'Records identified from*:\n  Databases (n = 4,114)\n   - SCOPUS (n = 935 + 2,194)\n   - Web of Science (n = 942)\n   - IEEE Xplore (n = 38)\n   - ACM Digital Library (n = 5)\n\n  Registers (n = 0)')
box(352,50,196,82,'Records identified from:\nOther methods\nCitation chasing (n = 5)',dashed=True)
box(566,50,210,82,'Records excluded from\nother methods (n = 5):\nNone met eligibility criteria')
box(352,142,424,104,'Records removed before screening:\n  - Duplicate records removed (n = 1,518)\n  - Records marked as ineligible by automation tools (n = 0)\n  - Subscription-only, sensitivity analysis only (n = 877)\nTotal removed (n = 2,395)')
box(46,252,268,52,'Records screened\n(n = 1,719)')
box(352,256,250,52,'Records excluded**\n(n = 1,463)')
box(46,326,268,52,'Reports sought for retrieval\n(n = 256)')
box(352,322,250,52,'Reports not retrieved\n(n = 0)')
box(46,410,268,52,'Reports assessed for eligibility\n(n = 256)')
box(352,384,424,126,'Reports excluded (n = 142):\n    Reason 1: Outside scope, sample or ML (n = 52)\n    Reason 2: Non-facial data only (n = 13)\n    Reason 3: No automated face/gaze (n = 17)\n    Reason 4: Venue without SJR quartile (n = 36)\n    Reason 5: No metrics, no OA, no dataset, review\n    or other (n = 24)')
box(46,496,268,56,'Reports passing full-text\nscreening (n = 114)')
box(352,520,330,96,'Records excluded after post-search\nintegrity checking (n = 11):\n   Retracted or removed; documented\n   separately for ethical reporting only\n   (Section 2.7)')
box(46,628,268,36,'Studies not retracted (n = 103)')
box(352,626,424,80,'Studies classified as contextual reference\noutside the eligible set (n = 15):\nNon-facial data, adults only or no SJR quartile;\ndocumented in Supplementary Material S4')
box(46,722,268,36,'Eligible corpus (n = 88)')
arr(548,91,566,91);arr(314,194,352,194);arr(180,216,180,252);arr(314,280,352,280);arr(180,304,180,326);arr(314,350,352,350);arr(180,378,180,410);arr(314,438,352,438);arr(180,462,180,496);arr(314,534,352,534);arr(180,552,180,628);arr(314,646,352,646);arr(180,664,180,722)
fig.savefig('../prisma/PRISMA_2020.jpg',dpi=300,facecolor='white',pil_kwargs={'quality':95})
