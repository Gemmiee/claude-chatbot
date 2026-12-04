import customtkinter as ctk
import anthropic
import threading


ctk.set_appearance_mode("light")                                          # "dark", "light" or "system"
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("Claude Chatbot")
app.geometry("500x700")
app.configure(fg_color="#AFDDA4")


client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
SYSTEM = "You are a friendly assistant. Keep your answers short."
messages = []                                                             # keep the message logs



# ------------------ functions ------------------

def add_bubble(text, who):
    if who == "user":                                                     # my messages
        you_lbl = ctk.CTkLabel(chat_frame, text="You",
                             font=("Arial", 12),
                             text_color="#438035",
                             justify="left")
        you_lbl.pack(anchor="e", padx=5, pady=1)
        
        bubble = ctk.CTkLabel(chat_frame, text=text,
                              font=("Arial", 15),
                              text_color="#FFFFFF",
                              fg_color="#4B8B3D",
                              corner_radius=16,
                              wraplength=280,                             # long messages break into lines
                              justify="left")
        bubble.pack(anchor="e", padx=5, pady=8)                           # anchor="e" for east, message sticks to the right

    else:                                                                 # bot's messages

        bot_lbl = ctk.CTkLabel(chat_frame, text="Bot",
                             font=("Arial", 12),
                             text_color="#438035",
                             justify="left")
        bot_lbl.pack(anchor="w", padx=5, pady=1)
    
        bubble = ctk.CTkLabel(chat_frame, text=text,
                              font=("Arial", 15),
                              text_color="#0F3804",
                              fg_color="#AFDDA4",
                              corner_radius=16,
                              wraplength=280,
                              justify="left")
        bubble.pack(anchor="w", padx=5, pady=8)                           # anchor="w" for west, message stick to the left

    scroll_down()
    return bubble                                                         # so stream() can keep writing into it



def scroll_down():
    app.update_idletasks()                                                # show the bubble now. This is to prevent the scrollbar from going to the bottom first
    chat_frame._parent_canvas.yview_moveto(1.0)                           # then scroll to the bottom (canvas aka _parent_canvas is what holds the chat frame, thats why we use this in order to scroll)


def add_to_bubble(bubble, text):
    old = bubble.cget("text")
    if old == "...":                                                      # first piece replaces the "typing" dots
        old = ""
    bubble.configure(text=old + text)
    scroll_down()



def send():
    question = entry.get()
    if not question.strip():                                              # empty messages make the API error out
        return
    entry.delete(0, "end")
    add_bubble(question, "user")
    messages.append({"role": "user", "content": question})

    bubble = add_bubble("...", "bot")                                           # empty bot bubble that stream() fills in
    btn_send.configure(state="disabled", text="...")                            # disable the send button
    btn_clear.configure(state="disabled")                                       # disable the clear button
    
    threading.Thread(target=stream, args=(bubble,), daemon=True).start()        # second thread to prevent the window from freezing



def stream(bubble):
    # THIS IS THE SECOND THREAD
    # we touch widgets using app.after, and not inside the second thread

    try:
        with client.messages.stream(model=MODEL, max_tokens=1024, system=SYSTEM, messages=messages) as s:
            for text in s.text_stream:                                      # each piece of the answer as soon as it arrives
                app.after(0, add_to_bubble, bubble, text)
            answer = s.get_final_text()                                     # the whole answer for the message logs
        messages.append({"role": "assistant", "content": answer})
    
    except anthropic.APIError as e:
        messages.pop()                                                      # remove the last message from the logs as it didnt go through
        error = f"Error: {e}"
        app.after(0, lambda: bubble.configure(text=error))

    except TypeError:                                                       # when no api key is set
        messages.pop()
        error = "No API key found. Set ANTHROPIC_API_KEY and restart the app."
        app.after(0, lambda: bubble.configure(text=error))

    app.after(0, finish)



def finish():
    btn_send.configure(state="normal", text="Send")                         # enable again the send button
    btn_clear.configure(state="normal")                                     # enable again the clear button
    entry.focus()



def clear():
    messages.clear()                                                      # forget the conversation
    for bubble in chat_frame.winfo_children():                            # delete every bubble in the chat. Winfo means window info and gives us a list of all the widgets inside another widget
        bubble.destroy()




# ------------------ widgets/ UI ------------------

lbl_title = ctk.CTkLabel(app, text="Chatbot",
                         font=("Courier", 24, "bold"),
                         text_color="#0F3804",
                         fg_color="#75B666",
                         corner_radius=10)
lbl_title.pack(pady=(10, 0))

lbl_decor = ctk.CTkLabel(app, text="super duper official (and not fake) Chatbot",
                         font=("Courier", 16,),
                         text_color="#438035")
lbl_decor.pack(pady=5)


chat_frame = ctk.CTkScrollableFrame(app,
                              fg_color="#FFFFFF",
                              corner_radius=12,
                              border_width=3,
                              border_color="#226210",
                              scrollbar_button_color="#75B666",
                              scrollbar_button_hover_color="#4B8B3D",
                              width=440,
                              height=480)
chat_frame.pack(padx=10, pady=5, fill="both", expand=True)


tk_input_frame = ctk.CTkFrame(app, fg_color="#AFDDA4")
tk_input_frame.pack(pady=10)

entry = ctk.CTkEntry(tk_input_frame,
                   placeholder_text="Type a message...",
                   font=("Arial", 15),
                   corner_radius=16,
                   border_color="#4B8B3D",
                   text_color="#0F3804",
                   width=300,
                   height=40)
entry.pack(side="left", padx=5)

btn_send = ctk.CTkButton(tk_input_frame, text="Send",
                         font=("Courier", 16, "bold"),
                         text_color="#F7F8FF",
                         fg_color="#226210",
                         hover_color="#0F3804",
                         corner_radius=16,
                         width=70,
                         height=40,
                         command=send)
btn_send.pack(side="left", padx=5)

btn_clear = ctk.CTkButton(tk_input_frame, text="🧹",
                          font=("Arial", 16),
                          fg_color="#75B666",
                          hover_color="#4B8B3D",
                          corner_radius=16,
                          width=40,
                          height=40,
                          command=clear)
btn_clear.pack(side="left", padx=5)

entry.bind("<Return>", lambda event: btn_send.invoke())              # binding the enter key to the send button
entry.focus()




if __name__ == "__main__":
    app.mainloop()
