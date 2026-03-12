# # cli.py
# import os
# import pandas as pd
# from colorama import init, Fore, Style
# from detector import scan_existing_files, real_time_monitoring

# init(autoreset=True)

# MITIGATION_LOG = "mitigation_log.csv"


# # -------------------------
# # UI helpers
# # -------------------------
# def clear_screen():
#     os.system("cls" if os.name == "nt" else "clear")


# def show_banner():
#     clear_screen()
#     print(Fore.CYAN + Style.BRIGHT + "=" * 70)
#     print(Fore.CYAN + Style.BRIGHT +
#           "       AI-Based Real-Time Insider Threat Detecting System       ")
#     print(Fore.CYAN + Style.BRIGHT + "=" * 70 + "\n")


# def show_menu():
#     print(Fore.YELLOW + "Select an option:")
#     print(Fore.GREEN + "1. Scan existing log files")
#     print(Fore.GREEN + "2. Start real-time monitoring")
#     print(Fore.GREEN + "3. View mitigation log")
#     print(Fore.GREEN + "4. Exit\n")


# # -------------------------
# # Display scan results
# # -------------------------
# def display_anomalies(df):
#     if df.empty:
#         print(Fore.GREEN + "No anomalies detected.")
#         return

#     print(Fore.CYAN + "\n=== User Alert Summary ===")

#     for user, group in df.groupby("user"):
#         severities = group["severity"].tolist()
#         highest = (
#             "HIGH" if "HIGH" in severities else
#             "MEDIUM" if "MEDIUM" in severities else
#             "LOW"
#         )

#         color = (
#             Fore.RED if highest == "HIGH" else
#             Fore.YELLOW if highest == "MEDIUM" else
#             Fore.GREEN
#         )

#         print(color + f"User: {user} | Total alerts: {len(group)} | Highest severity: {highest}")

#     print(Fore.MAGENTA + f"\n[INFO] Total anomalies found: {len(df)}\n")

#     for _, row in df.iterrows():
#         level = row["severity"]
#         color = (
#             Fore.RED if level == "HIGH" else
#             Fore.YELLOW if level == "MEDIUM" else
#             Fore.GREEN
#         )
#         print(color + f"🚨 ALERT | User: {row['user']} | Severity: {level} | Risk: {float(row['risk']):.2f}")
#         print(Fore.CYAN + f"   Reason: {row['explanation']}")
#         print(Fore.CYAN + f"   Action taken: {row['action']}\n")


# # -------------------------
# # View mitigation log
# # -------------------------
# def view_mitigation_log():
#     if not os.path.exists(MITIGATION_LOG):
#         print(Fore.RED + "Mitigation log not found.")
#         return

#     df = pd.read_csv(MITIGATION_LOG)

#     if df.empty:
#         print(Fore.GREEN + "Mitigation log is empty.")
#         return

#     print(Fore.CYAN + "\n=== Mitigation Log ===\n")

#     for _, row in df.iterrows():
#         level = row["severity"]
#         color = (
#             Fore.RED if level == "HIGH" else
#             Fore.YELLOW if level == "MEDIUM" else
#             Fore.GREEN
#         )

#         print(
#             f"{row['timestamp']} | User: {row['user']} | Severity: {color}{level}{Style.RESET_ALL} | "
#             f"Risk: {float(row['risk']):.2f} | Action: {row['action']}"
#         )
#         print(Fore.CYAN + f"   Reason: {row['explanation']}\n")


# # -------------------------
# # Main loop
# # -------------------------
# def main():
#     while True:
#         show_banner()
#         show_menu()
#         choice = input(Fore.BLUE + "Enter your choice (1-4): ")

#         if choice == "1":
#             print(Fore.MAGENTA + "\n[INFO] Scanning existing files...\n")
#             df = scan_existing_files()
#             display_anomalies(df)
#             input(Fore.CYAN + "Press Enter to return to menu...")

#         elif choice == "2":
#             print(Fore.MAGENTA + "\n[INFO] Starting real-time monitoring...\n")
#             try:
#                 real_time_monitoring()
#             except KeyboardInterrupt:
#                 print(Fore.CYAN + "\nMonitoring stopped.")
#                 input(Fore.CYAN + "Press Enter to return to menu...")

#         elif choice == "3":
#             view_mitigation_log()
#             input(Fore.CYAN + "Press Enter to return to menu...")

#         elif choice == "4":
#             print(Fore.RED + "Exiting system.")
#             break

#         else:
#             print(Fore.RED + "Invalid choice.")
#             input("Press Enter to continue...")


# if __name__ == "__main__":
#     main()


import os
import pandas as pd
from colorama import init, Fore, Style
from detector import scan_existing_files, real_time_monitoring
from mitigation import export_mitigation_log

init(autoreset=True)


def show_banner():
    print(Fore.CYAN + "=" * 70)
    print(Fore.CYAN + "   AI-Based Real-Time Insider Threat Detecting System   ")
    print(Fore.CYAN + "=" * 70 + "\n")


def show_menu():
     print(Fore.YELLOW + "Select an option:")
     print(Fore.GREEN + "1. Scan existing log files")
     print(Fore.GREEN + "2. Start real-time monitoring")
     print(Fore.GREEN + "3. View mitigation log")
     print(Fore.GREEN + "4. Export mitigation log")
     print(Fore.GREEN + "5. Exit\n")


def display_results(df):
    if df.empty:
        print(Fore.GREEN + "No anomalies detected.\n")
        return

    for _, row in df.iterrows():
        color = Fore.RED if row["severity"] == "HIGH" else \
                Fore.YELLOW if row["severity"] == "MEDIUM" else Fore.GREEN

        print(color + f"🚨 ALERT | User: {row['user']} | "
              f"Severity: {row['severity']} | Risk: {row['risk']:.2f}")
        print(Fore.CYAN + f"   Reason: {row['explanation']}")
        print(Fore.CYAN + f"   Action taken: {row['action']}\n")


# def view_mitigation_log():
#     if not os.path.exists("mitigation_log.csv"):
#         print("No mitigation log found.\n")
#         return

#     df = pd.read_csv("mitigation_log.csv")
#     print(df.to_string(index=False))

def view_mitigation_log():
    """Display mitigation log in a clean, organized table format"""
    if not os.path.exists("mitigation_log.csv"):
        print(Fore.RED + "No mitigation log found.\n")
        return

    df = pd.read_csv("mitigation_log.csv")
    
    if df.empty:
        print(Fore.YELLOW + "Mitigation log is empty.\n")
        return
    
    # Print header
    print(Fore.CYAN + "\n" + "=" * 140)
    print(Fore.CYAN + " " * 50 + "MITIGATION LOG")
    print(Fore.CYAN + "=" * 140)
    
    # Print column headers with fixed widths
    print(Fore.WHITE + Style.BRIGHT + 
          f"{'TIMESTAMP':<22} {'USER':<12} {'SEVERITY':<10} {'RISK':<6} {'EXPLANATION':<50} {'ACTION':<15}")
    print(Fore.CYAN + "-" * 140)
    
    # Print each row with color coding
    for _, row in df.iterrows():
        # Determine color based on severity
        if row['severity'] == 'HIGH':
            severity_color = Fore.RED
        elif row['severity'] == 'MEDIUM':
            severity_color = Fore.YELLOW
        else:
            severity_color = Fore.GREEN
        
        # Format timestamp (remove microseconds for cleaner display)
        timestamp = str(row['timestamp']).split('.')[0]
        
        # Truncate explanation if too long
        explanation = str(row['explanation'])
        if len(explanation) > 47:
            explanation = explanation[:44] + "..."
        
        # Print row with colors
        print(Fore.CYAN + f"{timestamp:<22} " +
              Fore.MAGENTA + f"{row['user']:<12} " +
              severity_color + Style.BRIGHT + f"{row['severity']:<10} " +
              Fore.WHITE + f"{row['risk']:<6} " +
              Fore.CYAN + f"{explanation:<50} " +
              Fore.GREEN + f"{row['action']:<15}")
    
    print(Fore.CYAN + "=" * 140)
    print(Fore.WHITE + f"\nTotal Alerts: {len(df)}")
    print(Fore.RED + f"HIGH: {len(df[df['severity'] == 'HIGH'])}")
    print(Fore.YELLOW + f"MEDIUM: {len(df[df['severity'] == 'MEDIUM'])}")
    print(Fore.GREEN + f"LOW: {len(df[df['severity'] == 'LOW'])}\n")

def main():
    while True:
        show_banner()
        show_menu()
        choice = input(Fore.YELLOW + "Enter your choice (1-4): ")

        if choice == "1":
            df = scan_existing_files()
            display_results(df)
            input(Fore.YELLOW + "Press Enter to continue...")

        elif choice == "2":
            real_time_monitoring()

        elif choice == "3":
            view_mitigation_log()
            input(Fore.YELLOW + "Press Enter to continue...")

        elif choice == "4":
            export_mitigation_log()
            input(Fore.YELLOW + "Press Enter to continue...")

        elif choice == "5":
            print(Fore.RED +"Exiting system.")
            break

        else:
            print(Fore.RED +"Invalid option.")
            input(Fore.YELLOW + "Press Enter to continue...")


if __name__ == "__main__":

    main()
