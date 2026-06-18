projects = []


def add_project():
    client_name = input("Enter Client Name: ")
    project_name = input("Enter Project Name: ")

    try:
        budget = float(input("Enter Budget: "))

        if budget < 0:
            print("Budget cannot be negative!")
            return

    except ValueError:
        print("Invalid Budget!")
        return

    status = input("Enter Status (Pending/In Progress/Completed): ").lower()
    

    if status not in ["pending", "in progress", "completed"]:
        print("Invalid Status!")
        return

    project = {
        "client_name": client_name,
        "project_name": project_name,
        "budget": budget,
        "status": status.title()
    }

    projects.append(project)
    print("Project Added Successfully!")


def view_projects():
    #print(projects)   # Debug line

    if len(projects) == 0:
        print("No projects found!")
        return

    for project in projects:
        print("\n-------------------")
        print("Client:", project["client_name"])
        print("Project:", project["project_name"])
        print("Budget:", project["budget"])
        print("Status:", project["status"])


def search_project():
    search_name = input("Enter Project Name: ")

    for project in projects:
        if project["project_name"].lower() == search_name.lower():
            print("\nProject Found")
            print("Client:", project["client_name"])
            print("Project:", project["project_name"])
            print("Budget:", project["budget"])
            print("Status:", project["status"])
            return

    print("Project Not Found")


def update_project_status():
    project_name = input("Enter Project Name: ")

    for project in projects:
        if project["project_name"].lower() == project_name.lower():

            new_status = input(
                "Enter New Status (Pending/In Progress/Completed): "
            )

            if new_status not in ["Pending", "In Progress", "Completed"]:
                print("Invalid Status!")
                return

            project["status"] = new_status
            print("Status Updated Successfully!")
            return

    print("Project Not Found")


def delete_project():
    project_name = input("Enter Project Name: ")

    for project in projects:
        if project["project_name"].lower() == project_name.lower():
            projects.remove(project)
            print("Project Deleted Successfully!")
            return

    print("Project Not Found")


def show_statistics():
    if len(projects)==0:
        print("No project Found")
        return
    

    total_projects = len(projects)

    total_revenue = 0
    completed = 0
    in_progress = 0
    pending = 0
    highest_budget = projects[0]["budget"]
    lowest_budget = projects[0]["budget"]

    for project in projects:
        budget = project["budget"]

        total_revenue += budget
        

        if project["status"] == "Completed":
            completed += 1
        elif project["status"] == "In Progress":
            in_progress += 1
        else: 
            project["status"] == "Pending"
            pending += 1

            if total_projects>1:
                if budget>highest_budget:
                    highest_budget=budget
                if budget<lowest_budget:
                    lowest_budget=budget

    
    print("\n===== Statistics =====")
    print("Total Projects:", total_projects)
    print("Total Revenue:", total_revenue)
    print("Highest Budget:", highest_budget)
    print("Lowest Budget:", lowest_budget)
    print("Completed Projects:", completed)
    print("In Progress Projects:", in_progress)
    print("Pending Projects:", pending)


def main():
    while True:
        print("\n========== FREELANCE PROJECT TRACKER ==========")
        print("1. Add Client Project")
        print("2. View All Projects")
        print("3. Search Project")
        print("4. Update Project Status")
        print("5. Delete Project")
        print("6. Project Statistics")
        print("7. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_project()

        elif choice == "2":
            view_projects()

        elif choice == "3":
            search_project()

        elif choice == "4":
            update_project_status()

        elif choice == "5":
            delete_project()

        elif choice == "6":
            show_statistics()

        elif choice == "7":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


main()