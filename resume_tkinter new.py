import google.generativeai as genai
import tkinter as tk
from tkinter import scrolledtext
from tkinter import ttk

# Configure API Key (Store securely in production)
api_key = "AIzaSyDvK1E5NvsGOzt7dtyBAmsJJBLqJlE_gew"
genai.configure(api_key=api_key)

# Define the model
MODEL_NAME = "gemini-1.5-flash"
model = genai.GenerativeModel(MODEL_NAME)

# Function to generate resume
def generate_resume():
    job_description = job_desc_entry.get("1.0", tk.END).strip()
    position = position_entry.get()
    experience = experience_entry.get()
    previous_resume = prev_resume_entry.get("1.0", tk.END).strip()
    
    if not job_description or not position or not experience or not previous_resume:
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "Please fill in all fields.")
        return
    
    prompt = f"""
    I want to apply in a company with the following job description: {job_description} 
    for the position of {position}. Create a strong yet simple resume using the format and 
    information of my previous resume which is: {previous_resume}. 
    The new resume should pass the ATS test with a good score, and I have {experience} years of experience.
    """
    
    response = model.generate_content(prompt)
    
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, response.text)

# Function to change button color on hover
def on_enter(e):
    generate_button.config(bg="#45a049")

def on_leave(e):
    generate_button.config(bg="#4CAF50")

# Create GUI window
root = tk.Tk()
root.title("AI Resume Generator")
root.attributes('-fullscreen', True)  # Open in fullscreen mode
root.configure(bg="#f0f0f0")

# Frame for better positioning
frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20, relief=tk.RIDGE, borderwidth=5)
frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)

# Labels and Entry fields
tk.Label(frame, text="Job Description:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w", padx=10, pady=5)
job_desc_entry = scrolledtext.ScrolledText(frame, height=5, width=70)
job_desc_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame, text="Position:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=1, column=0, sticky="w", padx=10, pady=5)
position_entry = tk.Entry(frame, width=50)
position_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(frame, text="Years of Experience:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky="w", padx=10, pady=5)
experience_entry = tk.Entry(frame, width=50)
experience_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(frame, text="Previous Resume (Text Format):", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=3, column=0, sticky="w", padx=10, pady=5)
prev_resume_entry = scrolledtext.ScrolledText(frame, height=5, width=70)
prev_resume_entry.grid(row=3, column=1, padx=10, pady=5)

# Generate button with hover effect
generate_button = tk.Button(frame, text="Generate Resume", command=generate_resume, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", padx=10, pady=5, relief=tk.RAISED)
generate_button.grid(row=4, column=1, pady=15)
generate_button.bind("<Enter>", on_enter)
generate_button.bind("<Leave>", on_leave)

# Output area
tk.Label(frame, text="Generated Resume:", bg="#ffffff", font=("Arial", 12, "bold")).grid(row=5, column=0, sticky="w", padx=10, pady=5)
result_text = scrolledtext.ScrolledText(frame, height=10, width=70)
result_text.grid(row=5, column=1, columnspan=2, padx=10, pady=10)

# Exit Button
def exit_fullscreen():
    root.attributes('-fullscreen', False)

ttk.Button(frame, text="Exit Fullscreen", command=exit_fullscreen).grid(row=6, column=1, pady=10)

# Run application
root.mainloop()
