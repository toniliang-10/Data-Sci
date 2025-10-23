import pandas as pd
import json
import xml.etree.ElementTree as ET


# a) Load the CSV file
df = pd.read_csv('students_courses.csv')
print("First five rows of the dataset:")
print(df.head())




# b) Transforming data into JSON format
students_list = []


for student_id in df['StudentID'].unique():
   student_data = df[df['StudentID'] == student_id]
   student_dict = {   
       'StudentID': int(student_id),
       'Name': student_data.iloc[0]['Name'],
       'Email': student_data.iloc[0]['Email'],
       'Courses': []
   }
   for _, row in student_data.iterrows():
       course_dict = {
           'Course': row['Course'],
           'Credits': int(row['Credits']),
           'Grade': int(row['Grade'])
       }
       student_dict['Courses'].append(course_dict)
  
   students_list.append(student_dict)


# Save to JSON file
with open('students_courses.json', 'w') as json_file:
   json.dump(students_list, json_file, indent=4)




# c) Transforming data into an XML structure
root = ET.Element('students')


for student_id in df['StudentID'].unique():
   student_data = df[df['StudentID'] == student_id]
   student_elem = ET.SubElement(root, 'student')
   student_id_elem = ET.SubElement(student_elem, 'StudentID')
   student_id_elem.text = str(int(student_id))
  
   name_elem = ET.SubElement(student_elem, 'Name')
   name_elem.text = student_data.iloc[0]['Name']
  
   email_elem = ET.SubElement(student_elem, 'Email')
   email_elem.text = student_data.iloc[0]['Email']
  
   courses_elem = ET.SubElement(student_elem, 'courses')
  
   for _, row in student_data.iterrows():
       course_elem = ET.SubElement(courses_elem, 'course')
      
       course_name_elem = ET.SubElement(course_elem, 'Course')
       course_name_elem.text = row['Course']
      
       credits_elem = ET.SubElement(course_elem, 'Credits')
       credits_elem.text = str(int(row['Credits']))
      
       grade_elem = ET.SubElement(course_elem, 'Grade')
       grade_elem.text = str(int(row['Grade']))


#create ElementTree and save to file
tree = ET.ElementTree(root)
ET.indent(tree, space='  ')  # Pretty print with indentation
tree.write('students_courses.xml', encoding='utf-8', xml_declaration=True)
