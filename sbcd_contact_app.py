contact = {
    "Yusuff": 7063383827,
    "Sodiq": 8072579256,
    "Williams": 70628193689,
    "Suzan": 80638294689,
    "Femi": 9073915793,
    "Mateen": 7936284689,
    "Fred": 9036258926,
    "Evelyn": 9036026077
}


def welcome_page():
    print("====== [SBCD Contact App] =====")
    print("1. View Contact\n2. Add Contact\n3. Delete Contact\n4. Exit App")

    while True:
        try:
            home_option = int(input("Choose an option: "))
        except ValueError:
            print("Error! Your input contains alphabet(s)")
            continue

        if home_option == 1:
            view_contact()
            break
        elif home_option == 2:
            add_contact()
            break
        elif home_option == 3:
            delete_page()
            break
        elif home_option == 4:
            print("Thanks for using SBCD Contact App. Bye!")
            break
        else:
            print("Error! Please enter a valid input")
            continue


# Contact list page
def view_contact():
    while True:
        print("====Your Contact List====\n", contact)

        try:
            contact_option = int(input("1. Home Page: \n2. Exit App: "))
        except ValueError:
            print("Error! Your input contains alphabet(s)")
            continue

        if contact_option == 1:
            welcome_page()
        elif contact_option == 2:
            print("Thanks for using SBCD Contact App. Bye!")
        else:
            print("Error! Please enter a valid input: ")
            continue

        break


# Add contact page
def add_contact():
    while True:
        print("=== [Add Contact here] ===")

        try:
            option = int(input(
                "1. Proceed to add contact \n"
                "2. Return to Welcome Page \n"
                "3. Exit app "
            ))
        except ValueError:
            print("Error! Your input contains alphabet(s)")
            continue

        # Handles adding contact(s)
        if option == 1:
            while True:
                try:
                    add_name = input("Enter contact name: ")
                    add_num = int(input("Enter number: "))
                    contact[add_name] = add_num

                    print(
                        add_name,
                        "with contact number,",
                        add_num,
                        "has been added to your contact list!"
                    )

                    add_option = int(input(
                        "1. Add another contact\n"
                        "2. Return to previous page\n"
                        "3. Return to Welcome Page\n"
                        "4. Exit App"
                    ))

                except ValueError:
                    print("Error! Your input contains alphabet(s)")
                    continue

                if add_option == 1:
                    continue
                elif add_option == 2:
                    add_contact()
                elif add_option == 3:
                    welcome_page()
                elif add_option == 4:
                    print("Thanks for using SBCD Contact App. Bye!")
                    break
                else:
                    print("Error! You entered an invalid input.")
                    continue

                break
            break

        # Return to home page from add contact page
        elif option == 2:
            welcome_page()

        # Exit app from add contact page
        elif option == 3:
            print("Thanks for using SBCD Contact App. Bye!")
            break

        # Handles invalid option input
        else:
            print("Error! Please enter a valid option: ")
            continue

        break


# Delete contact
def delete_page():
    while True:
        try:
            delete_name = input("Enter the contact name you want to delete: ")
            del contact[delete_name]

            print(delete_name, "has been successfully deleted!")

            delete_option = int(input(
                "1. Delete another contact\n"
                "2. Go to Welcome page\n"
                "3. Exit App"
            ))

        except ValueError:
            print("Error! Your input contains alphabet(s)")
            continue

        except KeyError:
            print("Name is not in contact list")

            try:
                error_option = int(input(
                    "1. Proceed to delete contact\n"
                    "2. Go to Homepage\n"
                    "3. Exit App"
                ))
            except ValueError:
                print("Error! Your input contains alphabet(s)")
                continue

            if error_option == 1:
                continue
            elif error_option == 2:
                welcome_page()
            elif error_option == 3:
                print("Thanks for using SBCD Contact App. Bye!")
                break
            else:
                print("Error! Input a valid option. ")
                continue

            break

        if delete_option == 1:
            continue
        elif delete_option == 2:
            welcome_page()
        elif delete_option == 3:
            print("Thanks for using SBCD Contact App. Bye!")
            break
        else:
            print("Input a valid option, please.")
            continue

        break


welcome_page()
