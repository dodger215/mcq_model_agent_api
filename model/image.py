import google.generativeai as genai
import PIL.Image  # For local image handling

# Configure API key
genai.configure(api_key="AIzaSyAGzNT_15c9_U4SYcr67P_g9j4XmU9QxUs")

# Initialize the Generative Model (Gemini Pro Vision)
model = genai.GenerativeModel('gemini-1.5-flash')

# Load an image from file (or URL)
img = PIL.Image.open("work.png")  # Replace with your image path

# Generate content from the image
response = model.generate_content(["Describe this image in detail.", img])

# Print the response
print(response.text)