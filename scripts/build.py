import csv, os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L

NAVY="002060"; WHITE="FFFFFF"; GREY="F2F4F7"; LINE="D0D5DD"; YEL="FFF2CC"
PCOL={"Soft & Collaboration":"E2F0D9","Legal":"DDEBF7","Technical":"E4DFEC"}
PILLARS=list(PCOL)
F=lambda **k: Font(name="Arial", **{"size":10, **k})
fill=lambda c: PatternFill("solid", fgColor=c)
thin=Side(style="thin", color=LINE); BORDER=Border(left=thin,right=thin,top=thin,bottom=thin)
WRAP=Alignment(wrap_text=True, vertical="top"); CENTER=Alignment(horizontal="center", vertical="center", wrap_text=True)

def header(ws,row,labels,widths=None):
    for i,t in enumerate(labels,1):
        c=ws.cell(row=row,column=i,value=t); c.font=F(bold=True,color=WHITE); c.fill=fill(NAVY); c.alignment=CENTER; c.border=BORDER
        if widths: ws.column_dimensions[L(i)].width=widths[i-1]
    ws.row_dimensions[row].height=30
def body(ws,r,vals,fills=None):
    for i,v in enumerate(vals,1):
        c=ws.cell(row=r,column=i,value=v); c.font=F(); c.alignment=WRAP; c.border=BORDER
        if fills and fills.get(i): c.fill=fill(fills[i])
def dv(ws,rng,opts):
    d=DataValidation(type="list",formula1='"'+",".join(opts)+'"',allow_blank=True); d.showErrorMessage=False
    ws.add_data_validation(d); d.add(rng)

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO="https://github.com/Mertcanboyar/legal-engineering"
def read(name):
    with open(os.path.join(ROOT,"data",name),newline="",encoding="utf-8") as f: return list(csv.DictReader(f))
O,N="Original list (v1)","Added in v2"
C,A,S="Core","Advanced","Specialist"
SKILLS={p:[] for p in PILLARS}
for d in read("skills.csv"): SKILLS[d["pillar"]].append(d)
PREFIX={"Soft & Collaboration":"S","Legal":"L","Technical":"T"}
MAXR=500

wb=Workbook()
# ---------- Skills Map ----------
sm=wb.active; sm.title="Skills Map"
header(sm,1,["ID","Pillar","Sub-category","Skill","What it looks like in practice","Level","Source","Contributor (name / LinkedIn)"],[8,22,30,38,78,13,18,30])
r=2; SUBS={}
for p,rows in SKILLS.items():
    for d in rows:
        sub=d["sub_category"]
        body(sm,r,[d["id"],p,sub,d["skill"],d["description"],d["level"],d["source"],d["contributor"] or None])
        sm.cell(r,4).font=F(bold=True)
        SUBS.setdefault(p,[]); 
        if sub not in SUBS[p]: SUBS[p].append(sub)
        r+=1
LAST=r-1
for rr in range(r,MAXR+1):
    for cc in range(1,9):
        c=sm.cell(rr,cc); c.font=F(); c.alignment=WRAP
sm.freeze_panes="E2"; sm.auto_filter.ref=f"A1:H{MAXR}"
dv(sm,f"B2:B{MAXR}",PILLARS); dv(sm,f"F2:F{MAXR}",[C,A,S]); dv(sm,f"G2:G{MAXR}",[O,N,"Community"])
for p,col in PCOL.items():
    sm.conditional_formatting.add(f"B2:B{MAXR}",FormulaRule(formula=[f'$B2="{p}"'],fill=fill(col)))
sm.conditional_formatting.add(f"G2:G{MAXR}",FormulaRule(formula=['$G2="Community"'],fill=fill(YEL)))

# ---------- Certifications ----------
ce=wb.create_sheet("Certifications")
header(ce,1,["Credential","Provider","Focus area","Type","Why it matters for a legal engineer","Source","Details last checked"],[42,30,24,22,70,18,22])
CERTS=[list(d.values()) for d in read("certifications.csv")]
for i,row in enumerate(CERTS,2): body(ce,i,list(row)); ce.cell(i,1).font=F(bold=True)
ce.freeze_panes="B2"; ce.auto_filter.ref=f"A1:G{MAXR}"
dv(ce,f"D2:D{MAXR}",["Professional certification","Vendor certification","Standard-based","University programme","Course"]); dv(ce,f"F2:F{MAXR}",[O,N,"Community"])
CERT_LAST=len(CERTS)+1

# ---------- Tools ----------
tl=wb.create_sheet("Tools & Stack")
header(tl,1,["Tool category","What it does for legal teams","Example tools (not endorsements)","Related skills"],[32,62,58,46])
TOOLS=[list(d.values()) for d in read("tools.csv")]
for i,row in enumerate(TOOLS,2): body(tl,i,list(row)); tl.cell(i,1).font=F(bold=True)
tl.freeze_panes="B2"; TOOL_LAST=len(TOOLS)+1

# ---------- Role archetypes ----------
ro=wb.create_sheet("Role Archetypes")
header(ro,1,["Role archetype","Where you find it","Core focus","Signature skills","Typical background"],[30,32,52,58,44])
ROLES=[list(d.values()) for d in read("roles.csv")]
for i,row in enumerate(ROLES,2): body(ro,i,list(row)); ro.cell(i,1).font=F(bold=True)
ro.freeze_panes="B2"; ROLE_LAST=len(ROLES)+1

# ---------- Contribute ----------
co=wb.create_sheet("Contribute")
co.merge_cells("A1:I1"); c=co["A1"]; c.value="Preferred route: open an issue or pull request on GitHub (link on the Start Here tab). If you are using a shared copy of this sheet, you can also add one row per idea below."; c.font=F(bold=True,size=11,color=NAVY); c.alignment=Alignment(vertical="center",wrap_text=True); co.row_dimensions[1].height=34
header(co,2,["Date","Your name","LinkedIn URL","Suggestion type","Pillar / tab","Your suggestion","Why it belongs here","Source link (optional)","Status"],[13,22,30,22,24,48,48,30,16])
body(co,3,["2026-11-28","Example Contributor","linkedin.com/in/example","New skill","Technical","Legal prompt library management","Teams need someone who curates, versions and retires shared prompts.","","Example row"])
for cc in range(1,10): co.cell(3,cc).font=F(italic=True,color="7F7F7F")
for rr in range(4,MAXR+1):
    for cc in range(1,10):
        c=co.cell(rr,cc); c.font=F(); c.alignment=WRAP; c.border=BORDER
        if rr<=60: c.fill=fill(GREY if cc==9 else "FFFBEA")
dv(co,f"D3:D{MAXR}",["New skill","Edit existing skill","New certification","New tool","New role archetype","Correction","Other"])
dv(co,f"E3:E{MAXR}",PILLARS+["Certifications","Tools & Stack","Role Archetypes","General"])
dv(co,f"I3:I{MAXR}",["New","Under review","Accepted","Merged","Declined","Example row"])
co.freeze_panes="A3"

# ---------- Changelog ----------
ch=wb.create_sheet("Changelog")
header(ch,1,["Version","Date","What changed","By"],[12,14,100,26])
n_o=sum(1 for p in SKILLS.values() for d in p if d["source"]==O); n_n=sum(1 for p in SKILLS.values() for d in p if d["source"]==N)
body(ch,2,["1.0","","Original single-sheet list: soft skills, legal skillsets, technical skillsets and certifications collected from legal engineering job descriptions.","Maintainer"])
body(ch,3,["2.0","2026-11-28",f"Restructured into a multi-tab community workbook. Original items de-duplicated and rewritten into {n_o} consistent skills with sub-categories and levels; {n_n} new skills added (AI agents, RAG, context engineering, AI governance, privacy and security engineering, product delivery and more). Certifications expanded from 4 to {len(CERTS)}. Added Tools & Stack, Role Archetypes, Contribute and Overview tabs.","Maintainer"])
body(ch,4,["2.1","2026-11-29","Moved to GitHub. CSV files in data/ are now the source of truth; this workbook is generated from them on every change. Contributions via GitHub issues and pull requests.","Maintainer"])
for rr in range(5,40):
    for cc in range(1,5): ch.cell(rr,cc).font=F(); ch.cell(rr,cc).alignment=WRAP

# ---------- Overview ----------
ov=wb.create_sheet("Overview",0)
ov.sheet_view.showGridLines=False
for col,w in zip("ABCDEFGHI",[3,38,9,3,38,9,3,38,9]): ov.column_dimensions[col].width=w
ov.merge_cells("B1:I1"); c=ov["B1"]; c.value="Legal Engineering Skills Map: at a glance"; c.font=F(bold=True,size=16,color=NAVY); ov.row_dimensions[1].height=32
ov.merge_cells("B2:I2"); ov["B2"].value="Counts update automatically as skills are added to the Skills Map tab."; ov["B2"].font=F(italic=True,color="595959")
maxsub=max(len(v) for v in SUBS.values())
for k,p in enumerate(PILLARS):
    c0=2+k*3
    h=ov.cell(4,c0,p); h.font=F(bold=True,size=12,color=WHITE); h.fill=fill(NAVY); h.alignment=Alignment(vertical="center",indent=1); h.border=BORDER
    t=ov.cell(4,c0+1,f"=COUNTIF('Skills Map'!$B$2:$B${MAXR},{L(c0)}4)"); t.font=F(bold=True,size=12,color=WHITE); t.fill=fill(NAVY); t.alignment=CENTER; t.border=BORDER
    for j in range(maxsub):
        a=ov.cell(5+j,c0); b=ov.cell(5+j,c0+1)
        for x in (a,b): x.fill=fill(PCOL[p]); x.border=BORDER; x.font=F(size=11)
        a.alignment=Alignment(vertical="center",indent=1,wrap_text=True); b.alignment=CENTER
        if j<len(SUBS[p]):
            a.value=SUBS[p][j]
            b.value=f"=COUNTIFS('Skills Map'!$B$2:$B${MAXR},{L(c0)}$4,'Skills Map'!$C$2:$C${MAXR},{L(c0)}{5+j})"
        ov.row_dimensions[5+j].height=24
ov.row_dimensions[4].height=28
rr=6+maxsub
ov.cell(rr,2,"By level").font=F(bold=True,size=12,color=NAVY)
for j,lv in enumerate([C,A,S]):
    a=ov.cell(rr+1+j,2,lv); b=ov.cell(rr+1+j,3,f"=COUNTIF('Skills Map'!$F$2:$F${MAXR},B{rr+1+j})")
    for x in (a,b): x.border=BORDER; x.font=F(size=11); x.fill=fill(GREY)
    a.alignment=Alignment(indent=1); b.alignment=CENTER
ov.cell(rr,5,"By source").font=F(bold=True,size=12,color=NAVY)
for j,sv in enumerate([O,N,"Community"]):
    a=ov.cell(rr+1+j,5,sv); b=ov.cell(rr+1+j,6,f"=COUNTIF('Skills Map'!$G$2:$G${MAXR},E{rr+1+j})")
    for x in (a,b): x.border=BORDER; x.font=F(size=11); x.fill=fill(YEL if sv=="Community" else GREY)
    a.alignment=Alignment(indent=1); b.alignment=CENTER
ov.cell(rr,8,"Level guide").font=F(bold=True,size=12,color=NAVY)
for j,t in enumerate(["Core: expected in most legal engineering roles","Advanced: typical of senior or lead roles","Specialist: deep expertise for specific niches"]):
    ov.cell(rr+1+j,8,t).font=F(color="404040")

# ---------- Start Here ----------
st=wb.create_sheet("Start Here",0)
st.sheet_view.showGridLines=False
for col,w in zip("ABCDE",[3,30,62,22,3]): st.column_dimensions[col].width=w
for rr in range(1,4):
    for cc in range(1,6): st.cell(rr,cc).fill=fill(NAVY)
st.merge_cells("B2:D2"); c=st["B2"]; c.value="Legal Engineering Skills Map"; c.font=F(bold=True,size=24,color=WHITE); c.alignment=Alignment(vertical="center")
st.merge_cells("B3:D3"); c=st["B3"]; c.value="A community-driven, crowdsourced map of the skills, certifications and tools behind the legal engineer role"; c.font=F(size=12,color=WHITE); c.alignment=Alignment(vertical="center",wrap_text=True)
st.row_dimensions[1].height=10; st.row_dimensions[2].height=44; st.row_dimensions[3].height=30
def section(r,t):
    st.merge_cells(f"B{r}:D{r}"); c=st[f"B{r}"]; c.value=t; c.font=F(bold=True,size=13,color=NAVY); c.border=Border(bottom=Side(style="medium",color=NAVY)); st.row_dimensions[r].height=24
def para(r,t,h):
    st.merge_cells(f"B{r}:D{r}"); c=st[f"B{r}"]; c.value=t; c.font=F(size=11); c.alignment=WRAP; st.row_dimensions[r].height=h
section(5,"What this is")
para(6,"Legal engineers sit between law, technology and operations. They turn legal know-how into workflows, products and AI systems that scale. This workbook maps what the role actually requires, based on real job descriptions and practitioner input, and it grows with every contribution.",50)
section(8,"What's inside")
TABS=[("Overview","The whole map on one screen, with live counts"),("Skills Map","Every skill with sub-category, description and level. Filter and sort freely"),("Certifications","Credentials and programmes worth knowing"),("Tools & Stack","Tool categories and examples a legal engineer works with"),("Role Archetypes","Six flavours of the role and their signature skills"),("Contribute","Add your suggestions here"),("Changelog","Version history")]
for i,(t,d) in enumerate(TABS):
    r=9+i; a=st.cell(r,2,t); a.hyperlink=f"#'{t}'!A1"; a.font=F(size=11,bold=True,color="0563C1",underline="single"); a.border=BORDER; a.alignment=Alignment(vertical="center",indent=1)
    st.merge_cells(f"C{r}:D{r}"); b=st.cell(r,3,d); b.font=F(size=11); b.border=BORDER; st.cell(r,4).border=BORDER; b.alignment=Alignment(vertical="center",indent=1,wrap_text=True); st.row_dimensions[r].height=22
r=17; section(r,"How to contribute")
STEPS=["1.  Go to "+REPO+" and click Issues > New issue. Pick a form (new skill, new certification or tool, correction). No Git knowledge needed.","2.  Comfortable with GitHub? Edit the CSV files in the data/ folder and open a pull request.","3.  Maintainers review and merge. This workbook is rebuilt automatically from the CSV files.","Add your name or LinkedIn URL in the form to be credited in the Contributor column."]
for i,t in enumerate(STEPS): para(r+1+i,t,20)
r=23; section(r,"The map in numbers")
STATS=[("Skills mapped",f"=COUNTA('Skills Map'!D2:D{MAXR})"),("Certifications and programmes",f"=COUNTA(Certifications!A2:A{MAXR})"),("Tool categories",f"=COUNTA('Tools & Stack'!A2:A{MAXR})"),("Role archetypes",f"=COUNTA('Role Archetypes'!A2:A{MAXR})"),("Community suggestions received",f"=COUNTA(Contribute!F4:F{MAXR})")]
for i,(t,f) in enumerate(STATS):
    a=st.cell(r+1+i,2,t); b=st.cell(r+1+i,3,f)
    a.font=F(size=11); b.font=F(size=12,bold=True,color=NAVY); b.alignment=Alignment(horizontal="left",indent=1)
    for x in (a,b): x.border=BORDER; x.fill=fill(GREY)
    a.alignment=Alignment(indent=1,vertical="center"); st.row_dimensions[r+1+i].height=22
r=30; section(r,"About")
ABOUT=[("Maintained by","Mertcanboyar on GitHub",False),("Version","2.1 (generated from the GitHub repository)",False),("Licence","CC BY 4.0: share and adapt with credit",False),("Source and feedback",REPO,False)]
for i,(k,v,ph) in enumerate(ABOUT):
    a=st.cell(r+1+i,2,k); st.merge_cells(f"C{r+1+i}:D{r+1+i}"); b=st.cell(r+1+i,3,v)
    a.font=F(size=11,bold=True); b.font=F(size=11); a.border=BORDER; b.border=BORDER; st.cell(r+1+i,4).border=BORDER
    a.alignment=Alignment(indent=1,vertical="center"); b.alignment=Alignment(indent=1,vertical="center",wrap_text=True)
    if ph: b.fill=fill(YEL)
    st.row_dimensions[r+1+i].height=22
st.row_dimensions[r+3].height=34
para(r+6,"Tool and credential names are examples, not endorsements; details change, so check with the provider.",20)
st[f"B{r+6}"].font=F(size=9,italic=True,color="7F7F7F")

for ws,col in [(st,NAVY),(ov,NAVY),(sm,"548235"),(ce,"2E75B6"),(tl,"7030A0"),(ro,"BF8F00"),(co,"FFC000"),(ch,"7F7F7F")]:
    ws.sheet_properties.tabColor=col
wb.active=0
os.makedirs(os.path.join(ROOT,"dist"),exist_ok=True)
wb.save(os.path.join(ROOT,"dist","Legal_Engineering_Skills_Map.xlsx"))

# ---------- Markdown views ----------
def esc(t): return str(t or "").replace("|","\\|").replace("\n"," ")
md=["# Legal Engineering Skills Map","","_Generated from `data/skills.csv`. Do not edit this file directly; edit the CSV instead._",""]
for p,rows in SKILLS.items():
    md+=[f"## {p} ({len(rows)})",""]
    for sb in SUBS[p]:
        md+=[f"### {sb}","","| ID | Skill | What it looks like in practice | Level |","|---|---|---|---|"]
        md+=[f"| {d['id']} | **{esc(d['skill'])}** | {esc(d['description'])} | {d['level']} |" for d in rows if d["sub_category"]==sb]
        md.append("")
def table(title,name):
    rows=read(name); head=list(rows[0].keys())
    out=[f"## {title} ({len(rows)})","","| "+" | ".join(h.replace("_"," ").capitalize() for h in head)+" |","|"+"---|"*len(head)]
    out+=["| "+" | ".join(esc(v) for v in d.values())+" |" for d in rows]; return out+[""]
md+=table("Certifications and programmes","certifications.csv")+table("Tools and stack","tools.csv")+table("Role archetypes","roles.csv")
open(os.path.join(ROOT,"SKILLS.md"),"w",encoding="utf-8").write("\n".join(md))

# ---------- README stats block ----------
rp=os.path.join(ROOT,"README.md")
if os.path.exists(rp):
    t=open(rp,encoding="utf-8").read(); a,b="<!-- STATS:START -->","<!-- STATS:END -->"
    if a in t and b in t:
        width=max(len(v) for v in SUBS.values())
        lines=["| "+" | ".join(f"{p} ({len(SKILLS[p])})" for p in PILLARS)+" |","|---|---|---|"]
        for j in range(width):
            cells=[]
            for p in PILLARS:
                if j<len(SUBS[p]):
                    sb=SUBS[p][j]; cells.append(f"{sb} · {sum(1 for d in SKILLS[p] if d['sub_category']==sb)}")
                else: cells.append("")
            lines.append("| "+" | ".join(cells)+" |")
        total=sum(len(v) for v in SKILLS.values())
        block=f"**{total} skills · {len(CERTS)} certifications and programmes · {len(TOOLS)} tool categories · {len(ROLES)} role archetypes**\n\n"+"\n".join(lines)
        t=t[:t.index(a)+len(a)]+"\n"+block+"\n"+t[t.index(b):]
        open(rp,"w",encoding="utf-8").write(t)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import diagrams
diagrams.build(ROOT, SKILLS, SUBS, len(CERTS), len(TOOLS), read("roles.csv"))
print("built", {p:len(v) for p,v in SKILLS.items()})
