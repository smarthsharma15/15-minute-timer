##what if i dont give them the entry points:
import datetime
import tkinter as tk
import csv

#This will go in a for loop and in the beginin the time will countdown to 15mins i.e 900 seconds

date = datetime.date.today()

time = datetime.datetime.now()
now = time.strftime("%HH:%MM:%SS")

############

main = tk.Tk()
main.geometry("600x400")
entry = tk.Entry()


date_var=tk.StringVar()
time_var=tk.StringVar()
activity_var=tk.StringVar()

def submit():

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

    data = [[date,time,activity]]

    with open('productive.csv','w', newline='') as new_file:
            csv_writer = csv.writer(new_file, delimiter= '-' )
            fieldnames = ['date', 'time', 'activity']
            writer = csv.DictWriter(new_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerow(data)



date_label = tk.Label(main, text = 'Date', font=('calibre',10, 'bold'))
 

date_entry = tk.Label(main, text = date, font = ('calibre',10,'bold'))
 
time_label = tk.Label(main, text = 'Time', font = ('calibre',10,'bold'))
 
time_entry= tk.Label(main, text = now, font = ('calibre',10,'bold'))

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