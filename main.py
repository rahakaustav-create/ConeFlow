"""ConeFlow desktop demo. No hardware connections."""
import tkinter as tk
import customtkinter as ui
from controller import train, select

BG, PANEL, MINT, TEXT, MUTED = '#0a1423','#13253b','#50e1bd','#f0f6ff','#a6bad2'

def forecast(model, quantity, cartons, priority):
    q, n = int(quantity), int(cartons)
    if not 1 <= n <= 100000:
        raise ValueError('Use 1 to 100,000 cartons.')
    options = select(model, q, 'cost' if priority == 'Lowest cost' else 'seconds')
    p = options[0]
    return p, len(options), n*p['cost'], n*p['seconds']/60

def events(p):
    yield 'Inspection  /  Wrap and buffer', 0
    for i in range(p['moves']):
        loaded = i*p['grip']
        if loaded and loaded % (p['rows']*p['cols']) == 0:
            yield 'Insert separator', loaded
        yield 'Transfer', loaded
    yield 'Seal carton', p['q']
    yield 'Assisted pallet transfer', p['q']

class App(ui.CTk):
    def __init__(self, model):
        super().__init__()
        self.model = model
        self.job = None
        self.title('ConeFlow   •   Packaging simulator')
        self.geometry('1050x680')
        self.minsize(930,645)
        self.configure(fg_color=BG)
        self.grid_columnconfigure(1,weight=1)
        self.grid_rowconfigure(1,weight=1)
        def label(parent, text, size=14, color=TEXT):
            w = ui.CTkLabel(parent,text=text,font=ui.CTkFont(size=size,weight='bold'),
                            text_color=color,anchor='w',justify='left')
            w.pack(fill='x',padx=20,pady=5)
            return w
        top=ui.CTkFrame(self,fg_color=BG)
        top.grid(row=0,columnspan=2,sticky='ew',pady=10)
        label(top,'ConeFlow    /    Packaging simulator',24)
        left=ui.CTkFrame(self,fg_color=PANEL)
        left.grid(row=1,column=0,sticky='ns',padx=(20,12))
        label(left,'PRODUCTION ORDER',14,MINT)
        def entry(name,value):
            label(left,name,14,MUTED)
            field=ui.CTkEntry(left,width=216,height=36)
            field.insert(0,value)
            field.pack(padx=20)
            field.bind('<Return>',self.calculate)
            field.bind('<KeyRelease>',self.debounce)
            return field
        self.qty=entry('Cones per carton','18')
        self.batch=entry('Number of cartons','100')
        label(left,'Optimise for',14,MUTED)
        self.goal=ui.CTkOptionMenu(left,values=['Lowest cost','Shortest cycle'],
                                   command=self.calculate,width=216,height=36)
        self.goal.pack(padx=20)
        ui.CTkButton(left,text='Run simulation',command=self.calculate,width=216,
                     height=40,fg_color=MINT,text_color=BG,hover_color='#36bd9a').pack(pady=18)
        label(left,'Full layers only',14,MINT)
        label(left,'6, 8, 12, 16, 18 or 24 cones',13)
        label(left,'One carton shown at\naccelerated speed.',13,MUTED)
        right=ui.CTkFrame(self,fg_color=PANEL)
        right.grid(row=1,column=1,sticky='nsew',padx=(0,20))
        self.heading=label(right,'',19)
        self.details=label(right,'',14,MUTED)
        self.canvas=tk.Canvas(right,bg=BG,highlightthickness=0,height=256,width=580)
        self.canvas.pack(fill='both',expand=True,padx=16,pady=6)
        self.status=label(right,'',15,MINT)
        self.totals=label(right,'',16)
        self.summary=label(right,'',14,MUTED)
        ui.CTkLabel(self,text='Synthetic model   •   Illustrative costs and times   •   No equipment connected',
                    text_color=MUTED).grid(row=2,columnspan=2,pady=10)
        self.after_idle(self.calculate)

    def stop(self):
        if self.job is not None:
            self.after_cancel(self.job)
            self.job=None

    def debounce(self,event):
        if event.keysym not in ('Return','Tab'):
            self.stop()
            self.job=self.after(300,self.calculate)

    def calculate(self,*args):
        self.stop()
        try:
            p,count,cost,minutes=forecast(self.model,self.qty.get(),self.batch.get(),self.goal.get())
        except ValueError:
            self.canvas.delete('all')
            self.heading.configure(text='Order on hold')
            self.status.configure(text='Use a supported cone count and 1–100,000 whole cartons.')
            for w in (self.details,self.totals,self.summary):
                w.configure(text='')
            return
        self.heading.configure(text=f"{p['box']} carton    /    {p['rows']} × {p['cols']} cones × {p['layers']} layers")
        self.details.configure(text=f"{p['rate']} cones/min    •    {p['moves']} picks of {p['grip']}    •    {p['separators']} separators    •    {count} options ranked")
        self.totals.configure(text=f"Per carton     {p['seconds']:.1f} seconds     /     ₹{p['cost']:.2f}")
        self.summary.configure(text=f"Full order      {minutes:,.1f} minutes     /     ₹{cost:,.2f}")
        self.plan=p
        self.frames=list(events(p))
        self.draw(0)

    def draw(self,tick):
        c=self.canvas
        c.delete('all')
        p=self.plan
        stage,loaded=self.frames[tick//30]
        f=(tick%30)/29
        x0=max(0,(c.winfo_width()-570)//2)
        def rect(x,y,w,h,color):
            c.create_rectangle(x+x0,y,x+x0+w,y+h,fill=color,outline='')
        def cone(x,y):
            c.create_polygon(x0+x-10,y,x0+x-7,y-28,x0+x+7,y-28,x0+x+10,y,fill=MINT)
            rect(x-6,y-31,12,4,'#f6ce82')
            for d in (6,12,18,24):
                rect(x-7,y-d,14,1,'#279d90')
        rect(12,200,255,18,'#385169')
        for i in range(10):
            rect(15+i*25+int(f*25)%25,204,4,10,MUTED)
        for i in range(4):
            cone(28+i*32+f*32,199)
        rect(69,135,6,64,'#389bec')
        rect(69,135,36,6,'#389bec')
        transfer=stage=='Transfer'
        done=loaded+(p['grip'] if transfer and f==1 else 0)
        per=p['rows']*p['cols']
        layers=p['layers']
        offset=round(70*f) if stage.startswith('Assisted') else 0
        box=315+offset
        rect(box,198-40*layers,176,40*layers+5,'#ac794a')
        for j in range(layers):
            y=200-j*40
            rect(box+4,y-38,168,36,'#3f342d')
            filled=min(per,max(0,done-j*per))
            if filled:
                rect(box+4,y-38,168*filled/per,36,'#167e76')
            c.create_text(box+x0+88,y-20,text=f'Layer {j+1}    {filled}/{per}',fill=TEXT)
        if loaded==p['q']:
            rect(box,192-40*layers,176,7,'#f0ba70')
        rect(156,14,315,6,'#48647f')
        a=min(1,max(0,(f-.25)*2)) if transfer else 0
        x=210+190*a
        y=155-122*min(1,f*4) if transfer else 65
        if transfer and f>.75:
            y=33+(f-.75)*4*(130-40*(loaded//per))
        rect(x-5,19,10,y-19,MUTED)
        rect(x-43,y,86,7,'#4c9eff')
        if transfer and f<1:
            for i in range(p['grip']):
                cone(x+(i-(p['grip']-1)/2)*27,y+38)
        elif stage=='Insert separator':
            rect(box,30+f*(168-40*(loaded//per)),176,5,'#ffcf87')
        self.status.configure(text=f'{stage}     •     {done} / {p["q"]} cones')
        if tick+1<len(self.frames)*30:
            self.job=self.after(35,self.draw,tick+1)
        else:
            self.job=None
            self.status.configure(text=f"Carton complete    •    {done} cones    •    Run simulation to replay")

if __name__=='__main__':
    ui.set_appearance_mode('dark')
    model,_=train()
    App(model).mainloop()
