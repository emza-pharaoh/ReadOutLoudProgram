# --- Import required libraries ---
import tkinter as tk                 # For GUI window (widget)
import pyperclip                     # To access the clipboard (copied text)
import keyboard                      # To detect key presses like Ctrl+C
import pyttsx3                       # For Text-To-Speech
import threading                     # To run the popup and main loop at the same time
import time                          # For delays


#Start the text-to-speech engine
engine = pyttsx3.init()

#this function will Read The Text Aloud
def speak_text(text):
    engine.say(text)  #prepare the text to be spoken
    engine.runAndWait() #Actually Say It


#popup option Window Function
def show_widget(text):
    #when yes is clicked run this function
    def on_yes():
        speak_text(text) 
        root.destroy()  #close popup menu

    def on_no():
        root.destroy()

    #Popup Window
    root = tk.Tk()
    root.title("Read Aloud?")
    root.geometry("300x100")
    root.attributes('-topmost', True) #keep it on top of other windows

    #Frame to hold Buttons
    button_frame = tk.Frame(root)
    button_frame.pack()

    #yes btn
    yes_button = tk.Button(button_frame, text="Yes", command=on_yes)
    yes_button.pack(side="left", padx=10)

    #No btn
    no_button = tk.Button(button_frame, text="No", command=on_no)
    no_button.pack(side="right", padx=10)

    #start gui loop
    root.mainloop()


def clipboard_listener():
    last_text = "" #To avoid repeating the same text
    while True:
         #check if Ctrl+C is pressed
        if keyboard.is_pressed("ctrl") and keyboard.is_pressed('c'):
            time.sleep(0.3)
            text = pyperclip.paste() #get the copied text

            if text and text != last_text: #only if new text
                last_text = text

                #run the popup in a new thread so it doesnt block
                threading.Thread(target = show_widget, args=(text,)).start()

        
        #Exit Condition
        if keyboard.is_pressed("ctrl") and keyboard.is_pressed("shift"):
            print("Exiting...")
            break

        time.sleep(0.1) #check every 100ms


#Main Program Starts Here

if __name__ == "__main__":
    print("Text-To-Speech is running!")
    clipboard_listener() #start lsitening for copy events

    