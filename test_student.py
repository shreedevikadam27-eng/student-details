from student import student_details

def test_student_details():
    s = student_details(
        "Shridevi",
        "01FE25BCA057",
        "KLE Technological University",
        "Hubli"
    )

    assert s["name"] == "Shridevi"
    assert s["usn"] == "01FE25BCA057"
    assert s["college"] == "KLE Technological University"
    assert s["city"] == "Hubli"