
import re
import math
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk

def load_dataset(filename):
    with open(filename, "r") as file:
        return set(line.strip().lower() for line in file if line.strip())

dictionary = load_dataset("dictionary.txt")
common_passwords = load_dataset("common_passwords.txt")
password_history = load_dataset("password_history.txt")

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def calculate_entropy(password):
    charset = 0
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"[0-9]", password): charset += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): charset += 32
    if charset == 0: return 0
    return len(password) * math.log2(charset)

def neural_network_score(password):
    length = len(password)
    upper = sum(1 for c in password if c.isupper())
    lower = sum(1 for c in password if c.islower())
    digit = sum(1 for c in password if c.isdigit())
    symbol = sum(1 for c in password if not c.isalnum())
    dictionary_flag = 1 if password.lower() in dictionary else 0
    pattern_flag = 1 if "123" in password or "abc" in password.lower() else 0

    features = np.array([length, upper, lower, digit, symbol, dictionary_flag, pattern_flag])
    weights = np.array([0.4, 0.5, 0.5, 0.6, 0.8, -1.5, -1.0])
    bias = -3

    z = np.dot(features, weights) + bias
    return sigmoid(z)

def logistic_regression_score(password):
    entropy = calculate_entropy(password)
    z = (-5) + (0.4 * len(password)) + (0.08 * entropy)
    return 1 / (1 + math.exp(-z))

def estimate_crack_time(password):
    charset = 0
    if any(c.islower() for c in password): charset += 26
    if any(c.isupper() for c in password): charset += 26
    if any(c.isdigit() for c in password): charset += 10
    if any(not c.isalnum() for c in password): charset += 32

    combinations = charset ** len(password)
    seconds = combinations / 1e9
    years = seconds / (60 * 60 * 24 * 365)
    return years

def plot_bruteforce_graph():
    lengths = range(4, 13)
    times = []
    charset = 94
    for l in lengths:
        combinations = charset ** l
        seconds = combinations / 1e9
        years = seconds / (60 * 60 * 24 * 365)
        times.append(years)

    plt.figure()
    plt.plot(lengths, times)
    plt.xlabel("Password Length")
    plt.ylabel("Crack Time (Years)")
    plt.title("Brute Force Time Prediction")
    plt.show()

def analyze():
    pwd = entry.get()
    nn_score = neural_network_score(pwd)
    log_score = logistic_regression_score(pwd)
    entropy = calculate_entropy(pwd)
    crack_time = estimate_crack_time(pwd)

    result = f"Neural Score: {round(nn_score,2)}\n"
    result += f"Logistic Probability: {round(log_score,2)}\n"
    result += f"Entropy: {round(entropy,2)} bits\n"
    result += f"Estimated Crack Time: {round(crack_time,2)} years"

    result_label.config(text=result)

root = tk.Tk()
root.title("AI Smart Password Analyzer")

tk.Label(root, text="Enter Password:").pack(pady=5)
entry = tk.Entry(root, show="*", width=30)
entry.pack(pady=5)

tk.Button(root, text="Analyze", command=analyze).pack(pady=5)
tk.Button(root, text="Show Brute Force Graph", command=plot_bruteforce_graph).pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
