from customtkinter import *
from tkinter import *
import pandas as pd
from tkinter import messagebox
from tkPDFViewer import tkPDFViewer as pdf
import webbrowser
import time

def PDFview():
    global n
    if n==1:
        webbrowser.open_new(r"D:\English APP\Unit 1\UNIT-1- THE ICE-CREAM MAN.pdf")
    elif n == 6: 
        webbrowser.open_new(r"D:\English APP\Unit 6\UNIT-6 ROBINSON CRUSOE DISCOVERED FOOTPRINTS-LESSON.pdf")

def Ansview():
    global n
    if n==1:
        webbrowser.open_new(r"D:\English APP\Unit 1\UNIT-1-ICE-CREAM MAN-QUESTOINS AND ANSWERS.pdf")
    elif n == 6: 
        webbrowser.open_new(r"D:\English APP\Unit 6\UNIT-6-ROBINSON DISCOVERED A FOOTPRINTS-Q&A.docx")

def Summaryview():
    global n
    if n==1:
        webbrowser.open_new(r"D:\English APP\Unit 1\UNIT-1-ICE-CREAM MAN-SUMMARY.pdf")
    elif n == 6: 
        webbrowser.open_new(r"D:\English APP\Unit 6\UNIT-6-Robinson Crusoe Discovers a footprint-summary.docx")
        
def AssignView():
    global n
    if n==1:
        webbrowser.open_new(r'C:\Users\preet\Documents\Meanings.pdf')

def unit_window(n):
    def modi():
        if b0.get()=='light':
            b_mode.toggle()
    def changemode():
        if b_mode.get()=='light':
            set_appearance_mode('light')
        else:
            set_appearance_mode('dark')
    
    root3=CTkToplevel()
    root3.state('zoomed')
    root3.minsize(800,800)
    title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
    frame3=CTkFrame(master=root3,fg_color='transparent')
    frame3.pack(side='top')
    def on_closing():
        root3.destroy()
        root3.quit()
    pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
    pdf_b.pack(side='left',padx=20)
    ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
    ans_b.pack(side='left',padx=20)
    summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
    summary_b.pack(side='left',padx=20)
    assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
    assign_b.pack(side='left',padx=20)
    
    global frame_subtopics

    frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
    frame_subtopics.pack(side='top',expand=True,fill=BOTH)
    
    frame_Meanings=CTkFrame(master=frame_subtopics)
    frame_Meanings.pack(side='top',fill=X,pady=10)
    Meanings_l=CTkLabel(master=frame_Meanings,text='Meanings',font=('BDOGrotesk-Medium',24))
    Meanings_l.pack(side='left')
    Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
    Meanings_frame.pack(pady=10,fill=X)

    
    temp_l=CTkLabel(master=Meanings_frame,text='Shipwreck:',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
    temp_l1=CTkLabel(master=Meanings_frame,text='Suspense:',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l1 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
    temp_l2=CTkLabel(master=Meanings_frame,text='Savages: ',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l2 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
    temp_l3=CTkLabel(master=Meanings_frame,text='Castaways: ',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l3 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
    temp_l4=CTkLabel(master=Meanings_frame,text='Fervently: ',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l4 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
    temp_l5=CTkLabel(master=Meanings_frame,text='Tranquility:',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l5 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
    '''
    temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    '''
    
    #CTkLabel(Meanings_frame,text=ques,font=('BDOGrotesk-Medium',18)).pack()
    
    frame_MCQ=CTkFrame(master=frame_subtopics)
    frame_MCQ.pack(side='top',fill=X,pady=10)
    MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
    MCQ_l.pack(side='left')
    MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
    MCQ_frame.pack(pady=10,fill=X)
    
    temp_l=CTkLabel(master=MCQ_frame,text="What was the reason for Robinson Crusoe's long stay in a cave near the seashore",font=('BDOGrotesk-Medium',18)).pack()

    temp_l1=CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe discover on the sand that surprised him?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l2=CTkLabel(master=MCQ_frame,text="How did Robinson Crusoe react when he saw the footprint?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l3=CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe fear might be chasing him as he ran towards his cave?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l4=CTkLabel(master=MCQ_frame,text="Why did Robinson Crusoe fervently pray and stay inside his cave at night?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l5=CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe find upon reaching the shore to investigate the footprint?",font=('BDOGrotesk-Medium',18)).pack()
    '''
    temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    '''

    frame_FillinBlank=CTkFrame(master=frame_subtopics)
    frame_FillinBlank.pack(side='top',fill=X,pady=10)
    FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
    FillinBlank_l.pack(side='left')
    FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
    FillinBlank_frame.pack(pady=10,fill=X)
    
    CTkLabel(master=FillinBlank_frame,text='One day, Robinson Crusoe saw a big ____________ on the sand.',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l_ = CTkEntry(FillinBlank_frame,width=200).pack(anchor=W)
    CTkLabel(master=FillinBlank_frame,text='He ran around, desperately trying to catch a glimpse of that someone who left the ____________ on the island.',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l_ = CTkEntry(FillinBlank_frame,width=200).pack(anchor=W)
    CTkLabel(master=FillinBlank_frame,text="There was only one ____________ on the sand, indicating it was a mans footprint.",font=('BDOGrotesk-Medium',18)).pack(anchor= W)
    temp_l_ = CTkEntry(FillinBlank_frame,width=200).pack(anchor=W)
    CTkLabel(master=FillinBlank_frame,text="Suddenly, he became fearful of somebody's presence and ran towards his cave, feeling as if the trees and bushes were masked as ____________.",font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l_ = CTkEntry(FillinBlank_frame,width=200).pack(anchor=W)
    CTkLabel(master=FillinBlank_frame,text="For many days, he remained inside, thinking about the ____________. Eventually, he gathered courage to investigate it again.",font=('BDOGrotesk-Medium',18)).pack(anchor=W)
    temp_l6 = CTkEntry(FillinBlank_frame,width=200)
    temp_l6.pack(anchor=W)

    ans = temp_l6.get()
    ftb(ans)

    '''
    temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    '''

    frame_mode=CTkFrame(master=root3)
    frame_mode.pack(side='bottom',fill=X)
    b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
    b_mode.pack(side='right',padx=10)
    

def mcq():

    global frame_subtopics
    
    frame_MCQ=CTkFrame(master=frame_subtopics)
    frame_MCQ.pack(side='top',fill=X,pady=10)
    MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
    MCQ_l.pack(side='left')
    MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
    MCQ_frame.pack(pady=10,fill=X)
    
    temp_l=CTkLabel(master=MCQ_frame,text="What was the reason for Robinson Crusoe's long stay in a cave near the seashore",font=('BDOGrotesk-Medium',18)).pack()

    temp_l1=CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe discover on the sand that surprised him?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l2=CTkLabel(master=MCQ_frame,text="How did Robinson Crusoe react when he saw the footprint?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l3=CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe fear might be chasing him as he ran towards his cave?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l4=CTkLabel(master=MCQ_frame,text="Why did Robinson Crusoe fervently pray and stay inside his cave at night?",font=('BDOGrotesk-Medium',18)).pack()
    temp_l5=CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe find upon reaching the shore to investigate the footprint?",font=('BDOGrotesk-Medium',18)).pack()
    '''
    temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Medium',18)).pack()
    '''



def ut1_fun():
    global n 
    n=1
    unit_window(n)
def ut2_fun():
    global n
    n=2
    unit_window(n)
def ut3_fun():
    global n
    n=3
    unit_window(n)
def ut4_fun():
    global n
    n=4
    unit_window(n)
def ut5_fun():
    global n
    n=5
    unit_window(n)
def ut6_fun():
    global n
    n=6
    unit_window(n)

def changemode():
    if b0.get()=='light':
        set_appearance_mode('light')
        f=1
    else:
        set_appearance_mode('dark')

def continue_():
    def modi():
        if b0.get()=='light':
            b1.toggle()
        
    root.withdraw()
    def changemode():
        if b1.get()=='light':
            set_appearance_mode('light')
        else:
            set_appearance_mode('dark')
    username_welcome=login.get()
    login.delete(0,END)
    login.configure(placeholder_text='Reopen the application to login again')
    login.configure(state="disabled")
    pass_.delete(0,END)
    pass_.configure(state="disabled")
    custom_main_pg_name='Hello '+username_welcome+',Welcome to the Home page.'
    root1=CTkToplevel()
    root1.title('VirtualBook Home Page')
    #root1.geometry("800x600")
    root1.state("zoomed")
    t0=CTkLabel(master=root1,text=custom_main_pg_name,font=('BDOGrotesk-DemiBold',20)).pack()
    t1=CTkLabel(master=root1,text='Please choose a chapter to proceed:',font=('BDOGrotesk-DemiBold',18)).pack()
    
    frame_uts=CTkScrollableFrame(master=root1,fg_color='transparent',width=1400,height=700,scrollbar_button_color=('#EBEBEB','#252524'),scrollbar_button_hover_color=('#EBEBEB','#252524'))
    frame_uts.pack()
    
    o_ut1=CTkButton(master=frame_uts,text='1. Ice-cream Man',font=('BDOGrotesk-Medium',16),height=50,command=ut1_fun)
    o_ut1.pack(pady=20,fill=X)
    
    o_ut2=CTkButton(master=frame_uts,text='2. Wonderful Waste!',font=('BDOGrotesk-Medium',16),height=50,command=ut2_fun)
    o_ut2.pack(pady=20,fill=X)
    
    o_ut3=CTkButton(master=frame_uts,text='3. Teamwork',font=('BDOGrotesk-Medium',16),height=50,command=ut3_fun)
    o_ut3.pack(pady=20,fill=X)
    

    o_ut4=CTkButton(master=frame_uts,text='4. Flying Together',font=('BDOGrotesk-Medium',16),height=50,command=ut4_fun)
    o_ut4.pack(pady=20,fill=X)
    

    o_ut5=CTkButton(master=frame_uts,text='5. My Shadow',font=('BDOGrotesk-Medium',16),height=50,command=ut5_fun)
    o_ut5.pack(pady=20,fill=X)
    

    o_ut6=CTkButton(master=frame_uts,text='6. Lesson No 6.',font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    o_ut6=CTkButton(master=frame_uts,text='6. Lesson No 6.',font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    o_ut6=CTkButton(master=frame_uts,text='6. Lesson No 6.',font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    o_ut6=CTkButton(master=frame_uts,text='6. Lesson No 6.',font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    
    frame1_2=CTkFrame(master=root1,height=30,fg_color='transparent')
    frame1_2.pack(side='right')
    b1=CTkSwitch(master=frame1_2,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
    modi()
    b1.pack(padx=10)
    
    def on_closing1():
        root1.destroy()
        root1.quit()
        on_closing()
    root1.protocol("WM_DELETE_WINDOW", on_closing1)


def check(username,password):
    df=pd.read_csv('D:\English APP\Student_Data.csv')
    df.set_index("Username",inplace=True)
    try:
        c = df.loc[username,'Password'] == password
        if c:
            l_success=CTkLabel(master=root,text='Login Sucessful.')
            l_success.pack(side='left',padx=10)
            continue_()
            boto.configure(state='disabled')
        else:
            des()
    except KeyError:
        des()

def des():
    global f
    l_unsuccessful=CTkLabel(root, text = 'Invalid Login.Please Try Again.')
    l_unsuccessful.pack(side='left',padx=10)
    root.after(5000, lambda: l_unsuccessful.destroy())

def submit():
    username=login.get()
    password=pass_.get()
    check(username,password)

def ftb(ans):
    df = pd.read_csv('D:\English APP\Student_Data.csv',parse_dates=['Question'])
    asn = df.loc[n,'Question']
    if ans == asn:
        return True
    else:
        return False

root=CTk()
set_appearance_mode("dark")
set_default_color_theme("green")
root.geometry('500x600')
root.title('VirtualBook [STUDENT EDITION]')

f=0

frame=CTkFrame(master=root)

heading= CTkLabel(master=root,text="Welcome to VirtualBook",font=('BDOGrotesk-Black',36))
heading.pack(pady=10)
frame.pack(padx=40,pady=(10,40),fill=BOTH,expand=True)
                                 
frame1=CTkFrame(master=root,height=30,fg_color='transparent')
frame1.pack(side='right')
frame2=CTkFrame(master=frame,height=20,fg_color='transparent')
frame2.pack(pady=5)

t0=CTkLabel(master=frame2,text='Please Login to continue:',font=('BDOGrotesk-DemiBold',19)).pack(pady=10)
b0=CTkSwitch(master=frame1,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
b0.pack(padx=10)


login_label=CTkLabel(master=frame2,text="Username:",).pack(pady=(50,0))
login=CTkEntry(master=frame2,width=250)
login.pack()

pass_label=CTkLabel(master=frame2,text="Password:").pack(pady=(50,0))
pass_=CTkEntry(master=frame2,width=250,show='*')
pass_.pack()

boto=CTkButton(master=frame2,text='SUBMIT',command=submit)
boto.pack(pady=(100,20))
#boto1=CTkButton(master=frame2,text='**',command=continue_)
#boto1.pack()
frame2.bind('<Return>',pass_label)
frame2.bind('<Return>',submit)

def on_closing():
    root.destroy()
    root.quit()

root.mainloop()