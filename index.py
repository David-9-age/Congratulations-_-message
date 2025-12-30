import tkinter as tk

root = tk.Tk()
root.title("Congratulations")
root.geometry("400x200")

tk.Label(root, text="🎉 Congratulations! 🎉", font=("Arial", 20), fg="green").pack(pady=20)

tk.Label(root, text="You did it! Keep shining ✨", font=("Arial", 14)).pack()

root.mainloop()
