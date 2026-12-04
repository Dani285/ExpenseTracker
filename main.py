
import tkinter as tk

from database import initialize_database

from ui.dashboard import Dashboard

def main():

    initialize_database()

    root = tk.Tk()

    Dashboard(root)

    root.mainloop()


if __name__ == "__main__":

    main()
