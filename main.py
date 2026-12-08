# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


#def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
 #   print(f'Hi, {name}')  # Press Ctrl+8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
#if __name__ == '__main__':
#    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/


from services.sender import send_ads_to_backend

def main():
    # For testing purpose (to be removed)
    test_ads = [
        {
            "companyName": "Fakedin",
            "jobTitle": "Backend Engineer",
            "cityAndState": "España",
            "officeType": "REMOTE",
            "description": "Wolt ihr das ...",
            "datePosted": "2026-09-20"
        }
    ]

    print("Ad text being sent to...")
    success = send_ads_to_backend(test_ads)

    if success:
        print("Test successful!")
    else:
        print("Test failed.")

if __name__ == "__main__":
    main()