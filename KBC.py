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

loading_check = [False, False, False]
#                qzpage lbpage rspage

root = Tk()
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

    
def get_winners():
    winners = []
    for i in range(len(players)):
            if players[i].score == players[0].score:
                winners.append(players[i])
            else:
                break
    return winners

def show_winner():
    if players[0].score != players[1].score:
        l = Label(rspage, text=f"{players[0].name} won the game with {players[0].score} points.", font="Arial 12", bg=color1)
        l.pack(pady=100)
    else:
        l1 = Label(rspage, text="Winners are:", font="Arial 14", bg=color1)
        l1.pack(pady=100)
        winners = get_winners()
        for player in winners:
            l2 = Label(rspage, text=f"{player.name} with {player.score} points.", wraplength=800, font="Arial 12", bg=color1)
            l2.pack()
    
def load_rspage():
    loading_check[2] = True
    sort(players)
    show_winner()
    restart_btn = Button(rspage, text="Restart Game",       bg=color2, height=2, command=restart)
    restart_btn.pack(side='bottom', pady=200)

def load_qzpage():
    loading_check[0] = True
    qz_frame1 = Frame(qzpage, bg=color4)
    qz_frame1.pack(fill="x", padx=70, pady=70)

    q_label1 = Label(qz_frame1, text=f"{players[pi.get()].name}'s Question", font=("Arial", 14, "bold"), bg=color4)
    q_labels.append(q_label1)
    q_label1.pack(side="top", anchor="nw")
    q_label2 = Label(qz_frame1, text=data[i.get()]['q'], bg=color3, font=("Arial", 9), wraplength=900, justify='left', padx=30, pady=20)
    q_labels.append(q_label2)
    q_label2.pack(side="top", anchor="sw", pady=30, padx=10)

    opt_label1 = Label(qz_frame1, text="Options", font=("Arial", 14, "bold"), bg=color4)
    opt_label1.pack(side="top", anchor="sw")
    opt_frame = Label(qz_frame1, bg=color3)
    opt_frame.pack(side="bottom", anchor="sw", fill='x')

    opt_label_a = Label(opt_frame, text=f"(a) {data[i.get()]['opt'][0]}", font=("Arial", 9), bg=color3, wraplength=950, justify='left', padx=30, pady=20)
    opt_labels.append(opt_label_a)
    opt_label_a.pack(side="top", anchor="nw", fill='x')
    opt_label_b = Label(opt_frame, text=f"(b) {data[i.get()]['opt'][1]}", font=("Arial", 9), bg=color3, wraplength=950, justify='left', padx=30, pady=20)
    opt_labels.append(opt_label_b)
    opt_label_b.pack(side="top", anchor="nw", fill='x')
    opt_label_c = Label(opt_frame, text=f"(c) {data[i.get()]['opt'][2]}", font=("Arial", 9), bg=color3, wraplength=950, justify='left', padx=30, pady=20)
    opt_labels.append(opt_label_c)
    opt_label_c.pack(side="top", anchor="nw", fill='x')
    opt_label_d = Label(opt_frame, text=f"(d) {data[i.get()]['opt'][3]}", font=("Arial", 9), bg=color3, wraplength=950, justify='left', padx=20, pady=20)
    opt_labels.append(opt_label_d)
    opt_label_d.pack(side="top", anchor="nw", fill='x')

    qz_frame2 = Frame(qzpage, bg=color4)
    qz_frame2.pack()

    
    options = ["a", "b", "c", "d"]

    for j, temp in enumerate(options):
        btn = Button(qz_frame2, text=temp, font=("Arial", 10), padx=70, bg=color3, command=lambda t=temp: check_ans(t))
        btn.grid(row=0, column=j, sticky="nsew", padx=40)
        opt_btns.append(btn)
        
    
    next_qs_btn = Button(qzpage, text='Next', bg=color2, command=next_question)
    next_qs_btn.pack(pady=100)
    

def load_lbpage():
    loading_check[1] = True
    lb_heading = Label(lbpage, text="List of players after elimination", font=("Arial", 14), wraplength=800, bg=color1)
    lb_heading.pack(pady=160)

    plr_list = Frame(lbpage, bg=color4)
    plr_list.pack(fill="x", padx=50)
    show_player_list(plr_list)
    continue_btn = Button(lbpage, text="continue", bg=color2, command=lambda:show_frame(qzpage))
    continue_btn.pack(pady=150)

def show_frame(frame):
    if frame == qzpage and not loading_check[0]:
        load_qzpage()
    elif frame == lbpage and not loading_check[1]:
        load_lbpage()
    elif frame == rspage and not loading_check[2]:
        load_rspage()
    frame.tkraise()

def enroll():
    name = input_name.get()
    age = input_age.get()
    if name.strip() != '' and age.strip().isdigit():
        player = Player(name, int(age))
        players.append(player)
        tp.set(tp.get()+1)
        input_name.delete(0, END)
        input_age.delete(0, END)
    else:
        pass
    
def next():
    if len(players) >= 2:
        enroll()
        show_frame(qzpage)
        calculate_round()
    

    
def check_ans(x):
    if not answered.get():
        answered.set(True)
        if x == data[i.get()]['a']:
            players[pi.get()].score += 1
            show_color(data[i.get()]['a'])
        else:
            show_color(data[i.get()]['a'], x)
    
def next_question():
    if answered.get():
        opt_btns[0].config(bg=color3)
        opt_btns[1].config(bg=color3)
        opt_btns[2].config(bg=color3)
        opt_btns[3].config(bg=color3)
        if pi.get() >= tp.get() - 1:
            pi.set(0)
            if sri.get() != 2:
                sri.set(sri.get()+1)
            else:
                sri.set(0)
                if ri.get() == tr.get()-1:
                    show_frame(rspage)
                else:
                    ri.set(ri.get()+1)
                    eliminate(players)
                    tp.set(len(players))
                    show_frame(lbpage)
        else:
            t = pi.get()
            pi.set(t+1)
        t = i.get()
        i.set(t+1)
        answered.set(False)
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
    show_frame(erpage)
    players.clear() 
    i.set(0)
    pi.set(0)
    tp.set(0)
    ri.set(0)
    sri.set(0)
                
root.title("KBC")
container = Frame(root, bg="red")
container.pack(expand=True, fill="both")

container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)

# Home page
hmpage = Frame(container, bg=color1)
hmpage.grid(row=0, column=0, sticky="nsew")

hm_heading = Label(hmpage, text="KBC", bg=color1, font="Arial 34 bold").pack(pady=380)

start_btn = Button(hmpage, text="start", height=2, width=5, bg=color2, command=lambda:show_frame(erpage), relief="groove")
start_btn.pack(pady=500)


# Enrollment page
erpage = Frame(container, bg=color1)
erpage.grid(row=0, column=0, sticky="nsew")

er_frame1 = Frame(erpage, bg=color1)
er_frame1.pack(fill="x")
back_btn = Button(er_frame1, text="←", bg=color1, command=lambda:show_frame(hmpage), relief="solid")
back_btn.pack(anchor="nw", padx=50, pady=70)
er_heading = Label(er_frame1, text="Candidates are requested to enroll their names below.", bg=color1, font="Arial 12", wraplength=900)
er_heading.pack()

er_frame2 = Frame(erpage, bg=color1)
er_frame2.pack(anchor="center", pady=30)

label_name = Label(er_frame2, text="Name: ", bg=color1)
label_name.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
input_name = Entry(er_frame2)
input_name.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

label_age = Label(er_frame2, text="Age: ", bg=color1)
label_age.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
input_age = Entry(er_frame2)
input_age.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)

er_frame3 = Frame(erpage, bg=color1)
er_frame3.pack(anchor="center", fill="x", padx=100, pady=50)
submit_btn = Button(er_frame3, text="Submit", bg=color2,command=lambda:enroll())
submit_btn.pack(side="left")
next_page_btn = Button(er_frame3, text="Next", bg=color2, command=next)
next_page_btn.pack(side="right")

# Quiz page
qzpage = Frame(container, bg=color4)
qzpage.grid(row=0, column=0, sticky="nsew")


# leaderboard page
lbpage = Frame(container, bg=color1)
lbpage.grid(row=0, column=0, sticky="nsew")


# Result page
rspage = Frame(container, bg=color1, pady=300)
rspage.grid(row=0, column=0, sticky="nsew")


hmpage.tkraise()


root.mainloop()