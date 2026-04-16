```python
# Create a dictionary to store birthdays where the keys are names and the values are birthdays
birthdays = {'Alice': 'Apr 1', 'Bob': 'Dec 12', 'Carol': 'Mar 4'}

# Enter an infinite loop to continuously ask for user input
while True:
    # Prompt the user to enter a name
    print('Enter a name: (blank to quit)')
    # Get the user's input
    name = input()

    # Check if the user wants to quit by entering a blank name
    if name == '':
        # If so, break out of the loop to exit the program
        break

    # Check if the entered name is in the birthdays dictionary
    if name in birthdays:
        # If so, print out the birthday and name
        print(birthdays[name] + ' is the birthday of ' + name)
    else:
        # If not, inform the user that no birthday information is available
        print('I do not have birthday information for ' + name)
        # Ask the user to enter the person's birthday
        print('What is their birthday?')
        # Get the user's input
        bday = input()
        # Add the birthday to the dictionary
        birthdays[name] = bday
        # Inform the user that the birthday database has been updated
        print('Birthday database updated.')
```