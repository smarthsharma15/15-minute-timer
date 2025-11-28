## Potential Problem , So interstly the loop once it starts the iterations are only capturing the time of when the loop was started , adn the time has no chahge, meaning if i started the loop at 12:00 , the loop is captureing only 12:00 for every iteration no matter if its done 15 mins after , 30 or 60 .
### i Also need to find out that is the loop stuck at the time of after when the submit button is pressed or before 

import datetime
import tkinter as tk
import csv
import time
import pygame
#This will go in a for loop and in the beginin the time will countdown to 15mins i.e 900 seconds

seconds = int(5)

date_og = datetime.date.today()

time_og = datetime.datetime.now()
now_og = time_og.strftime("%H:%M:%S")


for x in range(0,96):##works , here now just change the range from (0 , 3) to (0 , 96) or we can just give it a very big range that just keeps on going till the end of the year
    time.sleep(900)

    pygame.mixer.init()

    main = tk.Tk()
    main.geometry("600x400")
    entry = tk.Entry()

    pygame.mixer.music.load("audio.mp3")
    pygame.mixer.music.play(loops=0)

    date_var=tk.StringVar()
    time_var=tk.StringVar()
    activity_var=tk.StringVar()

    def submit():

        global date
        global time_str
        global activity

        date=date_var.get()
        time_str=time_var.get()
        activity=activity_var.get()
    #### Now since the arrival of datetime , the stringvar() seems pointless for date_var and time_var, because the section where entry will be made has to be deleted (cause why would it be required i wont do any entries rather they will done automatically) and will be replaced by something else
    ##### I think the answer is only to create a second label for all that .    
        print(date_og)
        print(now_og)
        print(activity)
    
        date_var.set("")
        time_var.set("")
        activity_var.set("")

        ##since file.write() takes a single parameter, a string. You have to join your values and then write to the file

        with open ("productive.csv",'+a') as f:
            f.write("{}, {}, {}\n".format(date_og, now_og, activity))
        
        main.destroy()

    date_label = tk.Label(main, text = 'Date', font=('calibre',10, 'bold'))
    

    date_entry = tk.Label(main, text = date_og, font = ('calibre',10,'bold'))
    
    time_label = tk.Label(main, text = 'Time', font = ('calibre',10,'bold'))
    
    time_entry= tk.Label(main, text = now_og, font = ('calibre',10,'bold'))

    activity_label = tk.Label(main,text='Activity',font=('calibre',10,'bold'))
    activity_entry = tk.Entry(main, textvariable = activity_var, font = ('calibre',10,'normal'))

    sub_btn=tk.Button(main,text = 'Submit', command = submit)

    date_label.grid(row=0,column=0)
    date_entry.grid(row=0,column=1)
    time_label.grid(row=1,column=0)
    time_entry.grid(row=1,column=1)
    activity_label.grid(row=2,column=0)
    activity_entry.grid(row=2,column=1)
    sub_btn.grid(row=3,column=1)

    main.mainloop()

print("Finish")

##Watch this : https://www.youtube.com/watch?v=q5uM4VKywbA&t=447s And this :https://www.geeksforgeeks.org/python/writing-csv-files-in-python/
