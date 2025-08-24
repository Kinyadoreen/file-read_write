# Create a program that reads a file and write a modified version to view a new file.
file = open('NewFile.pdf', 'w')
file.write("Hello World!!. Python Language is fun and amazing.\n")

file = open('NewFile.pdf','r')
data = file.read()
print(data)
def modify_content(content):
    return content.upper()
def main():
    input_filename = input("NewFile.pdf:")
   
# Ask the user for a filename and handle errors if it doesn't exist or can't be read.
try:
    file = open('NewFile.pdf','r')
    content= file.read()
    print("File read Successfully.")
    modified_content = modify_content(content)
except IOError:
      file = open('NewFile.pdf', 'r')
      content= file. read()
      print("Error: {NewFile.pdf cannot be read.}")
except Exception as e:
      print("An unexpected error occured:{e}")
      main()
finally:
     print("File operation completed")
     file.close() 