import csv
import os

def create_csv_file(file_name, header):
    if not os.path.exists(file_name):
        with open(file_name, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)

def add_patient():
    name = input("Enter patient name: ")
    age = input("Enter patient age: ")
    disease = input("Enter patient disease: ")

    create_csv_file("patients.csv", ["Name", "Age", "Disease"])

    with open("patients.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, age, disease])

    print("Patient added successfully.")


def view_patients():
    if not os.path.exists("patients.csv"):
        print("No patient data available.")
        return

    with open("patients.csv", mode="r") as file:
        reader = csv.reader(file)
        next(reader)  
        print("Patient Details:")
        for row in reader:
            print(f"Name: {row[0]}, Age: {row[1]}, Disease: {row[2]}")


def edit_patient():
    name_to_edit = input("Enter the name of the patient to edit: ")

    if not os.path.exists("patients.csv"):
        print("No patient data available.")
        return

    rows = []
    patient_found = False
    with open("patients.csv", mode="r") as file:
        reader = csv.reader(file)
        header = next(reader)  
        rows.append(header)

        for row in reader:
            if row[0].lower() == name_to_edit.lower():
                patient_found = True
                print(f"Current data for {name_to_edit}: {row}")
                new_name = input(f"Enter new name (Current: {row[0]}): ") or row[0]
                new_age = input(f"Enter new age (Current: {row[1]}): ") or row[1]
                new_disease = input(f"Enter new disease (Current: {row[2]}): ") or row[2]
                rows.append([new_name, new_age, new_disease])
            else:
                rows.append(row)
    if patient_found:
        with open("patients.csv", mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print(f"Patient information for {name_to_edit} updated successfully.")
    else:
        print(f"Patient {name_to_edit} not found.")


def delete_patient():
    name_to_delete = input("Enter the name of the patient to delete: ")

    if not os.path.exists("patients.csv"):
        print("No patient data available.")
        return

    rows = []
    patient_found = False
    with open("patients.csv", mode="r") as file:
        reader = csv.reader(file)
        header = next(reader) 
        rows.append(header)

        for row in reader:
            if row[0].lower() != name_to_delete.lower():
                rows.append(row)
            else:
                patient_found = True

    if patient_found:
        with open("patients.csv", mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print(f"Patient {name_to_delete} deleted successfully.")
    else:
        print(f"Patient {name_to_delete} not found.")


def search_patient():
    name_to_search = input("Enter the name of the patient to search: ")

    if not os.path.exists("patients.csv"):
        print("No patient data available.")
        return
        found = False
    with open("patients.csv", mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if name_to_search.lower() in row[0].lower():
                print(f"Patient found: Name: {row[0]}, Age: {row[1]}, Disease: {row[2]}")
                found = True

    if not found:
        print(f"Patient {name_to_search} not found.")


def add_doctor():
    name = input("Enter doctor name: ")
    specialization = input("Enter doctor specialization: ")
    contact = input("Enter doctor contact: ")

    create_csv_file("doctors.csv", ["Name", "Specialization", "Contact"])

    with open("doctors.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, specialization, contact])

    print("Doctor added successfully.")

def view_doctors():
    if not os.path.exists("doctors.csv"):
        print("No doctor data available.")
        return

    with open("doctors.csv", mode="r") as file:
        reader = csv.reader(file)
        next(reader) 
        print("Doctor Details:")
        for row in reader:
            print(f"Name: {row[0]}, Specialization: {row[1]}, Contact: {row[2]}")


def add_appointment():
    patient_name = input("Enter patient name: ")
    doctor_name = input("Enter doctor name: ")
    date = input("Enter appointment date (DD/MM/YYYY): ")
    time = input("Enter appointment time (HH:MM): ")

    create_csv_file("appointments.csv", ["Patient", "Doctor", "Date", "Time"])

    with open("appointments.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([patient_name, doctor_name, date, time])

    print("Appointment added successfully.")

def view_appointments():
    if not os.path.exists("appointments.csv"):
        print("No appointments found.")
        return

    with open("appointments.csv", mode="r") as file:
        reader = csv.reader(file)
        next(reader)  
        print("Appointments:")
        for row in reader:
            print(f"Patient: {row[0]}, Doctor: {row[1]}, Date: {row[2]}, Time: {row[3]}")


def display_menu():
    while True:
        print("\nHospital Management System")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Edit Patient Information")
        print("4. Delete Patient Information")
        print("5. Search for a Patient")
        print("6. Add Doctor")
        print("7. View Doctors")
        print("8. Add Appointment")
        print("9. View Appointments")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            edit_patient()
        elif choice == "4":
            delete_patient()
        elif choice == "5":
            search_patient()
        elif choice == "6":
            add_doctor()
        elif choice == "7":
            view_doctors()
        elif choice == "8":
            add_appointment()
        elif choice == "9":
            view_appointments()
        elif choice == "10":
            print("Exiting the system...\n Thank You")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    display_menu()



