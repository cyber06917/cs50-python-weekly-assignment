import os

def get_mime_type(file_path):
    base_filename, file_extension = os.path.splitext(file_path)
    extension = file_extension.lstrip(".").lower().strip()

    image_extensions = {"jpg", "jpeg", "png", "gif"}
    application_extensions = {"pdf", "zip"}

    if extension in image_extensions:
        if extension == "jpg":
            extension = "jpeg"
        return f"image/{extension}"
    elif extension in application_extensions:
        return f"application/{extension}"
    elif extension == "txt":
        return f"text/{base_filename}"
    else:
        return "application/octet-stream"

def main():
    file_path = input("Enter the file name or path: ")
    mime_type = get_mime_type(file_path)
    print(mime_type)

if __name__ == "__main__":
    main()
