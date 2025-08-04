import google.generativeai as genai
import tkinter as tk
from tkinter import scrolledtext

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
    
    if not job_description or not position or not experience:
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "Please fill in all fields.")
        return
    
    prompt = f"""
    Create a strong yet simple resume that is optimized for ATS (Applicant Tracking System).
    I want to apply for the position of {position} at a company with the following job description:

    {job_description}

    I have {experience} years of experience.
    Ensure the resume is professional and passes the ATS test with a good score.
    """
    
    response = model.generate_content(prompt)
    
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, response.text)

# Create GUI window
root = tk.Tk()
root.title("AI Resume Generator")
root.geometry("600x500")

# Labels and Entry fields
tk.Label(root, text="Job Description:").pack()
job_desc_entry = scrolledtext.ScrolledText(root, height=5, width=70)
job_desc_entry.pack()

tk.Label(root, text="Position:").pack()
position_entry = tk.Entry(root, width=50)
position_entry.pack()

tk.Label(root, text="Years of Experience:").pack()
experience_entry = tk.Entry(root, width=50)
experience_entry.pack()

# Generate button
generate_button = tk.Button(root, text="Generate Resume", command=generate_resume)
generate_button.pack()

# Output area
result_text = scrolledtext.ScrolledText(root, height=10, width=70)
result_text.pack()

# Run application
root.mainloop()
