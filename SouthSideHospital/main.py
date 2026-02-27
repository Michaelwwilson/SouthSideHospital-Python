def authenticate(username, password):
    try:
        with open("data/users.txt", "r") as file:
            for line in file.read().split("\n"):
                user = line.strip().split(",")
                if user[4] == username and user[5] == password:
                    return user
            print("User Not Found!")
            return None
        
    except Exception as e:
        print("Something unexpected happened! Please try again or contact support.")

def read_data(filename):
    try:
        data = []
        with open(filename, "r") as file:
            for line in file.read().split("\n"):
                data.append(line.strip().split(","))
        return data
    except Exception as e:
        print("Something unexpected happened! Please try again or contact support.")

def get_user(username):
    try:
        with open("data/users.txt", "r") as file:
            for line in file.read().split("\n"):
                user_data = line.strip().split(",")
                if user_data[4] == username:
                    return user_data
            print("User Not Found!")
            return None        
        return None
    except Exception as e:
        print("Something unexpected happened! Please try again or contact support.")

def add_user():
    print("You have chosen to add a user!");

    username = input("Choose a Username: ")
    password = input("Choose a Password: ")
    role = input("Choose a role for the user: ").title()
    contact_info = input("Enter the user's email: ")
    age = input("Enter the user's age: ")
    gender = input("Enter the user's gender (M/F): ")
    address = input("Enter the user's address: ")

    if role not in ["Administrator", "Doctor", "Nurse", "Receptionist", "Patient"]:
        print("Invalid role. Please try again.")
        return False
    if gender not in ["M", "F"]:
        print("Invalid gender. Please try again.")
        return False
    if not age.isdigit():
        print("Invalid age. Please try again.")
        return False
    if not username.strip() or not password.strip() or not role.strip() or not contact_info.strip() or not age.strip() or not gender.strip() or not address.strip():
        print("Please fill in all the required fields.")
        return False

    id = 0
    with open("data/users.txt", "r") as file:
        id = len(file.readlines())

    with open("data/users.txt", "a") as file:
        file.write(f"\n{id},{username},{password},{role},{contact_info},{age},{gender},{address}")

    print("User added successfully!")
    return True

def update_user():
    print("You have chosen to update a user!")

    username = input("Enter the username of the user to update: ")
    try:
        users = []
        with open("data/users.txt", "r") as file:
            for line in file.read().split("\n"):
                user_data = line.strip().split(",")
                users.append(user_data)
            file.close()
        
        new_user = []
        for index, user_data in enumerate(users):
            if user_data[4] == username:
                print(f"First Name: {user_data[1]}")
                print(f"Last Name: {user_data[2]}")
                print(f"Date of Birth: {user_data[3]}")
                print(f"Username: {user_data[4]}")
                print(f"Role: {user_data[6]}")
                print(f"Contact Info: {user_data[7]}")
                print(f"Age: {user_data[8]}")
                print(f"Gender: {user_data[9]}")
                print(f"Address: {user_data[10]}")

                new_fname  = input("Enter the new first name: ")
                new_lname = input("Enter the new last name: ")
                new_dob = input("Enter the new date of birth: ")
                new_username = input("Enter the new username: ")
                new_role = input("Enter the new role: ")
                new_contact_info = input("Enter the new contact info: ")
                new_age = input("Enter the new age: ")
                new_gender = input("Enter the new gender (M/F): ")
                new_address = input("Enter the new address: ")

                if new_role not in ["Administrator", "Doctor", "Nurse", "Receptionist", "Patient"]:
                    print("Invalid role. Please try again.")
                    return False
                if new_gender not in ["M", "F"]:
                    print("Invalid gender. Please try again.")
                    return False
                if not new_age.isdigit():
                    print("Invalid age. Please try again.")
                    return False
                if not new_fname.strip() or not new_lname.strip() or not new_dob.strip() or not new_username.strip() or not new_role.strip() or not new_contact_info.strip() or not new_age.strip() or not new_gender.strip() or not new_address.strip():
                    print("Please fill in all the required fields.")
                    return False
                
                new_user = [user_data[0], new_fname, new_lname, new_dob, new_username, user_data[5], new_role, new_contact_info, new_age, new_gender, new_address]
                
        users[index] = new_user

        with open("data/users.txt", "w") as file:
            data_to_write = ""
            for user in users:
                data_to_write+=",".join(user) + "\n"
            data_to_write = data_to_write[:-1]
            file.write(data_to_write)
            file.close()

        print("User updated successfully!")
        return True 

    except Exception as e:
        print("Something unexpected happened! Please try again or contact support.")
        return False

def delete_user():
    print("You have chosen to delete a user!")

    username = input("Enter the username of the user to delete: ")
    try:
        users = []
        with open("data/users.txt", "r") as file:
            for line in file:
                user_data = line.strip().split(",")
                users.append(user_data)
            file.close()
        
        for index, user_data in enumerate(users):
            if user_data[4] == username:
                users.pop(index)

        with open("data/users.txt", "w") as file:
            data_to_write = ""
            for user in users:
                data_to_write+=",".join(user) + "\n"
            data_to_write = data_to_write[:-1]
            file.write(data_to_write)
            file.close()

        print("User deleted successfully!")
        return True
    
    except Exception as e:
        print("Something unexpected happened! Please try again or contact support.")
        return False

def view_statistics():
    nd = 0
    nn = 0
    np = 0
    nb = 0
    nba = 0
    nbo = 0
    try:
        with open("data/users.txt", 'r') as file:
            print("File Opened")
            for line in file.read().split("\n"):
                user_data = line.strip().split(",")
                if user_data[6] == "Nurse":
                    nd += 1
                elif user_data[6] == "Doctor":
                    nn += 1
                elif user_data[6] == "Patient":
                    np += 1
            file.close()

        with open("data/beds.txt", 'r') as file:
            for line in file.read().split("\n"):
                bed_data = line.strip().split(",")
                nb += 1
                if bed_data[2] == "Available":
                    nba += 1
                else:
                    nbo += 1
            file.close()

        print("South City Hospital Statistics: \n")
        print(f"Total number of nurses: {nd}")
        print(f"Total number of doctors: {nn}")
        print(f"Total number of patients: {np}\n")

        print(f"Total number of beds: {nb}")
        print(f"Number of available beds: {nba}")
        print(f"Number of occupied beds: {nbo}\n")

    except Exception as e:
        print("Something unexpected happened! Please try again later!")
    

def add_bed():
    room_no = input("Enter the room number : ")
    try:
        n = 0
        with open("data/beds.txt", 'r') as file:
            n = len(file.readlines())
            file.close()
        with open("data/beds.txt", 'a') as file:
            file.write(f"\n{n+1},Available,,{room_no}")
            file.close()
        print(f"Bed added successfully with id {n+1}!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!") 

def remove_bed():
    try:
        beds = []
        with open("data/beds.txt", 'r') as file:
            for line in file.read().split("\n"):
                bed_data = line.strip().split(",")
                template = "{0:7}|{1:10}|{2:10}|{3:10}"
                print(template.format(bed_data[0],bed_data[1],bed_data[2],bed_data[3]))
                beds.append(bed_data)
        bid = input("Enter the id of the bed to remove : ")
        for bed in beds:
            if bed[0] == bid:
                beds.remove(bed)
        with open("data/beds.txt", 'w') as file:
            data = ""
            for bed in beds:
                data += ",".join(bed) + "\n"
            data = data[:-1]
            file.write(data)
        print("Bed Deleted Successfully")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")


def view_policies():
    print("You have chosen to view policies!")

    try:
        template = "{0:7}|{1: 35}|{2:50}"
        print(template.format("Policy ID", "Policy Name", "Policy Description"))
        with open("data/policies.txt", 'r') as file:
            for line in file.read().split("\n"):
                policy_data = line.strip().split(",")
                print(template.format(policy_data[0],policy_data[1],policy_data[2]))
            file.close()
    
    except Exception as e:
        print("Something unexpected happened! Please try again later!")


def add_policy():
    print("You have chosen to add a policy!")

    policy_name = input("Enter the policy name: ")
    policy_description = input("Enter the policy description: ")

    try:
        policies = []
        with open("data/policies.txt", 'r') as file:
            for line in file.read().split("\n"):
                policies.append(line)
            file.close()
        with open("data/policies.txt", 'a') as file:
            file.write(f"\n{len(policies) + 1},{policy_name},{policy_description}")
            file.close()
        print("Policy added successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def remove_policy():
    print("You have chosen to remove a policy!")


    try:
        policies = []
        template = "{0:7}|{1:30}|{2:50}"
        print(template.format("Policy ID", "Policy Name", "Policy Description"))
        with open("data/policies.txt", 'r') as file:
            for line in file.read():
                policy_data = line.strip().split(",")
                print(template.format(policy_data[0],policy_data[1],policy_data[2]))
                policies.append(policy_data)
            file.close()

        policy_id = input("Enter the policy id: ")
        for policy in policies:
            if policy[0] == policy_id:
                policies.remove(policy)
        
        with open("data/policies.txt", 'w') as file:
            data = ""
            for policy in policies:
                data += ",".join(policy) + "\n"
            data = data[:-1]
            file.write(data)
            file.close()

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def manage_policies():
    print("You have chosen to manage policies!")

    print("1. View Policies")
    print("2. Add Policy")
    print("3. Remove Policy")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            view_policies()
        case "2":
            add_policy()
        case "3":
            remove_policy()
        case _:
            print("Invalid choice. Please try again.")

def add_room():
    print("You have chosen to add a room!")

    room_no = input("Enter the room number: ")
    room_type = input("Enter the room type: ")

    try:
        with open('data/rooms.txt', 'a') as file:
            file.write(f"\n{room_no},{room_type},Available")
            file.close()
        print("Room added Successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def remove_room():
    print("You have chosen to remove a room!")

    try:
        rooms = []
        template = "{0:7}|{1:20}|{2:15}"
        print(template.format("Room Number", "Room Type", "Status"))
        with open("data/rooms.txt", 'r') as file:
            for line in file.read().split("\n"):
                room_data = line.strip().split(",")
                print(template.format(room_data[0],room_data[1],room_data[2]))
                rooms.append(room_data)

        room_no = input("Enter the room number: ")
        present = False
        for room in rooms:
            if room[0] == room_no:
                present = True
                if room[2] != "Occupied":
                    rooms.remove(room)
                else:
                    print("The Rooms is currently occupied! Please try again later!")
                    return False
        if not present:
            print("Room not found! Please try again later!")
            return False

        with open("data/rooms.txt", 'w') as file:
            data = ""
            for room in rooms:
                data += ",".join(room) + "\n"
            data = data[:-1]
            file.write(data)
            file.close()

        print("Room Deleted Successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")


def manage_resources():
    print("You have chosen to manage resources!")

    print("1. Manage Beds")
    print("2. Manage Rooms")
    print("3. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            print("Manage Beds")

            print("1. Add new bed")
            print("2. Delete bed")
            print("3. Exit")

            sub_choice = input("Please select an option (1-2): ")

            match sub_choice:
                case "1":
                    add_bed()
                case "2":
                    remove_bed()
                case "3":
                    return
                case _:
                    print("Invalid choice. Please try again.")
        case "2":
            print("Manage Rooms")

            print("1. Add new room")
            print("2. Delete room")
            print("3. Exit")

            sub_choice = input("Please select an option (1-2): ")

            match sub_choice:
                case "1":
                    add_room()
                case "2":
                    remove_room()
                case "3":
                    return False
                case _:
                    print("Invalid choice. Please try again.")
        case "3":
            return None
        case _:
            print("Invalid choice. Please try again.")

    return


def admin_menu(user):
    print("----------------------------------------------------------------------------------------------------------")
    print(f"Welcome {user[1]} {user[2]}! Your current role is {user[6]}")

    print("1. Manage Users")
    print("2. View Hospital Statistics")
    print("3. Manage Resources")
    print("4. Manage Hospital Policies")
    print("5. Exit")

    choice = input("Please select an option (1-4): ")

    match choice:   
        case "1":
            print("Manage Users")

            print("1. Add User")
            print("2. Update User")
            print("3. Delete User")
            print("4. Exit")

            sub_choice = input("Please select an option (1-3): ")

            match sub_choice:
                case "1":
                    add_user()
                case "2":
                    update_user()
                case "3":
                    delete_user()
                case "4":
                    return False
                case _:
                    print("Invalid choice. Please try again.")
                    
        case "2":
            print("View Hospital Statistics")
            return view_statistics()
        case "3":
            print("Manage Hospital Resources")
            return manage_resources()
        case "4":
            print("Manage Hospital Policies")
            return manage_policies()
        case "5":
            return
        case _:
            print("Invalid choice. Please try again.")
    print("----------------------------------------------------------------------------------------------------------")
    

def view_patients(user):
    print(f"Dr. {user[1]}'s Patients")
    try:
        template = "{0:5}|{1:20}|{2:10}|{3:10}|{4:25}|{5:30}|{6:25}"
        print(template.format("ID","Name","Age","Gender","Contact","Address","Insurance ID"))
        with open("data/patients.txt", 'r') as file:
            for line in file.read().split("\n"):
                patient_data = line.strip().split(",")
                if patient_data[1] == user[0]:
                    print(template.format(patient_data[0],patient_data[2],patient_data[3],patient_data[4],patient_data[5],patient_data[6],patient_data[7]))
            file.close()
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def view_patient_records(pid, user):
    print("You have chosen to manage patient records!")
    try:
        with open("data/patients.txt", 'r') as file:
            for line in file.read().split("\n"):
                patient_data = line.strip().split(",")
                if patient_data[0] == pid:
                    if patient_data[1] != user[0]:
                        print("You are not authorized to view this patient's records.")
                        file.close()
                        return
                    else:
                        print(f"Patient ID: {patient_data[0]}")
                        print(f"Name: {patient_data[2]}")
                        print(f"Age: {patient_data[3]}")
                        print(f"Gender: {patient_data[4]}")
                        print(f"Contact: {patient_data[5]}")
                        print(f"Address: {patient_data[6]}")
                        print(f"Insurance ID: {patient_data[7]}")
                        print(f"Medical History: {patient_data[8].replace("|", ",")}")
                        
                        print(f"Diagnosis: {patient_data[10]}")
                        print(f"Treatment plans : {patient_data[11]}" )

                        template = "{0:15}|{1:20}|{2:20}|{3:30}|{4:20}"
                        print(template.format("Medication ID","Drug Name","Dosage","Schedule", "Administered by"))
                        with open('data/medications.txt', 'r') as f:
                            for line in f.read().split("\n"):
                                medication_data = line.strip().split(",")
                                if medication_data[1] == patient_data[0]:
                                    print(template.format(medication_data[0],medication_data[2],medication_data[3],medication_data[4],medication_data[5]))
                            f.close()

            print("Patient not found.")
            file.close()
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def update_patient_records(pid, user):
    print("You have chosen to update patient records!")
    try:
        patients = []
        medications = []
        pfound = False
        with open("data/patients.txt", 'r') as file:
            for line in file.read().split("\n"):
                patient_data = line.strip().split(",")
                patients.append(patient_data)
            file.close()
        
        for index, patient in enumerate(patients):
            patient_data = patient
            if patient_data[0] == pid:
                pfound = True
                if patient_data[1] != user[0]:
                    print("You are not authorized to update this patient's records.")
                    return
                else:
                    print(f"Patient ID: {patient_data[0]}")
                    print(f"Name: {patient_data[2]}")
                    print(f"Age: {patient_data[3]}")
                    print(f"Gender: {patient_data[4]}")
                    print(f"Contact: {patient_data[5]}")
                    print(f"Address: {patient_data[6]}")
                    print(f"Insurance ID: {patient_data[7]}")
                    print(f"Medical History: {patient_data[8].replace("|", ",")}")
                    print(f"Diagnosis: {patient_data[10]}")
                    print(f"Treatment Plan: {patient_data[11]}")

                    new_diagnosis = input("Enter the new diagnosis: ")
                    new_treatment_plan = input("Enter the new treatment plan: ")

                    patient_data[10] = new_diagnosis
                    patient_data[11] = new_treatment_plan
                    patients[index] = patient_data

        medication_keep_choice = input("Do you want to keep the existing medications? (y/n): ")
        if medication_keep_choice.lower() == "y":    
            with open("data/medications.txt", 'r') as f:
                for line in f.read().split("\n"):
                    medication_data = line.strip().split(",")
                    if medication_data[1] == pid:
                        medications.append(medication_data)
                file.close()
        medication_add_choice = input("Do you want to add new medications? (y/n): ")
        if medication_add_choice.lower() == "y":
            nm = input("Enter the number of new medications to add: ")
            for i in range(int(nm)):
                medication = []
                medication.append(str(len(medications) + 1))
                medication.append(input("Enter medication name: "))
                medication.append(input("Enter dosage: "))
                medication.append(input("Enter schedule: "))
                medication.append(input("Enter administered by: "))       
                medications.append(medication)
            
        if not pfound:
            print("Patient not found.")
        else:
            with open("data/patients.txt", 'w') as file:
                data = ""
                for patient in patients:
                    data += ",".join(patient) + "\n"
                data = data[:-1]
                file.write(data)
                file.close()
            with open("data/medications.txt", 'w') as f:
                data = ""
                for medication in medications:
                    data += ",".join(medication) + "\n"
                data = data[:-1]
                f.write(data)
                f.close()
        print("Patient records updated successfully!")
    except Exception as e:
        print(e)

def manage_patient_records(user):
    print("You have chosen to manage patient records!")

    pid = input("Enter the patient ID: ")

    print("1. View Patient Records")
    print("2. Update Patient Records")
    print("3. Exit")

    choice = input("Please select an option (1-2): ")

    match choice:
        case "1":
            view_patient_records(pid, user)
        case "2":
            update_patient_records(pid, user)
        case "3":
            return
        case _:
            print("Invalid choice. Please try again.")

def view_appointments(user):
    print("You have chosen to view appointments!")

    try:
        template = "{0:15}|{1:15}|{2:20}|{3:20}|{4:10}"
        print(template.format("Appointment ID", "Patient ID", "Date", "Time", "Emergency"))
        with open("data/appointments.txt", 'r') as file:
            for line in file.read().split("\n"):
                appointment_data = line.strip().split(",")
                if appointment_data[2] == user[0]:
                    print(template.format(appointment_data[0],appointment_data[1],appointment_data[3],appointment_data[4],appointment_data[6]))
            file.close()
    except Exception as e:
        print("Something unexpected happened! Please try again later!")
        return

def schedule_appointment(user):
    print("You have chosen to schedule an appointment!")

    pid = input("Enter the patient ID: ")
    date = input("Enter the date (DD/MM/YYYY): ")

    if date == "" or len(date.split("/")) != 3 or len(date.split("/")[0]) != 2 or len(date.split("/")[1]) != 2 or len(date.split("/")[2]) != 4:
        print("Please enter a valid date !")
        return False
    
    time = input("Enter the time (HH:MM): ")

    if time == "" or len(time.split(":")) != 2 or len(time.split(":")[0]) != 2 or len(time.split(":")[1]) != 2:
        print("Please enter a valid time !")
        return False
    
    emergency = input("Is this an emergency? (true/false): ")

    try:
        apps = []
        with open("data/appointments.txt", 'r') as file:
            apps = file.read().split("\n")
            file.close()
        lines = len(apps)
        with open("data/appointments.txt", 'a') as file:
            file.write(f"\n{lines+1},{pid},{user[0]},{date},{time},pending,{emergency}")
            file.close()
        print("Appointment scheduled successfully!")
        return
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def cancel_appointment(user):
    print("You have chosen to cancel an appointment!")

    aid = input("Enter the appointment ID: ")

    try:
        appointments = []
        with open("data/appointments.txt", 'r') as file:
            for line in file.read().split("\n"):
                appointment_data = line.strip().split(",")
                appointments.append(appointment_data)
            file.close()
        
        for appoitment in appointments:
            if appoitment[0] == aid:
                if appoitment[2] != user[0]:
                    print("You are not authorized to cancel this appointment.")
                    return
                else:
                    print(f"Appointment ID: {appoitment[0]}")
                    print(f"Patient ID: {appoitment[1]}")
                    print(f"Doctor ID: {appoitment[2]}")
                    print(f"Date: {appoitment[3]}")
                    print(f"Time: {appoitment[4]}")
                    print("")
                    choice = input("Are you sure you want to cancel this appointment? (yes/no):")
                    if choice.lower() == "yes":
                        appointments.remove(appoitment)

                        
        with open("data/appointments.txt", 'w') as file:
            data = ""
            for line in appointments:
                if line[0] != aid:
                    data += ",".join(line) + "\n"
            data = data[:-1]
            file.write(data)
            file.close()
        print("Appointment canceled successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def change_appointment_status(user):
    print("You have chosen to change the status of an appointment!")

    aid = input("Enter the appointment ID: ")

    try:
        appointments = []
        with open("data/appointments.txt", 'r') as file:
            for line in file.read().split("\n"):
                appointment_data = line.strip().split(",")
                if appointment_data[0] == aid:
                    if appointment_data[2] == user[0]:
                        appointment_data[5] = "completed"
                    else:
                        print("You are not authorized to change the status of this appointment.")
                        return
                appointments.append(appointment_data)
            file.close()
        with open("data/appointments.txt", 'w') as file:
            data = ""
            for appointment in appointments:
                data += ",".join(appointment) + "\n"
            file.write(data)
            file.close()
        print("Appointment status changed successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def manage_appointments(user):
    print("You have chosen to manage appointments!")

    print("1. View Appointments")
    print("2. Schedule Appointment")
    print("3. Cancel Appointment")
    print("4. Change Appointment Status")
    print("5. Exit")

    choice = input("Please select an option (1-5): ")

    match choice:
        case "1":
            view_appointments(user)
        case "2":
            schedule_appointment(user)
        case "3":
            cancel_appointment(user)
        case "4":
            change_appointment_status(user)
        case "5":
            return
        case _:
            print("Invalid choice. Please try again.")

def view_medical_history(user):
    print("You have chosen to view medical history!")

    pid = input("Enter the patient ID: ")

    try:
        with open("data/patients.txt", 'r') as file:
            for line in file.read().split("\n"):
                patient_data = line.strip().split(",")
                if patient_data[0] == pid:
                    print(f"Medical History: {patient_data[8].replace('|', ',')}")
                    print(f"Diagnosis: {patient_data[10]}")
                    print(f"Treatment Plan: {patient_data[11]}")
                    print("")
            file.close()
        print("Medications : ")
        template = "{0:15}|{1:20}|{2:20}|{3:25}"
        print(template.format("Medication ID", "Name", "Dosage", "Frequency"))
        with open("data/medications.txt", 'r') as file:
            for line in file.read().split("\n"):
                medication_data = line.strip().split(",")
                if medication_data[1] == pid:
                    print(template.format(medication_data[0],medication_data[1],medication_data[2],medication_data[3],medication_data[4]))
            file.close()

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def doctor_menu(user):
    print("----------------------------------------------------------------------------------------------------------")
    print(f"Welcome Dr. {user[1]} {user[2]}! Your current role is {user[6]}")

    print("1. View your patients")
    print("2. Manage Patient Records")
    print("3. Manage Appointments")
    print("4. View medical history")
    print("5. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            print("View Patients")
            view_patients(user)
        case "2":
            print("Manage Patient Records")
            manage_patient_records(user)
        case "3":
            print("Manage Appointments")
            manage_appointments(user)
        case "4":
            print("View Medical History")
            view_medical_history(user)
        case "5":
            return
        case _:
            print("Invalid choice. Please try again.")
    print("----------------------------------------------------------------------------------------------------------")
    
def view_daily_patient_list(user):
    print("Your Patients for the day: ")

    template = "{0:20}|{1:20}|{2:20}|{3:30}|{4:20}"
    print(template.format("Patient ID","Name","Age","Gender","Diagnosis", "Treatment Plan"))
    with open("data/patients.txt", 'r') as file:
        for line in file.read().split("\n"):
            patient_data = line.strip().split(",")
            if patient_data[12] == user[0]:
                print(template.format(patient_data[0],patient_data[2],patient_data[3],patient_data[4],patient_data[10], patient_data[11]))
        file.close()

def update_patient_vitals(user):
    pid = input("Enter the patient ID: ")

    temp = input("Enter the temperature: ")
    pulse = input("Enter the pulse: ")
    bp = input("Enter the blood pressure: ")
    o2 = input("Enter the oxygen level: ")
    

    vitals = []
    is_patient_present = False
    with open("data/vitals.txt", 'r') as file:
        for line in file.read().split("\n"):
            vital_data = line.strip().split(",")
            vitals.append(vital_data)
            if vital_data[0] == pid:
                is_patient_present = True
        file.close()

    if not is_patient_present:    
        vitals.append([pid, temp, pulse, bp, o2, user[0]])
    else:
        for vital in vitals:
            if vital[0] == pid:
                vital[1] = temp
                vital[2] = pulse
                vital[3] = bp
                vital[4] = o2
        
    with open("data/vitals.txt", 'w') as file:
        data = ""
        for vital in vitals:
            data += f"{vital[0]},{vital[1]},{vital[2]},{vital[3]},{vital[4]},{vital[5]}\n"
        data = data[:-1]
        file.write(data)
        file.close()

    print("Patient vitals updated successfully!")


def prepare_a_room(user):
    room_no = input("Enter the room number: ")

    try:
        rooms = []
        with open("data/rooms.txt", 'r') as file:
            for line in file.read().split("\n"):
                room_data = line.strip().split(",")
                rooms.append(room_data)
            file.close()

        present = False
        for room in rooms:
            if room[0] == room_no:
                present = True
                if room[2] != "Occupied":
                    ch = input(f"Are you sure you want to change the status of this room (yes/no) : ")
                    if ch.lower() == "yes":
                        room[2] = "Occupied"
                    else:
                        print("Room status not changed.")
                else:
                    print("The Rooms is already occupied! Please try again later!")
                    return
        
        if not present:
            print("Room not found! Please try again later!")
        else:
            with open("data/rooms.txt", 'w') as file:
                rdata = ""
                for room in rooms:
                    rdata += f"{room[0]},{room[1]},{room[2]}\n"
                rdata = rdata[:-1]
                file.write(rdata)
                file.close()
            print("Room status changed successfully!")

    except Exception as e:
        print("Something unexpected happened! Please try again later!")


def view_medication_logs(user):
    print("Manage Medication Logs")

    pid = input("Enter the patient ID: ")
    
    try:
        meds = []
        with open("data/medications.txt", 'r') as file:
            for line in file.read().split("\n"):
                med_data = line.strip().split(",")
                if med_data[1] == pid:
                    meds.append(med_data)
            file.close()
        if len(meds) == 0:
            print("The patient has no medications!")
        else:
            template = "{0:20}|{1:20}|{2:20}"
            print(template.format("Medication Name","Dosage","Schedule"))
            for med in meds:
                print(template.format(med[2],med[3],med[4]))

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def schedule_emergency(user):
    print("You have chosen to schedule an emergency appointment!")

    pid = input("Enter the patient ID: ")
    date = input("Enter the date (DD/MM/YYYY): ")

    if date == "" or len(date.split("/")) != 3 or len(date.split("/")[0]) != 2 or len(date.split("/")[1]) != 2 or len(date.split("/")[2]) != 4:
        print("Please enter a valid date !")
        return False
    
    time = input("Enter the time (HH:MM): ")

    if time == "" or len(time.split(":")) != 2 or len(time.split(":")[0]) != 2 or len(time.split(":")[1]) != 2:
        print("Please enter a valid time !")
        return False

    try:
        apps = []
        with open("data/appointments.txt", 'r') as file:
            apps = file.read().split("\n")
            file.close()
        lines = len(apps)
        with open("data/appointments.txt", 'a') as file:
            file.write(f"{lines+1},{pid},{user[0]},{date},{time},pending,true")
            file.close()
        print("Appointment scheduled successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")


def nurse_menu(user):
    print("----------------------------------------------------------------------------------------------------------")
    
    print(f"Welcome Nurse {user[1]}! Your current role is {user[6]}")

    print("1. View Daily Patient List")
    print("2. Update Patient Vitals")
    print("3. Prepare Treatment / Surgery Room")
    print("4. Manage Medication Logs")
    print("5. Report Emergencies")
    print("6. Exit")

    choice = input("Please select an option (1-6): ")

    match choice:
        case "1":
            print("View Daily Patient List")
            view_daily_patient_list(user)
        case "2":
            print("Update Patient Vitals")
            update_patient_vitals(user)
        case "3":
            print("Prepare Treatment / Surgery Room")
            prepare_a_room(user)
        case "4":
            print("View Patient Medication Logs")
            view_medication_logs(user)
        case "5":
            print("Report Emergencies")
            schedule_emergency(user)
        case "6":
            return
        case _:
            print("Invalid choice. Please try again.")
    print("----------------------------------------------------------------------------------------------------------")
    

def add_patient():
    try:
        fname = input("Enter the patient's first name: ")
        lname = input("Enter the patient's last name: ")
        dob = input("Enter the patient's date of birth (DD/MM/YYYY): ")
        if dob == "" or len(dob.split("/")) != 3 or len(dob.split("/")[0]) != 2 or len(dob.split("/")[1]) != 2 or len(dob.split("/")[2]) != 4:
            print("Please enter a valid date !")
            return False
        
        age = input("Enter the patient age: ")
        if age.isnumeric() == False:
            print("Please enter a valid age !")
            return False
        
        gender = input("Enter the patient gender (M/F): ")
        if gender != "M" and gender != "F":
            print("Please enter a valid gender !")
            return False
        
        address = input("Enter the patient address: ")
        email = input("Enter the patient email: ")
        insurance_id = input("Enter the patient's insurance ID: ")
        medical_history = input("Enter the patient's medical history (eg. Diabetes, Hypertension): ")

        did = input("Enter the patient's assigned doctor ID: ")
        nid = input("Enter the patient's assigned nurse ID: ")
        username = input("Enter the patient's username: ")
        password = input("Enter the patient's password: ")
        name = f"{fname} {lname}"

        users = []
        with open("data/users.txt", 'r') as file:
            users = file.read().split("\n")
            file.close()

        with open("data/users.txt", 'a') as file:
            file.write(f"\n{len(users)+1},{fname},{lname},{dob},{username},{password},Patient,{email},{age},{gender},{address}")
            file.close()

        with open("data/patients.txt", 'a') as file:
            file.write(f"\n{len(users)+1},{did},{name},{age},{gender},{email},{address.replace(',', '_')},{insurance_id},{medical_history.replace(',', '|')},false,,,{nid}")
            file.close()
        print("Patient added successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def update_recp_patient():
    print("You have chosen to update patient records!")
    pid = input("Enter the patient ID: ")

    patients = []
    p_data = []
    try:
        with open("data/patients.txt", 'r') as file:
            for line in file.read().split("\n"):
                patient_data = line.strip().split(",")
                patients.append(patient_data)
                if patient_data[0] == pid:
                    p_data = patient_data
            file.close()
        
        if len(p_data) == 0:
            print("Invalid patient ID!")
            return False
        else:
            new_p_data = p_data
            didc = input("Do you want to change the doctor ID? (yes/no): ")
            if didc.lower() == "yes":
                did = input("Enter the new doctor ID: ")
                new_p_data[1] = did

            nidc = input("Do you want to change the nurse ID? (yes/no): ")
            if nidc.lower() == "yes":
                nid = input("Enter the new nurse ID: ")
                new_p_data[12] = nid
        patients[patients.index(p_data)] = new_p_data

        with open("data/patients.txt", 'w') as file:
            data = ""
            for patient in patients:
                data += ",".join(patient) + "\n"
            data = data[:-1]
            file.write(data)
            file.close()
        print("Patient record updated successfully!")

    except Exception as e:
        print("Something unexpected happened! Please try again later!")
            

def manage_patient():
    print("1. Add new patient")
    print("2. Update patient record")
    print("3. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            print("Add new patient")
            add_patient()
        case "2":
            print("Update patient record")
            update_recp_patient()
        case "3":
            return
        case _:
            print("Invalid choice. Please try again.")
def manage_doctor_appointments():
    print("You have chosen to manage doctor appointments!")

    did = input("Enter the doctor ID: ")

    print("1. View Appointments")
    print("2. Schedule Appointment")
    print("3. Cancel Appointment")
    print("4. Exit")

    choice = input("Please select an option (1-4): ")

    match choice:
        case "1":
            view_appointments([did])
            return
        case "2":
            schedule_appointment([did])
        case "3":
            cancel_appointment([did])
        case "4":
            return
        case _:
            print("Invalid choice. Please try again.")

def view_users(role):
    try:
        template = "{0:10}|{1:20}|{2:10}|{3:10}|{4:25}|"
        print(template.format("ID","Name","Age","Gender","Contact Info"))
        with open(f"data/users.txt", 'r') as file:
            for line in file.read().split("\n"):
                user_data = line.strip().split(",")
                if user_data[6] == role:
                    print(template.format(user_data[0],f"{user_data[1]} {user_data[2]}",user_data[8],user_data[9],user_data[7]))
            file.close()

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def view_user(user_id):
    try:
        template = "{0:10}|{1:20}|{2:10}|{3:10}|{4:25}"
        print(template.format("ID","Name","Age","Gender","Contact Info"))
        with open(f"data/users.txt", 'r') as file:
            for line in file.read().split("\n"):
                user_data = line.strip().split(",")
                if user_data[0] == user_id:
                    print(template.format(user_data[0],f"{user_data[1]} {user_data[2]}",user_data[8],user_data[9],user_data[7]))
            file.close()

    except Exception as e:
        print("Something unexpected happened! Please try again later!")


def view_doctors():
    print("You have chosen to view doctors!")

    print("1. View All")
    print("2. View By ID")
    print("3. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            print("View All")
            view_users("Doctor")
        case "2":
            did = input("Enter the doctor ID: ")
            view_user(did)
        case "3":
            return
        case _:
            print("Invalid choice. Please try again.")


def view_nurses():
    print("You have chosen to view nurses!")

    print("1. View All")
    print("2. View By ID")
    print("3. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            print("View All")
            view_users("Nurse")
        case "2":
            nid = input("Enter the nurse ID: ")
            view_user(nid)
        case "3":
            return
        case _:
            print("Invalid choice. Please try again.")

def view_all_rooms():
    print("You have chosen to view all rooms!")

    try:
        template = "{0:15}|{1:25}|{2:20}"
        print(template.format("Room No","Room Name","Status"))
        with open(f"data/rooms.txt", 'r') as file:
            for line in file.read().split("\n"):
                room_data = line.strip().split(",")
                print(template.format(room_data[0],room_data[1],room_data[2]))
            file.close()

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def view_room(rid):
    print("You have chosen to view a room!")

    try:
        template = "{0:5}|{1:15}|{2:15}|{3:20}|"
        print(template.format("Room No","Room Name","Status"))
        with open(f"data/rooms.txt", 'r') as file:
            for line in file.read().split("\n"):
                room_data = line.strip().split(",")
                if room_data[0] == rid:
                    print(template.format(room_data[0],room_data[1],room_data[2]))
            file.close()

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def view_rooms():
    print("You have chosen to view rooms!")

    print("1. View All")
    print("2. View By ID")
    print("3. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            print("View All")
            view_rooms()
        case "2":
            rid = input("Enter the room ID: ")
            view_room(rid)
        case "3":
            return
        case _:
            print("Invalid choice. Please try again.")


def view_hospital_information():
    print("You have chosen to view hospital information!")

    print("1. View Doctors")
    print("2. View Nurses")
    print("3. View Rooms")
    print("4. Exit")

    choice = input("Please select an option (1-4): ")

    match choice:
        case "1":
            view_doctors()
        case "2":
            view_nurses()
        case "3":
            view_rooms()
        case "4":
            return
        case _:
            print("Invalid choice. Please try again.")

def check_in(pid):
    print("You have chosen to check-in a patient!")

    bid = input("Enter the bed ID: ")

    try:
        beds = []
        with open("data/beds.txt", 'r') as file:
            for line in file.read().split("\n"):
                bed_data = line.strip().split(",")
                if bed_data[0] == bid:
                    if bed_data[1] == "Available":
                        bed_data[1] = "Occupied"
                        bed_data[2] = pid
                    else:
                        print("Bed is already occupied!")
                        return
                beds.append(bed_data)
            file.close()

        with open("data/beds.txt", 'w') as file:
            data = ""
            for bed in beds:
                data += ",".join(bed) + "\n"
            data = data[:-1]
            file.write(data)
            file.close()
        print("Patient Checked-in Successfully")

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def check_out(pid):
    print("You have chosen to check-out a patient!")
    bid = input("Enter the bed ID: ")
    try:
        is_discharged = False
        with open('data/patients.txt', 'r') as file:
            for line in file.read().split("\n"):
                patient_data = line.strip().split(",")
                if patient_data[0] == pid:
                    is_discharged = patient_data[9]
            file.close()
        if is_discharged == False:
            print("Patient is not discharged!")
            return
        else:
            beds = []
            with open("data/beds.txt", 'r') as file:
                for line in file.read().split("\n"):
                    bed_data = line.strip().split(",")
                    if bed_data[0] == bid:
                        if bed_data[1] != "Available":
                            bed_data[1] = "Available"
                            bed_data[2] = ""
                        else:
                            print("Patient is already checked-out!")
                            return
                    beds.append(bed_data)
                file.close()

            with open("data/beds.txt", 'w') as file:
                data = ""
                for bed in beds:
                    data += ",".join(bed) + "\n"
                data = data[:-1]
                file.write(data)
                file.close()
            print("Patient Checked-out Successfully")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")


def handle_patient_checkin_checkout():
    print("You have chosen to handle patient check-in and check-out processes!")

    pid = input("Enter the patient ID: ")

    print("1. Check-in Patient")
    print("2. Check-out Patient")
    print("3. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            check_in(pid)
        case "2":
            check_out(pid)
        case "3":
            return
        case _:
            print("Invalid choice. Please try again.")

def generate_bills():
    print("You have chosen to generate bills and payments!")

    pid = input("Enter the patient ID: ")
    date = input("Enter the date (DD/MM/YYYY): ")
    if date == "" or len(date.split("/")) != 3 or len(date.split("/")[0]) != 2 or len(date.split("/")[1]) != 2 or len(date.split("/")[2]) != 4:
        print("Please enter a valid date !")
        return False
    
    nsu = input("Enter the number of services used : ")

    services = ""
    tamount = 0

    for i in range(int(nsu)):
        print("")
        service = input(f"Enter service {i+1} name: ")
        cost = input(f"Enter service {i+1} cost: ")
        services += service + "|"
        tamount += int(cost)
    
    services = services[:-1]

    try:
        bills = []
        with open(f"data/billing.txt", 'r') as file:
            for line in file.read().split("\n"):
                bill_data = line.strip().split(",")
                bills.append(bill_data)
            file.close()
        
        with open(f"data/billing.txt", 'a') as file:
            file.write(f"\n{len(bills)+1},{pid},{date},{str(tamount)},Pending,{services}")
            file.close()
        
        print("Bill generated successfully!")
    except Exception as e:
        print(e)

def receptionist_menu(user):
    print("----------------------------------------------------------------------------------------------------------")
    
    print(f"Welcome {user[1]}! Your current role is {user[3]}")

    print("1. Register new patients or update patient record")
    print("2. Schedule and Manage Appointments for Doctors")
    print("3. View Hospital Information")
    print("4. Handle Patient Check-in and check-out processes")
    print("5. Generate Bills and Payments")
    print("6. Exit")

    choice = input("Please select an option (1-6): ")

    match choice:
        case "1":
            print("Register new patients or update patient record")
            manage_patient()
        case "2":
            print("Schedule and Manage Appointments for Doctors")
            manage_doctor_appointments()
        case "3":
            print("View Hospital Information")
            view_hospital_information()
        case "4":
            print("Handle Patient Check-in and check-out processes")
            handle_patient_checkin_checkout()
        case "5":
            print("Generate Bills and Payments")
            generate_bills()
        case "6":
            return
        case _:
            print("Invalid choice. Please try again.")
    print("----------------------------------------------------------------------------------------------------------")
    

def access_medical_records(user):
    print("You have chosen to access your medical records!")
    try:
        with open("data/patients.txt", 'r') as file:
            for line in file.read().split("\n"):
                patient_data = line.strip().split(",")
                if patient_data[0] == user[0]:
                    print(f"Patient ID: {patient_data[0]}")
                    print(f"Name: {patient_data[2]}")
                    print(f"Age: {patient_data[3]}")
                    print(f"Gender: {patient_data[4]}")
                    print(f"Contact: {patient_data[5]}")
                    print(f"Address: {patient_data[6]}")
                    print(f"Insurance ID: {patient_data[7]}")
                    print(f"Medical History: {patient_data[8].replace('|', ',')}")
                    print(f"Diagnosis: {patient_data[10]}")
                    print(f"Treatment Plan: {patient_data[11]}")
            file.close()
        print("Your Medications")
        template = "{0:7}|{1:20}|{2:20}|{3:25}"
        print(template.format("Medication ID","Drug Name","Dosage","Schedule"))
        with open("data/medications.txt", 'r') as file:
            for line in file.read().split("\n"):
                medication_data = line.strip().split(",")
                if medication_data[1] == user[0]:
                    print(template.format(medication_data[0],medication_data[2],medication_data[3],medication_data[4]))
            file.close()
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def view_patient_appointments(user):
    print("You have chosen to view your appointments!")
    try:
        template = "{0:15}|{1:10}|{2:20}|{3:20}|{4:10}"
        print(template.format("Appointment ID","Doctor ID","Date","Time", "Emergency"))
        with open("data/appointments.txt", 'r') as file:
            for line in file.read().split("\n"):
                appointment_data = line.strip().split(",")
                if appointment_data[1] == user[0]:
                    print(template.format(appointment_data[0],appointment_data[2],appointment_data[3],appointment_data[4]))
            file.close()
    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def scehedule_patient_appointment(user):
    print("You have chosen to schedule an appointment!")
    try:
        apps = []
        with open("data/appointments.txt", 'r') as file:
            for line in file.read().split("\n"):
                apps.append(line.strip().split(","))
            file.close()
        lines = len(apps)

        doctor_id = input("Enter the doctor ID (Please ensure to enter the correct ID): ")

        date = input("Enter the date (DD/MM/YYYY): ")
        if date == "" or len(date.split("/")) != 3 or len(date.split("/")[0]) != 2 or len(date.split("/")[1]) != 2 or len(date.split("/")[2]) != 4:
            print("Please enter a valid date !")
            return False

        time = input("Enter the time (HH:MM): ")
        if time == "" or len(time.split(":")) != 2 or len(time.split(":")[0]) != 2 or len(time.split(":")[1]) != 2:
            print("Please enter a valid time !")
            return False
        
        is_emergency = input("Is this an emergency? (true/false): ")
        if is_emergency.lower() != "true" and is_emergency.lower() != "false":
            print("Please enter a valid value!")
            return False
        
        apps.append([str(lines+1),user[0],doctor_id,date,time,"pending",is_emergency.lower()])
    
        with open("data/appointments.txt", 'w') as file:
            data = ""
            for app in apps:
                data += ",".join(app) + "\n"
            data = data[:-1]
            file.write(data)
            file.close()
        print("Appointment scheduled successfully!")
    except Exception as e:
        print("Something unexpected happened! Please try again later!")
        

def manage_patient_appointments(user):
    print("You have chosen to manage appointments!")
    
    print("1. View your appointments")
    print("2. Schedule an appointment")
    print("3. Exit")

    choice = input("Please select an option (1-3): ")

    match choice:
        case "1":
            print("View your appointments")
            view_patient_appointments(user)
        case "2":
            print("Schedule an appointment")
            scehedule_patient_appointment(user)
        case "3":
            return
        case _:
            print("Invalid choice. Please try again.")

def update_patient(user):
    print("You have chosen to update your information!")

    fname = input("Enter your first name: ")
    lname = input("Enter your last name: ")

    name = f"{fname} {lname}"

    dob = input("Enter your date of birth (DD/MM/YYYY): ")
    contact_info = input("Enter your email: ")
    age = input("Enter your age: ")
    gender = input("Enter your gender (M/F): ")
    address = input("Enter your address: ")
    insurance_id = input("Enter your insurance ID: ")


    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if authenticate(username, password):
        try:
            users = []
            with open("data/users.txt", 'r') as file:
                for line in file.read().split("\n"):
                    user_data = line.strip().split(",")
                    if user_data[0] == user[0]:
                        user_data[1] = fname
                        user_data[2] = lname
                        user_data[3] = dob
                        user_data[7] = contact_info
                        user_data[8] = age
                        user_data[9] = gender
                        user_data[10] = address.replace(",", "_")
                    users.append(user_data)
                file.close()

            with open("data/users.txt", 'w') as file:
                data_to_write = ""
                for user in users:
                    data_to_write += ",".join(user) + "\n"
                data_to_write = data_to_write[:-1]
                file.write(data_to_write)
                file.close()
            
            patients = []
            with open("data/patients.txt", 'r') as file:
                for line in file.read().split("\n"):
                    patient_data = line.strip().split(",")
                    if patient_data[0] == user[0]:
                        patient_data[2] = name
                        patient_data[3] = age
                        patient_data[4] = gender
                        patient_data[5] = contact_info
                        patient_data[6] = address
                        patient_data[7] = insurance_id
                    patients.append(patient_data)
                file.close()

            with open("data/patients.txt", 'w') as file:
                data_to_write = ""
                for patient in patients:
                    data_to_write += ",".join(patient) + "\n"
                data_to_write = data_to_write[:-1]
                file.write(data_to_write)
                file.close()

            print("Patient information updated successfully!")

        except Exception as e:
            print("Something unexpected happened! Please try again later!")
    else:
        print("Authentication failed. Please try again.")

def view_bills_and_payments(user):
    print("View Bills and Payments")
    
    try:
        template = "{0:7}|{1:15}|{2:20}|{3:20}|{4:30}"
        print(template.format("Bill ID","Date","Total Amount","Payment Status","Services Used"))

        with open("data/billing.txt", 'r') as file:
            for line in file.read().split("\n"):
                bill_data = line.strip().split(",")
                if bill_data[1] == user[0] and bill_data[4] != "Paid":
                    print(template.format(bill_data[0],bill_data[2],bill_data[3],bill_data[4],bill_data[5].replace("|", ",")))
            file.close()

    except Exception as e:
        print("Something unexpected happened! Please try again later!")

def patient_menu(user):
    print("----------------------------------------------------------------------------------------------------------")
    
    print(f"Welcome Patient {user[1]}! Your current role is {user[3]}")

    print("1. Access your medical records")
    print("2. Manage appointment")
    print("3. Update your personal information")
    print("4. View Bills and Payments")
    print("5. Exit")

    choice = input("Please select an option (1-6): ")

    match choice:
        case "1":
            print("Access your medical records")
            access_medical_records(user)
        case "2":
            print("View your appointments or Schedule an appointment")
            manage_patient_appointments(user)
        case "3":
            print("Update your personal information")
            update_patient(user)
        case "4":
            print("View Bills and Payments")
            view_bills_and_payments(user)
        case "5":
            return
        case _:
            print("Invalid choice. Please try again.")
    print("----------------------------------------------------------------------------------------------------------")
def main_menu(user):

    match user[6]:
        case "Administrator":
            if not admin_menu(user):
                admin_menu(user)
        case "Doctor":
            if not doctor_menu(user):
                doctor_menu(user)
        case "Nurse":
            if not nurse_menu(user): 
                nurse_menu(user)
        case "Receptionist":
            if not receptionist_menu(user):
                receptionist_menu(user)
        case "Patient":
            if not patient_menu(user):
                patient_menu(user)
        case _:
            print("Invalid role. Please try again.")


def run():
    print("Welcome to the South Side Hospital Management System!")
    print("Please enter your username and password to log in.")
    
    username = input("Username: ")
    password = input("Password: ")

    if authenticate(username, password):
        user = get_user(username)
        print("Login successful!")
        main_menu(user)
    else:
        print("Invalid username or password. Try again!")
        run()

if __name__ == "__main__":
    run()
