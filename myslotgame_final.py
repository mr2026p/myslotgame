#change win meter labels, add more wins, put in list
#spin works! auto-stops, random changes images, simulates a reel
#center payline works, different combos, win table list works
#credit meter adds, updates, win meter updates
#money button, adds, subtracts correctly, adds to wins correct win meter
#and credit meter

#AS OF 2/2/2015:
#issue - only thing, if bet not pressed yet, add money only adds 600 if pressed
#more than twice
#how to - speed up reels, evaluate wins different or better
#add - paytable, right now wild wild eleph pays 1000, tiki tiki tiki pays 100
#other pays as well for 10, 20, 50
#how to - add more symbols on the reel strip
#how to - add payline graphic for center payline, highlight or borders around
#wins combo


import tkinter as tk
import random


counter = 0
random_number = 10
flag = 0
winamount = 0
winvalue = 0
current_credit = 0
global winstable
winstable = (10, 20, 50, 100, 1000)
def counter_label(label):
  counter = 0
  
  def count():
      global counter
      global random_number
      global flag
      global strips
      global winvalue
      global current_credit
      if flag == 1 :
        counter = 0
        exit 
      else :
        counter += 1
        if counter<100 :
          random.seed(random_number)
          random_number = random.randrange(1, 500, 1)
          random.shuffle(reels)        
          strips = (reels[0], reels[1], reels[2], reels[3], reels[4], reels[5], reels[6], reels[7], reels[8])
          if counter == 99 :
            if strips[3] == reel1 and strips[4] == reel7 and strips[5] == reel5 :
              winvalue = winstable[0]
              wins(winlabel)
            elif strips[3] == reel3 and strips[4] == reel7 and strips[5] == reel2 :
              winvalue = winstable[1]
              wins(winlabel)
            elif strips[3] == reel5 and strips[4] == reel6 and strips[5] == reel7 :
              winvalue = winstable[2]
              wins(winlabel)
            elif ((strips[3] == reel1 and strips[4] == reel1 or strips[5] == reel1) and (strips[3] == reel2 and strips[4] == reel2 or strips[5] == reel2) and (strips[3] == reel4 or strips[4] == reel4 or strips[5] == reel4)) :
              winvalue = winstable[3]
              wins(winlabel)
            elif ((strips[3] == reel7 or strips[4] == reel7) and (strips[3] == reel8 or strips[4] == reel8) and (strips[5] == reel6)) :
              winvalue = winstable[4]
              wins(winlabel)
            elif (strips[3] == reel2 and strips[4] == reel2 and strips[5] == reel2) :
              winvalue = winstable[3]
              wins(winlabel)
            elif strips[3] == reel7 or strips[4] == reel7 or strips[5] == reel7 :
              winvalue = winstable[2]
              wins(winlabel)

          label.config(image=strips[0])
          label.after(100, count)
          label1.config(image=strips[1])
          label1.after(100, count)
          label2.config(image=strips[2])
          label2.after(100, count)
          label3.config(image=strips[3])
          label3.after(70, count)
          label4.config(image=strips[4])
          label4.after(70, count)
          label5.config(image=strips[5])
          label5.after(70, count)
          label6.config(image=strips[6])
          label6.after(50, count)
          label7.config(image=strips[7])
          label7.after(50, count)
          label8.config(image=strips[8])
          label8.after(50, count)
          
        else :
          flag = 1
          game_over.config(text="Game Over!")
          if (current_credit <=0 or current_credit<10) :
            button2.config(state="disabled")
            game_over.config(text="Add Money\nTo Play!")
          
  count()
def wins(winlabel) :
    global winvalue
    #global current_credit
    string_label = "Total Won:\n " + str(winvalue)
    winlabel.config(text=string_label)
    towinmeter(winmeter)
    tocreditmeter(creditmeter)        

def cashOut() :
    global current_credit
    global flag3
    game_over.config(text="Paid : \n" + str(current_credit))
    creditmeter.config(text=str(0))
    button2.config(state="disabled")

    flag3 = 1
   # paidmeter.config(text=str(current_credit))

def buttonSpin() :
    game_over.config(text="Good Luck!!")
    winlabel.config(text="")
    global flag2
    global flag
    global startamt
    global current_credit
    global x
    
    winmeter.config(text=str(0))
    if flag2 == 1 :
      current_credit = startamt-10
      creditmeter.config(text=str(current_credit))
      flag2 = 0
    elif (current_credit != 0) :
      x = current_credit - 10
      creditmeter.config(text=str(x))
      current_credit = x
    elif (current_credit <= 0 or current_credit<10) :
      button2.config(state="disabled")
      #game_over.config(text="Add More Money To Play!")
      if (current_credit <= 0) :
        creditmeter.config(text=str(0))
        current_credit = 0  
      else :
        creditmeter.config(text=str(current_credit))
      #current_credit = 0
        #button2.config(state=DISABLED)
    flag = 0
    counter_label(label)
def addMoney() :
    global startamt
    global flag2
    global current_credit
    button2.config(state="normal")
    flag2 = 1
    startamt = 300 + current_credit
    creditmeter.config(text=str(startamt))
    if (current_credit == 0) :
      current_credit += 300
    elif (current_credit != 300) :
      current_credit += 300
    if flag3 == 1 :
        game_over.config(text="Add Money\nTo Play!")
      #not working correctly on initial, but does after spin pressed, adds 600 only max
      #adds 300 everytime pressed after first play
def towinmeter(winmeter) :
    global winvalue
    winmeter.config(text=str(winvalue))
def tocreditmeter(creditmeter) :
    global winvalue
    global winamount
    global current_credit
    global x
    x += winvalue
    creditmeter.config(text=str(x))
    current_credit = x
   # if (current_credit <=0 or current_credit<10) :
    #  button2.config(state="disabled")
 
root = tk.Tk()
root.title("JUNGLE SLOTS")
frame = tk.Frame(root)
frame.pack()
bottomframe = tk.Frame(root)
bottomframe.pack(side="bottom")
topframe = tk.Frame(root)
topframe.pack(side="top")
reel1=tk.PhotoImage(file="C:\python34 scripts\SymTiki.png")
reel2=tk.PhotoImage(file="C:\python34 scripts\SymMelon.png")
reel3=tk.PhotoImage(file="C:\python34 scripts\SymIdol.png")
reel4=tk.PhotoImage(file="C:\python34 scripts\SymElephant.png")
reel5=tk.PhotoImage(file="C:\python34 scripts\SymTorch.png")
reel6=tk.PhotoImage(file="C:\python34 scripts\SymStonehead.png")
reel7=tk.PhotoImage(file="C:\python34 scripts\SymWild.png")
reel8=tk.PhotoImage(file="C:\python34 scripts\SymToucan.png")
reel9=tk.PhotoImage(file="C:\python34 scripts\SymHippo.png")
reels = [reel1, reel2, reel3, reel4, reel5, reel6, reel7, reel8, reel9]
label = tk.Label(frame, image=reels[0])
label.grid(row=0, column=0)
label1 = tk.Label(frame, image=reels[1])
label1.grid(row=0, column=1)
label2 = tk.Label(frame, image=reels[2])
label2.grid(row=0, column=2)
label3 = tk.Label(frame, image=reels[3])
label3.grid(row=1, column=0)
label4 = tk.Label(frame, image=reels[4])
label4.grid(row=1, column=1)
label5 = tk.Label(frame, image=reels[5])
label5.grid(row=1, column=2)
label6 = tk.Label(frame, image=reels[6])
label6.grid(row=2, column=0)
label7 = tk.Label(frame, image=reels[7])
label7.grid(row=2, column=1)
label8 = tk.Label(frame, image=reels[8])
label8.grid(row=2, column=2)
winlabel = tk.Label(frame, fg="blue")
winlabel.grid(row=2, column=3)
wintitle = tk.Label(frame, width=10, fg="dark red")
wintitle.grid(row=3, column=3)
wintitle.config(text="WINS")
winmeter = tk.Label(frame, width=10, fg="red")
winmeter.grid(row=4, column=3)
credittitle = tk.Label(frame, width=10, fg="dark green")
credittitle.grid(row=3, column=4)
credittitle.config(text="CREDITS")
creditmeter = tk.Label(frame, width=10, fg="green")
creditmeter.grid(row=4, column=4)
#paidmeter = tk.Label(frame, width=10, fg="red")
#paidmeter.grid(row=1, column = 3)
game_over = tk.Label(frame, text = 'Add Money\nTo Play!', fg="red")
game_over.grid(row=0, column=3, sticky="W")
btnframe = tk.Frame(root)
btnframe.pack(side="right")
button2 = tk.Button(frame, state="disabled", text='Bet 10', width = 5, height = 5, command=buttonSpin)
button2.grid(row=2, column=4)
button3 = tk.Button(frame, text='Add 300 Credits', width = 15, height = 5, command=addMoney)
button3.grid(row=1, column=4)
button4 = tk.Button(frame, text='Cash Out', width = 10, height = 5, command=cashOut)
button4.grid(row=0, column=4)
root.mainloop()
