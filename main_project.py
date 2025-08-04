import google.generativeai as genai
import tkinter as tk
from tkinter import scrolledtext
from tkinter import ttk
from PIL import Image, ImageTk

# Configure API Key (Store securely in production)
api_key = "AIzaSyB33QTkPpCLlYqj1-mKTU9tXWrkAuUDDQ0"
genai.configure(api_key=api_key)

# Define the model
MODEL_NAME = "gemini-1.5-flash"
model = genai.GenerativeModel(MODEL_NAME)

# Function to generate resume
def generate_resume():
    job_description = job_desc_entry.get("1.0", tk.END).strip()
    position = position_entry.get().strip()
    experience = experience_entry.get().strip()
    previous_resume = prev_resume_entry.get("1.0", tk.END).strip()
    
    # Ensure mandatory fields are filled
    if not job_description or not position or not experience:
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "Please fill in all required fields (Job Description, Position, Experience).")
        return

    # Generate prompt with or without previous resume
    if previous_resume:
        prompt = f"""
        I want to apply in a company with the following job description: {job_description} 
        for the position of {position}. Create a strong yet simple resume using the format and 
        information of my previous resume which is: {previous_resume}. 
        The new resume should pass the ATS test with a good score, and I have {experience} years of experience.
        """
    else:
        prompt = f"""
        I want to apply in a company with the following job description: {job_description} 
        for the position of {position}. Create a strong yet simple resume from scratch. 
        The new resume should pass the ATS test with a good score, and I have {experience} years of experience.
        """

    # Generate content from the model
    response = model.generate_content(prompt)
    with open('A.txt',"w") as F:
        F.write(str(response.text))        

    # Display response
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, response.text)

# Function to toggle fullscreen
def toggle_fullscreen():
    global is_fullscreen
    is_fullscreen = not is_fullscreen
    root.attributes('-fullscreen', is_fullscreen)

# Function to minimize window
def minimize_window():
    root.attributes('-fullscreen', False)
    root.iconify()

# Function to exit app
def exit_app():
    root.destroy()

# Function to restore normal size
def restore_window():
    root.attributes('-fullscreen', False)
    root.geometry("1000x600")

# Create GUI window
root = tk.Tk()
root.title("AI Resume Generator")
root.geometry("1000x600")
root.configure(bg="#f0f0f0")

is_fullscreen = True
root.attributes('-fullscreen', is_fullscreen)

# Load background image
bg_image = Image.open("pngtree-vector-app-poster-background-picture-image_1652952.jpg")
bg_image = bg_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

canvas = tk.Canvas(root, width=root.winfo_screenwidth(), height=root.winfo_screenheight())
canvas.pack(fill=tk.BOTH, expand=True)
canvas.create_image(0, 0, image=bg_photo, anchor=tk.NW)

# Frame for content
frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20, relief=tk.RIDGE, borderwidth=5)
frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# Labels and Entry fields
tk.Label(frame, text="Job Description:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="e", padx=10, pady=5)
job_desc_entry = scrolledtext.ScrolledText(frame, height=5, width=50)
job_desc_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame, text="Position:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=1, column=0, sticky="e", padx=10, pady=5)
position_entry = tk.Entry(frame, width=50)
position_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame, text="Years of Experience:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky="e", padx=10, pady=5)
experience_entry = tk.Entry(frame, width=50)
experience_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(frame, text="Previous Resume (Text Format)(Optional):", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=3, column=0, sticky="e", padx=10, pady=5)
prev_resume_entry = scrolledtext.ScrolledText(frame, height=5, width=50)
prev_resume_entry.grid(row=3, column=1, padx=10, pady=5)

# Generate button
generate_button = tk.Button(frame, text="Generate Resume", command=generate_resume, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", padx=10, pady=5, relief=tk.RAISED)
generate_button.grid(row=4, column=1, pady=15)

# Output area
tk.Label(frame, text="Generated Resume:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=5, column=0, sticky="e", padx=10, pady=5)
result_text = scrolledtext.ScrolledText(frame, height=10, width=50)
result_text.grid(row=5, column=1, padx=10, pady=10)

# Control buttons in the top-right corner
btn_frame = tk.Frame(root, bg="#ffffff")
btn_frame.place(relx=0.98, rely=0.02, anchor="ne")  # Adjusted position

minimize_btn = tk.Button(btn_frame, text="⏬", command=minimize_window, font=("Arial", 10, "bold"), bg="#FFD700", width=3)
minimize_btn.pack(side=tk.RIGHT, padx=5)

restore_btn = tk.Button(btn_frame, text="🔄", command=restore_window, font=("Arial", 10, "bold"), bg="#87CEEB", width=3)
restore_btn.pack(side=tk.RIGHT, padx=5)

close_btn = tk.Button(btn_frame, text="❌", command=exit_app, font=("Arial", 10, "bold"), bg="#FF6347", width=3)
close_btn.pack(side=tk.RIGHT, padx=5)

# Run application
root.mainloop()

