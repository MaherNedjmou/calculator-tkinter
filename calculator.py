import tkinter as tk

# This variable stores what the user clicks
expression = ""


def press(value):
    """
    This function runs when the user clicks a number or operator button.
    It adds the clicked value to the current expression.
    """
    global expression
    expression += str(value)
    display_var.set(expression)


def clear():
    """
    This function clears the calculator screen.
    """
    global expression
    expression = ""
    display_var.set("")


def delete_last():
    """
    This function removes only the last symbol added.
    """
    global expression
    expression = expression[:-1]
    display_var.set(expression)


def calculate():
    """
    This function calculates the final answer.
    """
    global expression

    try:
        result = eval(expression)

        display_var.set(result)
        expression = str(result)

    except ZeroDivisionError:
        display_var.set("Cannot divide by 0")
        expression = ""

    except Exception:
        display_var.set("Error")
        expression = ""


# Create the main calculator window
root = tk.Tk()
root.title("Calculator")
root.resizable(False, False)

# Variable connected to the display screen
display_var = tk.StringVar()

# Create the display screen
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 28, "bold"),
    justify="right",
    width=15,
    bd=10,
    state="readonly",
)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)


# Button layout: text, row, column
buttons = [
    ("7", 1, 0),("8", 1, 1),("9", 1, 2),("/", 1, 3),
    ("4", 2, 0),("5", 2, 1),("6", 2, 2),("*", 2, 3),
    ("1", 3, 0),("2", 3, 1),("3", 3, 2),("-", 3, 3),
    ("0", 4, 0),(".", 4, 1),("=", 4, 2),("+", 4, 3),
    ("DEL", 5, 0),("AC", 5, 2),
]

# Create buttons using a loop
for text, row, column in buttons:
    if text == "=":
        command = calculate
        bg_color = "#2bab5a"
    elif text == "AC":
        command = clear
        bg_color = "#c0392b"
    elif text == "DEL":
        command = delete_last
        bg_color = "#8e44ad"
    else:
        command = lambda value=text: press(value)
        bg_color = "#004151"

    button = tk.Button(
        root,
        text=text,
        font=("Arial", 20, "bold"),
        width=5,
        height=2,
        bg=bg_color,
        fg="white",
        command=command,
    )

    if text == "AC" or text == "DEL":
        button.grid(row=row, column=column, columnspan=2, padx=5, pady=5, sticky="we")
    else:
        button.grid(row=row, column=column, padx=5, pady=5)


# Keep the window running
root.mainloop()
