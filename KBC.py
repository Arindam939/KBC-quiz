from tkinter import *
import csv
import random
from backend import Player, loadData, eliminate, sort

color1 = "#B3EBF2"
color2 = "#85D1DB"
color3 = "#B6F2D1"
color4 = "#C9FDF2"
color5 = "#86ff86"
color6 = "#fa8585"

p1 = Player("IU", 34)
p2 = Player("Ji-eun", 30)
p3 = Player('Arindam', 18)
players = []
q_labels = []
opt_labels = []
opt_btns = []
data = loadData()
random.shuffle(data)

root = Tk()
sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
gap = sh // 40  # spacing now depends on screen size
if sw > sh:  # computer (wide screen). A phone in portrait fills the screen by itself
    w, h = min(1000, sw - 80), min(720, sh - 100)
    root.geometry(f"{w}x{h}+{(sw - w) // 2}+{max((sh - h) // 2 - 30, 0)}")
# change these into global variables !!!!!
i = IntVar() # Question index 
i.set(0)
pi = IntVar() # player index
pi.set(0)
tp = IntVar() # total number of players
#tp.set(0)
tp.set(0)
ri = IntVar() # Round index
ri.set(0)
sri = IntVar() # Sub Round Index 
sri.set(0)
tr = IntVar() # Total round
answered = BooleanVar() # checks if answered
answered.set(False)


# functions
def make_button(parent, text, command, width=12):
    '''One look for every button. width is in characters, so it scales on a phone too'''
    return Button(parent, text=text, command=command, width=width, bg=color2, activebackground=color3,
                  font=("Arial", 12, "bold"), relief="flat", bd=0, pady=8, cursor="hand2")

def calculate_round():
    num_q = len(data)
    num_plr = len(players)
    if num_plr >= 1 and num_plr <= 3:
        tr.set(1)
    elif num_plr <= 6:
        tr.set(2)
    elif num_plr > 6:
        tr.set(3)

def update_question():
    q_labels[0].config(text=f"{players[pi.get()].name}'s Question")
    q_labels[1].config(text=data[i.get()]['q'])
    
    opt_labels[0].config(text=f"(a) {data[i.get()]['opt'][0]}")
    opt_labels[1].config(text=f"(b) {data[i.get()]['opt'][1]}")
    opt_labels[2].config(text=f"(c) {data[i.get()]['opt'][2]}")
    opt_labels[3].config(text=f"(d) {data[i.get()]['opt'][3]}")
    
def show_color(g, r=None):
    if r != None:
        if r == "a":
            opt_btns[0].config(bg=color6)
        elif r == "b":
            opt_btns[1].config(bg=color6)
        elif r == "c":
            opt_btns[2].config(bg=color6)
        elif r == "d":
            opt_btns[3].config(bg=color6)
    
    if g == "a":
        opt_btns[0].config(bg=color5)
    elif g == "b":
        opt_btns[1].config(bg=color5)
    elif g == "c":
        opt_btns[2].config(bg=color5)
    elif g == "d":
        opt_btns[3].config(bg=color5)

    
def clear(page):
    for widget in page.winfo_children():
        widget.destroy()

def auto_wrap(label):
    '''Re-wraps the text whenever the label's width changes'''
    label.bind("<Configure>", lambda e: label.config(wraplength=e.width - 2 * int(str(label.cget("padx"))) - 10))

def show_winner(box):
    winners = [p for p in players if p.score == players[0].score]
    if len(winners) == 1:
        Label(box, text=f"{winners[0].name} won the game with {winners[0].score} points.", font="Arial 12", bg=color1).pack()
    else:
        Label(box, text="Winners are:", font="Arial 14", bg=color1).pack(pady=gap)
        for player in winners:
            Label(box, text=f"{player.name} with {player.score} points.", font="Arial 12", bg=color1).pack()

def load_rspage():
    clear(rspage)
    sort(players)
    box = Frame(rspage, bg=color1)
    box.pack(expand=True)
    show_winner(box)
    make_button(box, "Restart Game", restart, 16).pack(pady=gap * 2)

def load_qzpage():
    box = Frame(qzpage, bg=color4)
    box.pack(expand=True, fill="x", padx=gap * 2)

    q_label1 = Label(box, font=("Arial", 14, "bold"), bg=color4)
    q_label1.pack(anchor="w")
    q_label2 = Label(box, bg=color3, font=("Arial", 10), wraplength=sw // 2, justify="left", padx=30, pady=gap // 2)
    q_label2.pack(fill="x", pady=gap)
    auto_wrap(q_label2)
    q_labels.extend([q_label1, q_label2])

    Label(box, text="Options", font=("Arial", 14, "bold"), bg=color4).pack(anchor="w")
    for _ in range(4):
        label = Label(box, font=("Arial", 10), bg=color3, wraplength=sw // 2, justify="left", padx=30, pady=gap // 3)
        label.pack(fill="x")
        auto_wrap(label)
        opt_labels.append(label)

    btn_row = Frame(box, bg=color4)
    btn_row.pack(fill="x", pady=gap)
    for j, temp in enumerate("abcd"):
        btn_row.grid_columnconfigure(j, weight=1, uniform="ans")
        btn = make_button(btn_row, temp.upper(), lambda t=temp: check_ans(t), 3)
        # outer buttons line up with the edges of the options box
        btn.grid(row=0, column=j, sticky="ew", padx=(0 if j == 0 else gap // 2, 0 if j == 3 else gap // 2))
        opt_btns.append(btn)

    make_button(box, "Next", next_question).pack()
    update_question()

def load_lbpage():
    clear(lbpage)  # rebuilt every time, so scores are never old
    box = Frame(lbpage, bg=color1)
    box.pack(expand=True, fill="x", padx=gap * 2)
    Label(box, text="List of players after elimination", font=("Arial", 14), bg=color1).pack(pady=gap)
    plr_list = Frame(box, bg=color4)
    plr_list.pack(fill="x")
    show_player_list(plr_list)
    make_button(box, "Continue", lambda: show_frame(qzpage)).pack(pady=gap)

def show_frame(frame):
    if frame == qzpage and not opt_btns:
        load_qzpage()
    elif frame == lbpage:
        load_lbpage()
    elif frame == rspage:
        load_rspage()
    frame.tkraise()

def enroll():
    name = input_name.get().strip()
    age = input_age.get().strip()
    # each player needs at least 3 questions
    if name and age.isdigit() and len(players) < len(data) // 3:
        players.append(Player(name, int(age)))
        tp.set(len(players))
        input_name.delete(0, END)
        input_age.delete(0, END)

def start_game():
    enroll()  # adds the last typed name if Submit wasn't pressed
    if len(players) >= 2:
        calculate_round()
        show_frame(qzpage)

def check_ans(x):
    if not answered.get():
        answered.set(True)
        if x == data[i.get()]['a']:
            players[pi.get()].score += 1
            show_color(data[i.get()]['a'])
        else:
            show_color(data[i.get()]['a'], x)
    
def next_question():
    if not answered.get():
        return
    for btn in opt_btns:
        btn.config(bg=color2)
    answered.set(False)
    i.set(i.get() + 1)
    if pi.get() < tp.get() - 1:
        pi.set(pi.get() + 1)
    else:
        pi.set(0)
        if sri.get() != 2:
            sri.set(sri.get() + 1)
        else:
            sri.set(0)
            if ri.get() >= tr.get() - 1:
                show_frame(rspage)
                return
            ri.set(ri.get() + 1)
            eliminate(players)
            tp.set(len(players))
            if i.get() + 3 * len(players) > len(data):  # not enough questions left
                show_frame(rspage)
                return
            show_frame(lbpage)
    update_question()

def get_player_list(plr_list):
    list_of_players = []
    list_of_scores = []
    for i, player in enumerate(players):
        plr = Label(plr_list, text=f"{i+1}. {player.name}", wraplength=800, justify="left", anchor="w", padx=20, bg=color4)
        scr = Label(plr_list, text=f"{player.score}", bg=color4)
        list_of_players.append(plr)
        list_of_scores.append(scr)
    return list_of_players, list_of_scores
    
def show_player_list(plr_list):
    plr_list.grid_columnconfigure(0, weight=4)
    plr_list.grid_columnconfigure(1, weight=1)
    plr, scr = get_player_list(plr_list)
    L1 = Label(plr_list, text=" Name", font="Arial 10 bold", bg=color3)
    L1.grid(row=0, column=0, sticky="nsew", padx=8, pady=10)
    L2 = Label(plr_list, text="Score", font="Arial 10 bold", bg=color3)
    L2.grid(row=0, column=1, sticky="nsew", padx=8, pady=10)
    for i in range(len(plr)):
        plr[i].grid(row=i+1, column=0, sticky="nsew", padx=8, pady=5)
        scr[i].grid(row=i+1, column=1, sticky="nsew", padx=8, pady=5)
        
def restart():
    players.clear()
    q_labels.clear()
    opt_labels.clear()
    opt_btns.clear()
    clear(qzpage)
    for var in (i, pi, tp, ri, sri):
        var.set(0)
    answered.set(False)
    random.shuffle(data)
    show_frame(erpage)

root.title("KBC")
container = Frame(root, bg="red")
container.pack(expand=True, fill="both")

container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)

# Home page
hmpage = Frame(container, bg=color1)
hmpage.grid(row=0, column=0, sticky="nsew")

hm_box = Frame(hmpage, bg=color1)
hm_box.pack(expand=True)
Label(hm_box, text="KBC", bg=color1, font="Arial 34 bold").pack(pady=gap * 3)
make_button(hm_box, "Start", lambda: show_frame(erpage), 16).pack(pady=gap * 3)


# Enrollment page
erpage = Frame(container, bg=color1)
erpage.grid(row=0, column=0, sticky="nsew")

back_btn = Button(erpage, text="←", bg=color1, command=lambda: show_frame(hmpage), relief="solid")
back_btn.place(x=gap, y=gap)
er_box = Frame(erpage, bg=color1)
er_box.pack(expand=True, fill="x")
er_heading = Label(er_box, text="Candidates are requested to enroll their names below.", bg=color1, font="Arial 12", wraplength=sw // 2)
er_heading.pack(fill="x")
auto_wrap(er_heading)

er_frame2 = Frame(er_box, bg=color1)
er_frame2.pack(pady=gap)

label_name = Label(er_frame2, text="Name: ", bg=color1)
label_name.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
input_name = Entry(er_frame2)
input_name.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

label_age = Label(er_frame2, text="Age: ", bg=color1)
label_age.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
input_age = Entry(er_frame2)
input_age.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)

er_frame3 = Frame(er_box, bg=color1)
er_frame3.pack(pady=gap)
make_button(er_frame3, "Submit", enroll).pack(side="left", padx=gap // 2)
make_button(er_frame3, "Next", start_game).pack(side="left", padx=gap // 2)

# Quiz page
qzpage = Frame(container, bg=color4)
qzpage.grid(row=0, column=0, sticky="nsew")


# leaderboard page
lbpage = Frame(container, bg=color1)
lbpage.grid(row=0, column=0, sticky="nsew")


# Result page
rspage = Frame(container, bg=color1)
rspage.grid(row=0, column=0, sticky="nsew")


hmpage.tkraise()


root.mainloop()