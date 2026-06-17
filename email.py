import tkinter as tk

#creates the main window
root = tk.Tk()
root.title("Email Analyzer")
root.configure(background="white") #sets the bg to white
root.geometry("300x190") #sets the size

#when its confirmed
def confirm():
    email= emailvar.get() #sets email to the input of the entry widget (the variable for the widget is emailvar)

    if email.count('@') > 1: #if there are multiple @ symbols
            label1.config(text='Cannot have multiple @ symbols') #it updates the text 

    elif email[-1] == '@' or email[0] == '@': #if there is an @ at the begining or end of the input
        label1.config(text='Cannot start or end with an @ \n include the full email (e.g., test@gmail.com)') #Cannot end with an @ \n Include the domain (e.g., @gmail.com)'
    
    else: #else (aka if there arent two @s or an @ at the end)
        if '@' in email: #if there is an @ in the email (and its not at the end or multiple)
            label1.config(text='Email analyzed successfully.') #update the text
            parts = str(email).split('@') #splits the email at the @ and sets parts to it
            username = parts[0] #sets username to the first item in the parts list
            domain = parts[1]  #sets domain to the second item in the parts list
            usernamelabel.config(text = 'Username: ' + username) #changes the username label to include the username
            domainlabel.config(text='Domain: ' + domain) #changes the domain label to include the domain

        else: #else, aka if there isn't an @ in the email
            label1.config(text='Input the full email, including the @ symbol.') #changes the text to say so

#the title text
welcome_label = tk.Label(root, text="Email Analyzer", font=("Arial", 16, "bold"), background="white")
welcome_label.pack()

#the label that explains what to do and if the email is entered incorrectly
label1 = tk.Label(root, text = 'Please enter your email adress below.', background='white')
label1.pack(pady=5, padx=5)

#the entry widget
emailvar = tk.StringVar(root)
emaillabel = tk.Entry(root, textvariable=emailvar) 
#emaillabel.insert(0, '') #makes it start balnk
emaillabel.pack(pady=10)

#makes the confirm/analyze button
analyze = tk.Button(root, text="Analyze", command=confirm) #confirm = tk.Button(root, text="Analyze", command=confirm) confirm.pack()
analyze.pack()

#the frame that the username and domain labels go in. i used it just to position them better
answerframe = tk.Frame(root, padx=0, pady=5, bg='white')
answerframe.pack()

#creates the username and domain labels and makes them blank to start off
username = '' 
domain = ''

#the username label
usernamelabel = tk.Label(answerframe, text='Username: ' + username, bg='white')
usernamelabel.pack(pady=10, padx = 10, side = 'left') #, padx = (40, 0)

#the domain label
domainlabel = tk.Label(answerframe, text='Domain: ' + domain, bg='white')
domainlabel.pack(pady=10, padx=10) #, padx = (0, 40)

#runs it
root.mainloop()