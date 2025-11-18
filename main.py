##Remeber even after showing all of this there has to be a 15 minute timer in the background
## right now i need to understand 2 things 1. How to make a column where i can input the exact time of the record, 2. Then how can i make a coulm with the exact time of the record , 3. how do i make it run every 15 mins when the laptop is open , 4 how do i store all that in a csv file
##Starting at problem 1 , now we need to make a column that provides us exact time of the record automatically whenever the program is initialized
### I think how this problem will be tackled is
    #### 1. writing the code to find the exact time , using get() funtion to get the exact time and then storing it in a variable and then display the variable inside of the box



import datetime
import tkinter as tk
import csv
#This will go in a for loop and in the beginin the time will countdown to 15mins i.e 900 seconds

date_og = datetime.date.today()

time_og = datetime.datetime.now()
now_og = time_og.strftime("%HH:%MM:%SS")

############

main = tk.Tk()
main.geometry("600x400")
entry = tk.Entry()


date_var=tk.StringVar()
time_var=tk.StringVar()
activity_var=tk.StringVar()

def submit():

    global date
    global time
    global activity

    date=date_var.get()
    time=time_var.get()
    activity=activity_var.get()
#### Now since the arrival of datetime , the stringvar() seems pointless for date_var and time_var, because the section where entry will be made has to be deleted (cause why would it be required i wont do any entries rather they will done automatically) and will be replaced by something else
##### I think the answer is only to create a second label for all that .    
    print(date)
    print(time)
    print(activity)
 
    date_var.set("")
    time_var.set("")
    activity_var.set("")

    straightlist = {
    1: [['Date', date], ['Time', time], ['Activity', activity]],
    2: [['Date', 'X'], ['Time', 'X'], ['Activity', 'X']]
    }

    data = [[date,time,activity]]

    x = [{'Rank':key, "Hands":value} for key, value in straightlist.items()]

    with open('productive.csv','w', newline='') as new_file:
            writer = csv.DictWriter(new_file, fieldnames=["Rank", "Hands"],extrasaction='ignore', delimiter = ';')
            writer.writeheader()
            writer.writerow(straightlist)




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

##Watch this : https://www.youtube.com/watch?v=q5uM4VKywbA&t=447s And this :https://www.geeksforgeeks.org/python/writing-csv-files-in-python/