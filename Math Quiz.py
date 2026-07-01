from tkinter import *
from tkinter import ttk
from random import randint, choice
import sqlite3
from datetime import datetime


quizFinished = False


# DATABASE

db = sqlite3.connect("quiz_history.db")
cursor = db.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
name TEXT,
score TEXT,
level TEXT,
date TEXT,
time TEXT
)
""")


db.commit()



# MAIN WINDOW

root = Tk()
root.geometry("650x700")
root.title("Math Quiz Application")
root.config(bg="#eef2f3")


score = 0
total = 0
questionNumber = 0

maxQuestions = 20

timeLeft = 300

timerRunning = False

highScore = 0

userName = ""

name = StringVar()
level = StringVar()



# START

def startQuiz():

    global userName,timerRunning,quizFinished


    if name.get()=="":
        resultLabel.config(
            text="Enter your name!",
            fg="red"
        )
        return



    userName=name.get()


    quizFinished=False

    timerRunning=True


    nameBox.config(state="disabled")
    startButton.config(state="disabled")
    levelBox.config(state="disabled")


    updateTimer()

    newQuestion()





# TIMER

def updateTimer():

    global timeLeft,timerRunning


    if timerRunning==False:
        return



    m=timeLeft//60
    s=timeLeft%60


    timerLabel.config(
        text=f"Time Left : {m}:{s:02d}"
    )



    if timeLeft>0:

        timeLeft-=1

        root.after(1000,updateTimer)


    else:

        timerRunning=False

        showResult()





# QUESTIONS

def newQuestion():

    global num1,num2,answer,operator,questionNumber


    if questionNumber >= maxQuestions:

        showResult()

        return



    questionNumber += 1



    if level.get()=="Easy":

        num1=randint(1,20)
        num2=randint(1,20)



    elif level.get()=="Medium":

        num1=randint(1,50)
        num2=randint(1,50)



    else:

        num1=randint(1,100)
        num2=randint(1,100)





    operator=choice(["+","-","*"])



    if operator=="+":

        answer=num1+num2



    elif operator=="-":

        if num1<num2:
            num1,num2=num2,num1


        answer=num1-num2



    else:

        answer=num1*num2





    questionLabel.config(
        text=f"Question {questionNumber}/{maxQuestions}\n\n{num1}{operator}{num2}"
    )
    # CHECK ANSWER

def checkAnswer():

    global score,total


    if quizFinished:
        return



    total += 1



    if givenAnswer.get() == str(answer):

        score += 1

        resultLabel.config(
            text="✅ Correct!",
            fg="green"
        )


    else:

        resultLabel.config(
            text=f"❌ Answer: {answer}",
            fg="red"
        )



    scoreLabel.config(
        text=f"Score : {score}/{total}"
    )



    givenAnswer.set("")



    if questionNumber == maxQuestions:

        root.after(500,showResult)


    else:

        root.after(800,newQuestion)





# SAVE HISTORY

def saveScore():

    date=datetime.now().strftime("%d-%m-%Y")

    time=datetime.now().strftime("%I:%M %p")



    cursor.execute(
        "INSERT INTO history VALUES(?,?,?,?,?)",
        (
        userName,
        f"{score}/{maxQuestions}",
        level.get(),
        date,
        time
        )
    )


    db.commit()





# RESULT

def showResult():

    global timerRunning,quizFinished,highScore



    if quizFinished:
        return



    quizFinished=True

    timerRunning=False



    saveScore()



    if score > highScore:

        highScore=score




    if score>=15:

        msg="🎉 Excellent Performance!"

    elif score>=10:

        msg="👏 Great Job!"

    else:

        msg="👍 Keep Practicing!"





    submitButton.config(
        state="disabled"
    )



    questionLabel.config(
        text="🎯 Quiz Completed 🎯"
    )



    resultLabel.config(
        text=f"""
{userName}

Score : {score}/{maxQuestions}

Best Score : {highScore}

{msg}
""",
        fg="blue"
    )





# HISTORY

def viewHistory():

    win=Toplevel(root)

    win.title("Quiz History")

    win.geometry("800x400")



    table=Frame(win)

    table.pack(pady=20)



    headings=[
        "Name",
        "Score",
        "Level",
        "Date",
        "Time"
    ]



    for i,h in enumerate(headings):

        Label(
            table,
            text=h,
            width=15,
            bg="#4CAF50",
            fg="white",
            font=("Arial",12,"bold")
        ).grid(row=0,column=i)





    data=cursor.execute(
        "SELECT * FROM history"
    )



    row=1



    for item in data:


        for col,value in enumerate(item):

            Label(
                table,
                text=value,
                width=15
            ).grid(row=row,column=col)


        row+=1





# RESTART

def restartQuiz():

    global score,total,questionNumber,timeLeft,timerRunning,quizFinished



    score=0

    total=0

    questionNumber=0

    timeLeft=300


    timerRunning=False

    quizFinished=False



    name.set("")



    nameBox.config(state="normal")

    startButton.config(state="normal")

    levelBox.config(state="normal")

    submitButton.config(state="normal")



    scoreLabel.config(
        text="Score : 0/0"
    )



    timerLabel.config(
        text="Time Left : 5:00"
    )



    questionLabel.config(
        text="Press Start Quiz"
    )



    resultLabel.config(
        text=""
    )
    # ---------- UI ----------


Label(
    root,
    text="🧮 Welcome To Math Quiz",
    font=("Arial",28,"bold"),
    bg="#4CAF50",
    fg="white",
    pady=15
).pack(fill="x")



frame = Frame(root,bg="#eef2f3")
frame.pack(pady=15)



Label(
    frame,
    text="Name:",
    font=("Arial",15),
    bg="#eef2f3"
).grid(row=0,column=0)



nameBox = Entry(
    frame,
    textvariable=name,
    font=("Arial",15)
)

nameBox.grid(row=0,column=1)




level.set("Easy")


levelBox = ttk.Combobox(
    frame,
    textvariable=level,
    values=["Easy","Medium","Hard"]
)

levelBox.grid(row=1,column=1,pady=10)




startButton = Button(
    root,
    text="🚀 Start Quiz",
    bg="#007bff",
    fg="white",
    font=("Arial",15,"bold"),
    command=startQuiz
)

startButton.pack()




scoreLabel = Label(
    root,
    text="Score : 0/0",
    font=("Arial",18),
    bg="#eef2f3"
)

scoreLabel.pack()



timerLabel = Label(
    root,
    text="Time Left : 5:00",
    font=("Arial",18),
    fg="red",
    bg="#eef2f3"
)

timerLabel.pack()




questionLabel = Label(
    root,
    text="Press Start Quiz",
    font=("Arial",25,"bold"),
    bg="white",
    width=25,
    height=3
)

questionLabel.pack(pady=10)





ansFrame = Frame(root,bg="#eef2f3")

ansFrame.pack()




givenAnswer = StringVar()



Entry(
    ansFrame,
    textvariable=givenAnswer,
    font=("Arial",18),
    width=12
).grid(row=0,column=0)




submitButton = Button(
    ansFrame,
    text="Submit",
    bg="#28a745",
    fg="white",
    font=("Arial",14,"bold"),
    command=checkAnswer
)

submitButton.grid(row=0,column=1)





resultLabel = Label(
    root,
    text="",
    font=("Arial",16,"bold"),
    bg="#eef2f3"
)

resultLabel.pack(pady=10)





Button(
    root,
    text="📊 View History",
    bg="#6f42c1",
    fg="white",
    font=("Arial",14),
    command=viewHistory
).pack()




Button(
    root,
    text="Restart Quiz",
    bg="#dc3545",
    fg="white",
    font=("Arial",14),
    command=restartQuiz
).pack(pady=5)

root.mainloop()