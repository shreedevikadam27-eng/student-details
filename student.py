def student_details(name, usn, college, city):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city
    }


if __name__ == "__main__":
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    college = input("Enter college name: ")
    city = input("Enter city: ")

    s = student_details(name, usn, college, city)

    print("\nStudent Details")
    print("Name:", s["name"])
    print("USN:", s["usn"])
    print("College:", s["college"])
    print("City:", s["city"])