from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None
has_timer_started = False

# ---------------------------- TIMER RESET ------------------------------- # 
def timer_reset():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text = "00:00")
    timer_label.config(text="Timer")
    check_mark_label.config(text= "")
    global reps
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #

def timer_start():
    global reps, has_timer_started
    if not has_timer_started:

        has_timer_started = True
        reps += 1
        work_sesh = WORK_MIN * 60
        s_break_sesh = SHORT_BREAK_MIN * 60
        l_break_sesh = LONG_BREAK_MIN * 60


        if reps % 8 == 0:
            count_down(l_break_sesh)
            timer_label.config(text=" Long  Break", fg= RED)

        elif reps % 2 == 0:
            count_down(s_break_sesh)
            timer_label.config(text = " Short Break", fg= PINK)

        else:
            count_down(work_sesh)
            timer_label.config(text = " Work", fg= GREEN)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    count_min = math.floor(count / 60)
    count_sec = count % 60

    if count_sec < 10:
        count_sec = f"0{count_sec}"

    #  check if the Minutes is less than zero, then let the minutes show "00"
    if count_min < 1:
        canvas.itemconfig(timer_text, text=f"00:{count_sec}")
    else:
        canvas.itemconfig(timer_text, text = f"{count_min}:{count_sec}")


    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        global has_timer_started
        has_timer_started = False
        timer_start()
        check_marks = math.floor(reps/2) * "✔"
        check_mark_label.config(text= check_marks)
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)



canvas = Canvas(width=200, height=224, bg= YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100,112, image= tomato_img )
timer_text = canvas.create_text(100,130, text= "00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(row= 1, column= 1)

timer_label= Label(text="Timer", fg= GREEN, font=(FONT_NAME, 35, "bold"), bg= YELLOW)
check_mark_label= Label(fg= GREEN, font=(FONT_NAME, 20, "bold"), bg= YELLOW)
timer_label.grid(row=0, column= 1)
check_mark_label.grid(row=3, column= 1)

start_button = Button(text="Start",highlightthickness=0, command= timer_start)
reset_button = Button(text="Reset",highlightthickness=0, command =  timer_reset)
start_button.grid(row= 2, column= 0)
reset_button.grid(row= 2, column= 2)


window.mainloop()