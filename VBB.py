from customtkinter import *
from tkinter import *
import pandas as pd
from tkinter import messagebox
from tkPDFViewer import tkPDFViewer as pdf
import webbrowser


def PDFview():
    global n
    if n==1:
        webbrowser.open_new(r"file:///Z:/programs/Projectttt/Excel%20File/UNIT-1-%20THE%20ICE-CREAM%20MAN.pdf") #put 1.pdf
    
def Ansview():
    global n
    if n==1:
        webbrowser.open_new(r'file:///C:/Users/spent/Downloads/CHAPTER%201%20THE%20ICE%20CREAM%20MAN%20SUMMARY.pdf') #put 3.pdf
def Summaryview():
    global n
    if n==1:
        webbrowser.open_new(r'file:///C:/Users/spent/Downloads/CHAPTER%201%20THE%20ICE%20CREAM%20MAN%20SUMMARY.pdf') #put 2.pdf
def AssignView():
    global n
    if n==1:
        webbrowser.open_new(r"Z:\programs\Projectttt\Excel File\KMHS_ONLIE\VirtualBook Mock\Assignment_Sample.docx")  #put Assignment_sample
        
def cheque(q_1,ans):
    
    df=pd.read_excel(r"Z:\programs\Projectttt\Excel File\KMHS_ONLIE\VirtualBook Mock\VirtualBook Mock\UNIT-6 ROBINSON DISCOVERED FOOTPRINTS-exercise.xlsx",sheet_name="Sheet.MCQ's")
    df.set_index("q_1",inplace=True)
    k = 0
    c = df.loc[q_1,'Answer'] == ans
    if c:
        return True
    else:
        return False

def unit_window(n):
    global root1
    global temp_l,temp_l1,temp_l2,temp_l3,temp_l4,temp_l5
    
    root1.iconify()
    def modi():
        global b1
        if b1.get()=='light':
            b_mode.toggle()
    def changemode():
        if b_mode.get()=='light':
            set_appearance_mode('light')
        else:
            set_appearance_mode('dark')

    root3=CTkToplevel()
    root3.state('zoomed')
    root3.minsize(800,800)
    if n==6:
        title=CTkLabel(master=root3,text='Robinson Crusoe finds Footprints',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Shipwreck:',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
        temp_l = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
        CTkLabel(master=Meanings_frame,text='Suspense:',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
        temp_l1 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
        temp_l2=CTkLabel(master=Meanings_frame,text='Savages: ',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
        temp_l2 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
        temp_l3=CTkLabel(master=Meanings_frame,text='Castaways: ',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
        temp_l3 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
        temp_l4=CTkLabel(master=Meanings_frame,text='Fervently: ',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
        temp_l4 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
        temp_l5=CTkLabel(master=Meanings_frame,text='Tranquility:',font=('BDOGrotesk-Medium',18)).pack(anchor=W)
        temp_l5 = CTkEntry(Meanings_frame,width=200).pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        global MCQ_frame
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        l = []
        CTkLabel(master=MCQ_frame,text="What was the reason for Robinson Crusoe's long stay in a cave near the seashore\nA) He loved the tranquility of the cave. B) He was hiding from someone. C) His ship was ruined by the sea. D) He was exploring the island.",font=('BDOGrotesk-Medium',18)).pack()
        temp_l=CTkEntry(MCQ_frame,width=200)
        temp_l.pack()
        CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe discover on the sand that surprised him?\nA) A big shell B) A message in a bottle C) A mysterious footprint D) A buried treasure",font=('BDOGrotesk-Medium',18)).pack()
        temp_l1=CTkEntry(MCQ_frame,width=200)
        temp_l1.pack()
        CTkLabel(master=MCQ_frame,text="How did Robinson Crusoe react when he saw the footprint?\nA) He was happy to find another person on the island. B) He ignored it and continued with his daily activities. C) He ran around desperately looking for the person who left the footprint. D) He decided to cover it up and forget about it.",font=('BDOGrotesk-Medium',18)).pack()
        temp_l2 = CTkEntry(MCQ_frame,width=200)
        temp_l2.pack()
        CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe fear might be chasing him as he ran towards his cave?\nA) Wild animals B) Trees and bushes C) Ghosts D) Other castaways",font=('BDOGrotesk-Medium',18)).pack()
        temp_l3=CTkEntry(MCQ_frame,width=200)
        temp_l3.pack()
        CTkLabel(master=MCQ_frame,text="Why did Robinson Crusoe fervently pray and stay inside his cave at night?\nA) He was afraid of being caught by savages. B) He wanted to hide from the mysterious person who left the footprint. C) He needed time to think and solve the mystery of the footprint. D) He was planning to escape the island.",font=('BDOGrotesk-Medium',18)).pack()
        temp_l4 = CTkEntry(MCQ_frame,width=200)
        temp_l4.pack()
        CTkLabel(master=MCQ_frame,text="What did Robinson Crusoe find upon reaching the shore to investigate the footprint?\nA) Another footprint, confirming someone else's presence. B) His own footprint, realizing he had been mistaken. C) A message in a bottle. D) A boat that could take him back home.",font=('BDOGrotesk-Medium',18)).pack()
        temp_l5 = CTkEntry(MCQ_frame,width=200)
        temp_l5.pack()
        
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT',command=submit1)
        Meanings_Sub.pack()
        
        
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
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
        

    if n==2:
        title=CTkLabel(master=root3,text='Wonderful Waste',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
    if n==3:
        title=CTkLabel(master=root3,text='Teamwork',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
                #title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
    if n==4:
        title=CTkLabel(master=root3,text='Flying Together',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
           # title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
    if n==5:
        title=CTkLabel(master=root3,text='My Shadow',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
          #  title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
    if n==1:
        title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
          #  title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
    if n==7:
        title=CTkLabel(master=root3,text='Topsy Turvy Land',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
           # title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
    if n==8:
        title=CTkLabel(master=root3,text="Nobody's Friend",font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
            #title=CTkLabel(master=root3,text='Ice Cream Man',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)
    if n==9:
        title=CTkLabel(master=root3,text='Sing a Song of people',font=('BDOGrotesk-DemiBold',32)).pack(side='top',pady=20)
        frame3=CTkFrame(master=root3,fg_color='transparent')
        frame3.pack(side='top')
        pdf_b=CTkButton(master=frame3,text='Lesson PDF',command=PDFview)
        pdf_b.pack(side='left',padx=20)
        ans_b=CTkButton(master=frame3,text='Q/A Notes',command=Ansview)
        ans_b.pack(side='left',padx=20)
        summary_b=CTkButton(master=frame3,text='Summary',command=Summaryview)
        summary_b.pack(side='left',padx=20)
        assign_b=CTkButton(master=frame3,text='Download Assignment',command=AssignView)
        assign_b.pack(side='left',padx=20)
        frame_subtopics=CTkScrollableFrame(master=root3,fg_color='transparent')
        frame_subtopics.pack(side='top',expand=True,fill=BOTH)
                                
        frame_Rhyming=CTkFrame(master=frame_subtopics)
        frame_Rhyming.pack(side='top',fill=X,pady=10)
        
        Meanings_l=CTkLabel(master=frame_Rhyming,text='Word Meanings',font=('BDOGrotesk-Medium',24))
        Meanings_l.pack(side='left')
        Meanings_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        Meanings_frame.pack(pady=10,fill=X)

        temp_l=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=Meanings_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=Meanings_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=Meanings_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_MCQ=CTkFrame(master=frame_subtopics)
        frame_MCQ.pack(side='top',fill=X,pady=10)
        MCQ_l=CTkLabel(master=frame_MCQ,text='MCQ',font=('BDOGrotesk-Medium',24))
        MCQ_l.pack(side='left')
        MCQ_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        MCQ_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=MCQ_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=MCQ_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=MCQ_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        
        frame_FillinBlank=CTkFrame(master=frame_subtopics)
        frame_FillinBlank.pack(side='top',fill=X,pady=10)
        FillinBlank_l=CTkLabel(master=frame_FillinBlank,text='Fill in the blanks',font=('BDOGrotesk-Medium',24))
        FillinBlank_l.pack(side='left')
        FillinBlank_frame=CTkScrollableFrame(master=frame_subtopics,fg_color='transparent')
        FillinBlank_frame.pack(pady=10,fill=X)
        
        temp_l=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l.pack(anchor=W)
        
        temp_l1=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l1=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l1.pack(anchor=W) 
        
        temp_l2=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l2=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l2.pack(anchor=W)
        
        temp_l3=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l3=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l3.pack(anchor=W)
        
        temp_l4=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l4=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l4.pack(anchor=W)
        
        temp_l5=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l5=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l5.pack(anchor=W)
        
        temp_l6=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l6=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l6.pack(anchor=W)
        
        temp_l7=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l7=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l7.pack(anchor=W)
        
        temp_l8=CTkLabel(master=FillinBlank_frame,text='Questions',font=('BDOGrotesk-Light',18)).pack(anchor=W)
        entry_temp_l8=CTkEntry(master=FillinBlank_frame,width=200)
        entry_temp_l8.pack(anchor=W)
        
        Meanings_Sub=CTkButton(master=FillinBlank_frame,text='SUBMIT')
        Meanings_Sub.pack()
        
        frame_mode=CTkFrame(master=root3)
        frame_mode.pack(side='bottom',fill=X)
        b_mode=CTkSwitch(master=frame_mode,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
        modi()
        b_mode.pack(side='right',padx=10)


    def on_closing():
     root3.destroy()
     root3.quit()

    
        
global n
n=1
  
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
    global root1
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
    

    o_ut6=CTkButton(master=frame_uts,text='6. Robinson Crusoe discovers a Footprints',font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    o_ut6=CTkButton(master=frame_uts,text='7. Topsy Turvy Land',font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    o_ut6=CTkButton(master=frame_uts,text="8. Nobody's Friend",font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    o_ut6=CTkButton(master=frame_uts,text='9. Sing a Song of People',font=('BDOGrotesk-Medium',16),height=50,command=ut6_fun)
    o_ut6.pack(pady=20,fill=X)
    
    frame1_2=CTkFrame(master=root1,height=30,fg_color='transparent')
    frame1_2.pack(side='right')
    global b1
    b1=CTkSwitch(master=frame1_2,text='light mode',font=('BDOGrotesk-Light',12),onvalue='light',offvalue='dark',command=changemode)
    modi()
    b1.pack(padx=10)
    
    def on_closing1():
        root1.destroy()
        root1.quit()
        on_closing()
    root1.protocol("WM_DELETE_WINDOW", on_closing1)


def check(username,password):
    df=pd.read_csv('Z:\programs\Projectttt\ENG_TOOLS\Student_Data.csv')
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
    root.after(5000,lambda: l_unsuccessful.destroy())
'''
def des(c):
    global boto
    if c:
        l_success = CTkLabel(root,text = "Login Succesful")
        l_success.pack()
        continue_()
        boto.configure(state = 'disabled')
    else:
        try:
            l_unsucessful=CTkLabel(master=root,text="Invalid login.Please try again.")
            l_unsucessful.pack(side='left',padx=10)
        except KeyError:
            l_unsucessful.destroy()
            l_unsucessful=CTkLabel(master=root,text="Invalid login.Please try again.")
            l_unsucessful.pack(side='left',padx=10)

'''
def submit1():
    global temp_l,temp_l1,temp_l2,temp_l3,temp_l4,temp_l5
    global MCQ_frame    
    
    l=[]
    ans0 = temp_l.get()
    ans1 = temp_l1.get()
    ans2 = temp_l2.get()
    ans3 = temp_l3.get()
    ans4 = temp_l4.get()
    ans5 = temp_l5.get()
    l.append(ans0)
    l.append(ans1)
    l.append(ans2)
    l.append(ans3)
    l.append(ans4)
    l.append(ans5)
    df = pd.read_excel(r"Z:\programs\Projectttt\Excel File\KMHS_ONLIE\VirtualBook Mock\VirtualBook Mock\UNIT-6 ROBINSON DISCOVERED FOOTPRINTS-exercise.xlsx",sheet_name="Sheet.MCQ's")
    n=0
    for i in range(len(l)):
        q = df.loc[i,"Question"]
        m = cheque(q,l[i])
        if m:
            n+=1
    resi = CTkLabel(master= MCQ_frame,text="You answered %d questions correctly"%n)
    resi.pack()

def submit():
    username=login.get()
    password=pass_.get()
    check(username,password)

root=CTk()
set_appearance_mode("dark")                                               
set_default_color_theme("green")       
root.geometry('500x600')
root.title('VirtualBook [STUDENT EDITION]')

#f=0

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
boto1=CTkButton(master=frame2,text='*_*',command=continue_)
#boto1.pack()

'''
# Make a button 'Guide' and once that is pressed, I want it to show the rules of the username and password. 

boto=Button(root,text='SUBMIT',command=submit,padx=50)
boto.grid(row=5,column=1,columnspan=2)
'''
def on_closing():
    root.destroy()
    root.quit()

root.mainloop()