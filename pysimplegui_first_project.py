import PySimpleGUI as sg
import pandas as pd
import os

# Excel file path
EXCEL_FILE = 'data.xlsx'

# Create the file if it doesn’t exist
if not os.path.exists(EXCEL_FILE):
    df = pd.DataFrame(columns=["Name", "Age", "Email", "Gender", "Languages", "Year of Birth"])
    df.to_excel(EXCEL_FILE, index=False)

# GUI Layout
sg.theme('DarkBlue')

layout = [
    [sg.Text('Name', size=(15, 1)), sg.InputText(key='Name')],
    [sg.Text('Age', size=(15, 1)), sg.InputText(key='Age')],
    [sg.Text('Email', size=(15, 1)), sg.InputText(key='Email')],
    [sg.Text("Gender", size=(15, 1)), sg.Combo(["Male", "Female"], key="Gender")],
    [sg.Text("Languages", size=(15, 1)),
     sg.Checkbox("Arabic", key="Arabic"),
     sg.Checkbox("English", key="English"),
     sg.Checkbox("German", key="German")],
    [sg.Text("Year of Birth", size=(15, 1)), sg.Spin([i for i in range(1990, 2006)], key="Year")],
    [sg.Button('Save'), sg.Button('Clear'), sg.Button('Exit')]
]

window = sg.Window('Excel Data Entry Form', layout, size=(400, 300))


# Function to clear input fields
def clear_inputs():
    for key in ['Name', 'Age', 'Email', 'Gender', 'Arabic', 'English', 'German', 'Year']:
        if isinstance(window[key], sg.InputText):
            window[key]('')
        elif isinstance(window[key], sg.Combo):
            window[key].update('')
        elif isinstance(window[key], sg.Checkbox):
            window[key].update(False)
        elif isinstance(window[key], sg.Spin):
            window[key].update(1990)


# Main Event Loop
while True:
    event, values = window.read()
    if event in (sg.WIN_CLOSED, 'Exit'):
        break

    if event == 'Clear':
        clear_inputs()

    if event == 'Save':
        # Validation
        if not values['Name'] or not values['Age'] or not values['Email']:
            sg.popup_error('Please fill in Name, Age, and Email!')
            continue

        # Combine languages into one string
        languages = []
        for lang in ['Arabic', 'English', 'German']:
            if values[lang]:
                languages.append(lang)
        languages_str = ', '.join(languages) if languages else 'None'

        # Load Excel file
        df = pd.read_excel(EXCEL_FILE)

        # Prepare new row
        new_data = {
            'Name': values['Name'],
            'Age': values['Age'],
            'Email': values['Email'],
            'Gender': values['Gender'],
            'Languages': languages_str,
            'Year of Birth': values['Year']
        }

        # Append and save
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
        df.to_excel(EXCEL_FILE, index=False)

        sg.popup(' Data Saved Successfully!')
        clear_inputs()

window.close()
